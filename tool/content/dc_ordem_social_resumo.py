# -- coding: utf-8 --
"""Direito Constitucional · Ordem social — RESUMO (revisão)."""
from common import *
from dc_ordem_social_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-ordem-social-01", "DC", TOPIC, "resumo",
    "Ordem social", "Direito Constitucional · Título VIII da Constituição",
    "constitucional_ordem_social", "Constitucional_Ordem_Social_RESUMO.pdf",
    "Direito Constitucional  ·  Título VIII da CF/88",
    ["Ordem", "social"], RES_SUB,
    RES_ITEMS("seguridade, educação, comunicação, meio ambiente, família e indígenas"),
    "Tópico do edital: Ordem social — Direito Constitucional",
    "Base: Constituição Federal de 1988, arts. 193 a 232.", 40)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "Literalidade: quem tem direito, se depende de contribuição, **percentuais**, **idades** e **listas fechadas**."),

    h2("1. Seguridade social"),
    p("**Base** da ordem social: primado do trabalho. **Objetivo**: bem-estar e justiça sociais (art. 193)."),
    tb(["Área", "Para quem", "Contribuição"], [0.24, 0.46, 0.3], [
        ("Saúde", "**Todos**; acesso universal e igualitário", "**Não**"),
        ("Previdência", "Segurados (regime geral, filiação obrigatória)", "**Sim**"),
        ("Assistência", "**Quem dela necessitar**; BPC de 1 salário mínimo a PcD e idoso sem meios", "**Não**"),
    ]),
    bl("Objetivos (art. 194): universalidade; uniformidade urbano/rural; seletividade e distributividade; irredutibilidade; equidade no custeio; "
       "diversidade do financiamento; gestão **quadripartite**.",
       "SUS: descentralização, atendimento integral, participação da comunidade. Iniciativa privada **complementar**; sem subvenção a quem "
       "tem fins lucrativos."),

    h2("2. Educação, cultura e desporto"),
    tb(["Regra", "Conteúdo"], [0.34, 0.66], [
        ("Educação obrigatória", "**4 a 17 anos**, gratuita; direito público subjetivo"),
        ("Mínimo em ensino", "União **18%**; Estados, DF e Municípios **25%** dos impostos"),
        ("Ensino religioso", "**Matrícula facultativa** no fundamental público"),
        ("Universidades", "Autonomia; ensino, pesquisa e extensão indissociáveis"),
        ("Desporto", "Esgotar a **Justiça Desportiva** (decisão em **60 dias**)"),
        ("Quilombos", "Documentos e sítios **tombados** pela Constituição"),
    ]),

    h2("3. Comunicação e meio ambiente"),
    bl("**Vedada toda censura** política, ideológica e artística; impresso independe de licença; sem monopólio ou oligopólio.",
       "Empresa jornalística: **brasileiros natos** ou **naturalizados há mais de 10 anos**; **70%** do capital com eles.",
       "Meio ambiente: **bem de uso comum do povo**; dever do **Poder Público e da coletividade**; presentes e futuras gerações.",
       "**EIA** prévio, com publicidade, para atividade de significativa degradação.",
       "Pessoa **física ou jurídica**: sanções **penais e administrativas** + reparação.",
       "Patrimônio nacional: **Amazônia, Mata Atlântica, Serra do Mar, Pantanal, Zona Costeira**."),

    h2("4. Família, criança, idoso e indígenas"),
    bl("Casamento civil, celebração **gratuita**; união estável; **divórcio direto** (EC 66/2010); planejamento familiar **livre**, sem coerção.",
       "**Prioridade absoluta** à criança, ao adolescente e ao **jovem** (EC 65/2010); dever da família, sociedade e Estado.",
       "Inimputáveis: **menores de 18**. Trabalho: **16**, aprendiz a partir de **14**.",
       "Idoso: amparo preferencialmente **no lar**; **65+** transporte coletivo urbano gratuito.",
       "Terras indígenas: **bens da União**, **posse permanente**, **usufruto exclusivo**, inalienáveis e imprescritíveis; remoção só em catástrofe, "
       "epidemia ou soberania, com o Congresso; índios podem ir a juízo, com o **MP** intervindo."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Saúde e assistência: **sem** contribuição. Previdência: **com**.",
       "BPC: **1 salário mínimo** a PcD e idoso sem meios.",
       "Educação obrigatória: **4 a 17 anos**.",
       "Ensino: União **18%**, demais **25%**.",
       "Justiça Desportiva primeiro; **60 dias**.",
       "Imprensa: **10 anos** e **70%**.",
       "Meio ambiente: bem de **uso comum do povo**.",
       "Patrimônio nacional: lista **fechada** (sem Cerrado e Caatinga).",
       "Inimputabilidade: **menores de 18**.",
       "Transporte gratuito: **maiores de 65**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ORDEM SOCIAL",
    "rootSub": "CF/88 · arts. 193 a 232",
    "left": [
        {"label": "Base e objetivo", "items": ["Primado do trabalho", "Bem-estar e justiça sociais"]},
        {"label": "Seguridade", "items": ["Saúde: todos, sem contribuição", "Previdência: contributiva", "Assistência: quem precisar"]},
        {"label": "SUS", "items": ["Descentralização", "Atendimento integral", "Participação da comunidade"]},
        {"label": "Educação", "items": ["Obrigatória dos 4 aos 17", "União 18%, demais 25%", "Religioso facultativo"]},
        {"label": "Cultura e desporto", "items": ["Quilombos tombados", "Justiça Desportiva primeiro", "Decisão em 60 dias"]},
    ],
    "right": [
        {"label": "Comunicação", "items": ["Vedada a censura", "Sem monopólio", "Natos ou naturalizados há 10 anos"]},
        {"label": "Meio ambiente", "items": ["Bem de uso comum do povo", "Estudo prévio de impacto", "Pessoa jurídica responde"]},
        {"label": "Família", "items": ["Divórcio direto", "Planejamento livre", "Coibir violência doméstica"]},
        {"label": "Criança e idoso", "items": ["Prioridade absoluta", "Inimputável até 18", "Transporte grátis aos 65"]},
        {"label": "Indígenas", "items": ["Terras: bens da União", "Posse e usufruto exclusivo", "Remoção só excepcional"]},
    ],
}

