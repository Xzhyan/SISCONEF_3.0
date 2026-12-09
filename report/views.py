# shortcuts
from django.shortcuts import render, redirect

# http
from django.http import HttpResponse, HttpRequest

# core
from core.helpers import roles_required

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# utils
from django.utils import timezone

# db
from django.db.models import Count

# models
from staff.models import Subunit
from forcemap.models import Presence, Dayoff, Military

# forms
from .forms import FiltersForm

# para gerar o pdf
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Table,
    TableStyle,
    Spacer,
)
from io import BytesIO


def calc_quantity(data: list | None = None):
    """Faz a contagem das quantidades de militares"""

    # tabela
    # PDG | EM | 1ª BIA | 2 ª BIA | 3ª BIA | BIA C | PRONTO | FÉRIAS | DISP | OUTROS

    militaries = Military.objects.values(
        'graduation__name'
    ).annotate(
        total=Count('id')
    ).order_by('graduation__order')

    quantity = militaries

    return quantity


def pdf_generate(data: list):
    """Monta o pdf para download"""

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        topMargin=25 * mm,
        bottomMargin=20 * mm,
    )

    styles = getSampleStyleSheet()

    elements = []

    # Tabela das presenças
    table_data = [
        ['Nome', 'Ocupação', 'Subunidade', 'Destino']
    ]

    # adicionando os dados
    for report in data:
        military = report['military']

        table_data.append([
            str(military),
            str(report['occupation'] or 'tropa'),
            str(report['subunit']),
            str(report['dest_display']),
        ])

    table = Table(table_data)

    # Tabela de quantitativo
    quantity_data = [
        ['PDG', 'EM', '1ª BIA', '2 ª BIA', '3ª BIA', 'BIA C', 'PRONTO', 'FÉRIAS', 'DISP', 'OUTROS']
    ]

    quantity = calc_quantity()
    print(quantity)


    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#111827')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))

    elements.append(table)

    # Cabeçalho e rodapé
    def header_footer(canvas, doc):
        canvas.saveState()

        # Título
        canvas.setFont('Helvetica-Bold', 16)
        canvas.drawCentredString(
            A4[0] / 2,
            A4[1] - 15 * mm,
            'Relatório'
        )

        # Rodapé
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.grey)

        canvas.drawString(
            15 * mm,
            10 * mm,
            f'Gerado em: {timezone.localdate():%d/%m/%Y}'
        )

        # Número da página
        canvas.drawRightString(
            A4[0] - 15 * mm,
            10 * mm,
            f'Página {doc.page}'
        )

        canvas.restoreState()

    doc.build(
        elements,
        onFirstPage=header_footer,
        onLaterPages=header_footer,
    )

    buffer.seek(0)

    return buffer


def search_presences(date, subunits, graduations, destinations):
    """Faz a busca das presenças"""

    reports = []

    # Presenças registradas na data
    presences = Presence.objects.filter(
        date=date,
        is_active=True
    ).select_related(
        'military',
        'military__occupation',
        'military__subunit',
        'military__graduation',
        'destination'
    )

    # Militares em dispensa na data selecionada
    dayoffs = Dayoff.objects.filter(
        is_active=True,
        date_start__lte=date,
        date_end__gte=date
    ).select_related(
        'military',
        'military__occupation',
        'military__subunit',
        'military__graduation',
        'destination'
    )

    # Montagem do relatório
    for presence in presences:
        reports.append({
            'military': presence.military,
            'occupation': presence.military.occupation,
            'subunit': presence.military.subunit,
            'destination': presence.destination,
            'dest_display': str(presence.destination),
        })

    for dayoff in dayoffs:
        reports.append({
            'military': dayoff.military,
            'occupation': dayoff.military.occupation,
            'subunit': dayoff.military.subunit,
            'destination': dayoff.destination,
            'dest_display': (
                f'{dayoff.destination} '
                f'({dayoff.date_start:%d/%m/%Y} até '
                f'{dayoff.date_end:%d/%m/%Y})'
            ),
        })

    # Filtros
    if subunits is not None and subunits.exists():
        subunit_ids = set(subunits.values_list('id', flat=True))
        reports = [
            item for item in reports
            if item['military'].subunit_id in subunit_ids
        ]

    if graduations is not None and graduations.exists():
        graduation_ids = set(graduations.values_list('id', flat=True))
        reports = [
            item for item in reports
            if item['military'].graduation_id in graduation_ids
        ]

    if destinations is not None and destinations.exists():
        destination_ids = set(destinations.values_list('id', flat=True))
        reports = [
            item for item in reports
            if item['destination'].id in destination_ids
        ]

    # Ordenação por antiguidade
    reports.sort(
        key=lambda x: x['military'].graduation.order
    )

    return reports


@login_required
@user_passes_test(roles_required)
def report(request: HttpRequest) -> HttpResponse:
    """Tela de geração de relatórios"""

    form = FiltersForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            # date = form.cleaned_data['date']

            date = form.cleaned_data['date'] or timezone.localdate()

            subunits = form.cleaned_data['subunit']
            graduations = form.cleaned_data['graduation']
            destinations = form.cleaned_data['destination']

            # trata o tipo do botão para verificar
            form_type = request.POST.get('form_type')

            # Trata os filtros
            if form_type == 'generate':
                reports = search_presences(date, subunits, graduations, destinations)

                # Limpa o form dps de atualizar com os filtros
                form = FiltersForm()

            # Trata o download do pdf
            elif form_type == 'download':
                reports = search_presences(date, subunits, graduations, destinations)

                pdf = pdf_generate(reports)

                response = HttpResponse(
                    pdf.getvalue(),
                    content_type='application/pdf'
                )

                response['Content-Disposition'] = 'attachment; filename="relatorio.pdf"'

                return response

    else:
        date = timezone.localdate()
        subunits = graduations = destinations = None

        reports = search_presences(date, subunits, graduations, destinations)

    context = {
        'reports': reports,
        'form': form,
    }

    return render(request, 'report/generate.html', context)
