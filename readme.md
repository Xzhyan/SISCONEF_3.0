# SISCONEF 3.0

npx @tailwindcss/cli -y ./user/static/input.css -o ./user/static/output.css --watch


Usuários
Subunidades
Occupation
Graduações
Militares
Destinos
Tiragem de faltas
Cadastro de férias (Planejamento de férias)

Usuário:
- id
- username
- password
- role (Admin, Brigada, Sgte, Auditor)

Subunidade:
- id
- name
- commander (nome de quem comanda)
- owner (usuário dono)

Departamento (Seção)
- id
- name (nome da seção)

Graduações
- id
- order (número que ordena a antiguidade da graduação, númeor menor é mais antigo)
- nome (nome da graduação, ex: Maj, Cap, 3º Sgt)

Militar:
- id
- number (se for cb/sd)
- name
- subunit (pk da subunidade pertencente)
- department

Tiragem de faltas:
- id
- military (pk do militar) analisar posibilidade de ser uma lista de ids dos militares, só que ai eu preciso agrupar por destino
- destination (pk do destino)

Cadastro de férias:
- id
- military
- destination
- date_start
- date_end