QUIZ = quiz([
    ("C", "A saúde e a assistência social independem de contribuição, ao passo que a previdência social tem caráter contributivo.",
     "Arts. 196, 201 e 203."),
    ("E", "A ordem social tem como base a livre iniciativa e como objetivo a existência digna.",
     "Essa é a ordem econômica (art. 170). A ordem social tem base no primado do trabalho e objetivo de bem-estar e justiça sociais."),
    ("C", "A participação de instituições privadas no Sistema Único de Saúde ocorre de forma complementar, com preferência para as entidades filantrópicas e as sem fins lucrativos.",
     "Art. 199, § 1º."),
    ("E", "O ensino religioso é disciplina de matrícula obrigatória nas escolas públicas de ensino fundamental.",
     "A matrícula é facultativa (art. 210, § 1º)."),
    ("C", "A educação básica é obrigatória e gratuita dos quatro aos dezessete anos de idade.",
     "Art. 208, I."),
    ("E", "A empresa jornalística pode ter a maioria do capital votante pertencente a estrangeiros, desde que tenha sede no Brasil.",
     "Pelo menos 70% do capital total e votante deve pertencer a brasileiros natos ou naturalizados há mais de dez anos (art. 222, § 1º)."),
    ("C", "O meio ambiente ecologicamente equilibrado é bem de uso comum do povo.",
     "Art. 225, caput."),
    ("E", "O Cerrado integra o patrimônio nacional, nos termos expressos do art. 225, § 4º, da Constituição.",
     "A lista é fechada: Amazônia, Mata Atlântica, Serra do Mar, Pantanal Mato-Grossense e Zona Costeira."),
    ("C", "Os índios, suas comunidades e organizações são partes legítimas para ingressar em juízo em defesa de seus direitos e interesses, intervindo o Ministério Público em todos os atos do processo.",
     "Art. 232."),
    ("E", "A gratuidade dos transportes coletivos urbanos é garantida constitucionalmente aos maiores de sessenta anos.",
     "A Constituição garante a gratuidade aos maiores de 65 anos (art. 230, § 2º). O Estatuto do Idoso trata de outros benefícios a partir dos 60."),
], 10)

SOURCES = [
    "Constituição Federal de 1988, arts. 193 a 232.",
    SRC_R,
]
