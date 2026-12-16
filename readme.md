# SISCONEF 3.0

> Sistema de Controle de Efetivo versão 3.0 (Django)

---

## Sumário
- [Introdução](#introdução)
- [Evolução](#evolução)
- [Usuários e Controle de Acesso](#usuários-e-controle-de-acesso)
- [Gerenciamento](#gerenciamento)
- [Registro de Férias ou Dispensas de Longa Duração](#registro-de-férias-ou-dispensas-de-longa-duração)
- [Tiragem de Faltas](#tiragem-de-faltas)
- [Geração de Relatórios](#geração-de-relatórios)
- [Imagens/Telas](#imagens/telas)

---

## Introdução

O sistema foi desenvolvido com o objetivo de facilitar e automatizar o controle do efetivo de uma Organização Militar (OM), especialmente no que diz respeito à tiragem de faltas e à elaboração do mapa da força.

A ferramenta busca reduzir a necessidade do uso recorrente de documentos em papel pelas subunidades, tornando os processos de registro e consulta mais ágeis, organizados e eficientes.

Entre suas principais funcionalidades estão o registro de presenças, o controle de destinos e férias dos militares, além da geração rápida de relatórios e informações sobre o efetivo. Dessa forma, o sistema contribui para otimizar os processos administrativos, agilizar a tomada de decisões e fornecer informações essenciais para o planejamento e a execução das diversas atividades e missões da Organização Militar.

## ⚠️ ATENÇÃO — AVISO DE USO E AUTORIZAÇÃO

Considerando a finalidade e o contexto de utilização deste sistema, **sua implantação ou utilização em Organizações Militares (OM) deve ser previamente comunicada e autorizada pelo desenvolvedor**.

O código-fonte está disponível para fins de estudo, análise e aprendizado. Entretanto, seu uso, redistribuição ou adaptação para fins comerciais ou lucrativos não são permitidos sem autorização expressa do desenvolvedor.

Da mesma forma, quaisquer modificações, adaptações ou implementações destinadas à utilização institucional devem ser previamente submetidas à autorização do desenvolvedor.

**O acesso ao código-fonte para fins de estudo não implica autorização para exploração comercial, implantação institucional ou criação de versões derivadas sem o devido consentimento.**

---

## Evolução

Atualmente, o sistema encontra-se na versão 3.0, reconstruída integralmente em Python, utilizando o framework Django no backend, em conjunto com HTML, JavaScript e Tailwind CSS na composição do frontend.

As versões anteriores foram desenvolvidas utilizando Laravel no backend e React no frontend. Entretanto, essas versões apresentavam funcionalidades mais limitadas e parte de sua base de código tornou-se defasada em razão da falta de manutenção e atualização adequadas.

Com o objetivo de modernizar a aplicação, ampliar suas possibilidades de desenvolvimento e alinhar sua arquitetura ao ambiente tecnológico de trabalho, que possui foco no ecossistema Python, especialmente em tecnologias como Django e FastAPI, optou-se pela reconstrução completa do sistema utilizando Django.

Além do alinhamento tecnológico, a escolha também levou em consideração a maior familiaridade e experiência adquiridas com o framework, especialmente em comparação ao Laravel, utilizado nas versões anteriores.

O resultado foi um processo de desenvolvimento mais fluido e produtivo, permitindo uma melhor organização do código, maior facilidade de manutenção e uma base mais sólida para a implementação de novas funcionalidades e futuras evoluções do sistema.

---

## Usuários e Controle de Acesso

O sistema possui um mecanismo de autenticação e controle de acesso por meio de uma tela de login, permitindo o acesso apenas a usuários previamente cadastrados.

Não existe a opção de auto cadastro (*registrar-se*). A criação de novas contas é uma atribuição exclusiva do **Superusuário**, que é responsável por cadastrar novos membros, definir suas credenciais e atribuir os respectivos cargos, determinando assim suas permissões de acesso e funcionalidades disponíveis no sistema.

### Cargos e responsabilidades

O sistema conta com os seguintes níveis de acesso:

- **Admin:** responsável pela administração geral do sistema, incluindo o gerenciamento de subunidades, destinos, ocupações, graduações e demais informações utilizadas no funcionamento da aplicação.

- **Brigada:** perfil destinado ao Sargento-Brigada da Organização Militar (OM), responsável pelo acompanhamento e controle das informações relacionadas à brigada.

- **Sargenteante:** perfil destinado aos sargenteantes das subunidades, permitindo o gerenciamento dos militares sob sua responsabilidade, bem como o controle e o registro da tiragem de faltas e presenças.

- **Auditor:** perfil com permissões exclusivamente consultivas, destinado à visualização dos registros de presença e à geração de relatórios, sem permissão para cadastrar, alterar ou excluir informações.

## Gerenciamento

O módulo de gerenciamento é destinado aos usuários com perfil **Admin**, sendo responsável pela administração geral e manutenção dos dados utilizados pelo sistema.

Por meio desse painel, é possível realizar o gerenciamento de usuários e seus respectivos níveis de acesso, além do cadastro, edição e exclusão de subunidades, destinos, ocupações, graduações e grupos de graduações. Dessa forma, todas as informações necessárias ao funcionamento da aplicação podem ser centralizadas e mantidas atualizadas.

## Registro de Férias ou Dispensas de Longa Duração

Este módulo permite que os usuários com perfil **Sargenteante** registrem os militares de suas respectivas subunidades que estejam em período de férias ou afastados por dispensas de longa duração.

O objetivo é evitar que esses militares precisem ser identificados e contabilizados individualmente em cada nova tiragem de faltas durante o período de afastamento. Assim, o sistema considera os registros previamente cadastrados, facilitando a conferência das presenças e evitando inconsistências ou retrabalho no lançamento diário.

## Tiragem de Faltas

A tiragem de faltas constitui a principal funcionalidade do sistema, sendo destinada ao registro diário da situação dos militares da Organização Militar (OM).

Por meio dessa funcionalidade, os usuários autorizados podem registrar a presença dos militares ou indicar seus respectivos destinos, conforme a situação apresentada em cada dia. Cada tiragem corresponde a uma data específica, mantendo um histórico organizado dos registros realizados.

Além disso, o sistema permite a correção de lançamentos quando houver algum destino informado incorretamente, garantindo maior flexibilidade e confiabilidade das informações.

O usuário com perfil **Brigada** possui acesso à visualização consolidada das presenças de todas as subunidades, podendo consultar os registros e gerar relatórios conforme a necessidade. Dessa maneira, o sistema moderniza e agiliza o processo de controle de efetivo, reduzindo a dependência de procedimentos manuais, como a elaboração e o encaminhamento de mapas da força.

## Geração de Relatórios

O módulo de geração de relatórios permite extrair informações consolidadas a partir dos registros de presença, utilizando filtros para selecionar os dados desejados, como data, subunidade, graduação e destino.

Após a aplicação dos filtros, o usuário pode gerar e baixar um documento em formato PDF, contendo uma relação detalhada dos militares e suas respectivas situações.

Além da listagem individual, o relatório apresenta uma **tabela quantitativa do efetivo**, agrupando os militares por graduação e destino. Essa consolidação permite visualizar a distribuição numérica dos militares da Organização Militar (OM), facilitando a identificação do quantitativo de pessoal em cada situação.

Com isso, cálculos que anteriormente precisavam ser realizados manualmente passam a ser processados automaticamente pelo sistema, proporcionando maior agilidade, precisão e praticidade na obtenção de informações para acompanhamento e tomada de decisões.

## Imagens/Telas

![Tela 1](imgs/sisconef%20(1).png)
![Tela 2](imgs/sisconef%20(2).png)
![Tela 3](imgs/sisconef%20(3).png)
![Tela 4](imgs/sisconef%20(4).png)
![Tela 5](imgs/sisconef%20(5).png)
![Tela 6](imgs/sisconef%20(6).png)
![Tela 7](imgs/sisconef%20(7).png)
![Tela 8](imgs/sisconef%20(8).png)
![Tela 9](imgs/sisconef%20(9).png)
![Tela 10](imgs/sisconef%20(10).png)
![Tela 11](imgs/sisconef%20(11).png)
![Tela 12](imgs/sisconef%20(12).png)
![Tela 13](imgs/sisconef%20(13).png)
![Tela 14](imgs/sisconef%20(14).png)
![Tela 15](imgs/sisconef%20(15).png)
![Tela 16](imgs/sisconef%20(16).png)
![Tela 17](imgs/sisconef%20(17).png)
![Tela 18](imgs/sisconef%20(18).png)

---

Uso do TailwindCLI:
```bash
npx @tailwindcss/cli -y ./user/static/input.css -o ./user/static/output.css --watch
```
