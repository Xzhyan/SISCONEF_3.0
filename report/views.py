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
from forcemap.models import Presence, Dayoff, Military, Graduation

# forms
from .forms import FiltersForm

# para gerar o pdf
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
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

    subunits = ['EM', '1ª Bia O', '2ª Bia O', '3ª Bia O', 'Bia C']

    graduations = Graduation.objects.filter(
        is_active=True
    ).order_by('order')

    quantity = []

    for graduation in graduations:
        # contagem tatal de militares por graduação
        militaries = [
            item for item in (data or [])
            if item['military'].graduation_id == graduation.id
        ]

        row = {
            'graduation': graduation.name,
            'all': len(militaries),
        }

        # contagem de militares por graduação e subunidade
        for subunit in subunits:
            row[subunit] = sum(
                1 for item in militaries
                if item['military'].subunit.name == subunit
            )

        # contagem por graduação e destino
        row['PRONTO'] = sum(
            1 for item in militaries
            if item['destination'].name == 'PRONTO'
        )

        row['FÉRIAS'] = sum(
            1 for item in militaries
            if 'DISP' in item['destination'].name.upper()
        )

        row['OUTROS'] = sum(
            1 for item in militaries
            if (
                item['destination'].name != 'PRONTO'
                and 'DISP' not in item['destination'].name.upper()
            )
        )

        quantity.append(row)

    return quantity


def pdf_generate(data: list):
    """Monta o pdf para download"""

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        topMargin=25 * mm,
        bottomMargin=20 * mm,
    )

    styles = getSampleStyleSheet()
    elements = []

    # tabela quantitativa
    quantity_data = [
        ['PDG', 'TOTAL', 'EM', '1ª BIA', '2ª BIA', '3ª BIA', 'BIA C', 'PRONTO', 'FÉRIAS', 'OUTROS']
    ]

    quantity = calc_quantity(data)

    totals = {
        'all': 0,
        'EM': 0,
        '1ª Bia O': 0,
        '2ª Bia O': 0,
        '3ª Bia O': 0,
        'Bia C': 0,
        'PRONTO': 0,
        'FÉRIAS': 0,
        'OUTROS': 0,
    }

    for item in quantity:

        quantity_data.append([
            item['graduation'],
            item['all'],
            item['EM'],
            item['1ª Bia O'],
            item['2ª Bia O'],
            item['3ª Bia O'],
            item['Bia C'],
            item['PRONTO'],
            item['FÉRIAS'],
            item['OUTROS'],
        ])

        # soma das colunas
        for key in totals:
            totals[key] += item[key]

    # lina de totais
    quantity_data.append([
        'TOTAL',
        totals['all'],
        totals['EM'],
        totals['1ª Bia O'],
        totals['2ª Bia O'],
        totals['3ª Bia O'],
        totals['Bia C'],
        totals['PRONTO'],
        totals['FÉRIAS'],
        totals['OUTROS'],
    ])

    quantity_table = Table(
        quantity_data,
        repeatRows=1,
        colWidths=[
            35 * mm, 18 * mm, 18 * mm, 20 * mm, 20 * mm,
            20 * mm, 20 * mm, 22 * mm, 22 * mm, 22 * mm
        ]
    )

    quantity_table.setStyle(TableStyle([
        # Cabeçalho
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#111827')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),

        # Linha TOTAL
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#D1D5DB')),
        ('TEXTCOLOR', (0, -1), (-1, -1), colors.HexColor('#111827')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),

        # Geral
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))

    elements.append(quantity_table)
    elements.append(Spacer(1, 10 * mm))

    # Tabela das presenças
    table_data = [
        ['Nome', 'Ocupação', 'Subunidade', 'Destino']
    ]

    for report in data:
        military = report['military']

        table_data.append([
            str(military),
            str(report['occupation'] or 'tropa'),
            str(report['subunit']),
            str(report['dest_display']),
        ])

    table = Table(
        table_data,
        repeatRows=1,
        colWidths=[75 * mm, 55 * mm, 45 * mm, 95 * mm]
    )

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
            landscape(A4)[0] / 2,
            landscape(A4)[1] - 15 * mm,
            'Relatório'
        )

        # Data de geração
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.grey)

        canvas.drawString(
            15 * mm,
            10 * mm,
            f'Gerado em: {timezone.localdate():%d/%m/%Y}'
        )

        # Número da página
        canvas.drawRightString(
            landscape(A4)[0] - 15 * mm,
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
