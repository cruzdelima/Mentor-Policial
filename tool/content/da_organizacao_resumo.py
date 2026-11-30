# -- coding: utf-8 --
"""Direito Administrativo · Organização administrativa — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-organizacao-01", "DA", "DA-03", "resumo",
    "Organização administrativa: Administração direta e indireta", "Direito Administrativo · Organização administrativa",
    "administrativo_organizacao", "Administrativo_Organizacao_Administrativa_RESUMO.pdf",
    "Direito Administrativo  ·  Organização administrativa",
    ["Organização", "administrativa"], RES_SUB,
    RES_ITEMS("desconcentração, órgãos, autarquias, fundações e estatais"),
    "Tópico do edital: Organização administrativa — Direito Administrativo",
    "Base: Constituição Federal (art. 37, XIX e XX), Decreto-Lei 200/1967 e Lei 13.303/2016.", 35)

THEORY = [
    exam("O que a banca cobra",
         "Os **pares**: desconcentração × descentralização, outorga × delegação, lei **cria** × lei **autoriza**, EP × SEM."),
    h2("1. Técnicas"),
    tb(["Técnica", "Resumo"], [0.26, 0.74], [
        ("Desconcentração", "**Órgãos** na **mesma** pessoa; **hierarquia**"),
        ("Descentralização", "**Outra** pessoa; **sem hierarquia**; controle **finalístico**"),
        ("Outorga", "Por **lei**; titularidade + execução; entidades da indireta"),
        ("Delegação", "Por **contrato** ou ato; **só execução**; concessionárias, permissionárias"),
    ]),
    h2("2. Órgãos"),
    bl("Centros de competência **sem personalidade**; teoria do **órgão** (imputação).",
       "Capacidade processual só para defender **prerrogativas** (órgãos independentes e autônomos; Súmula 525 do STJ).",
       "Criar/extinguir órgão: **lei**. Organizar sem aumentar despesa: **decreto** (art. 84, VI).",
       "Hely: **independentes**, **autônomos**, **superiores**, **subalternos**."),
    h2("3. Entidades da indireta"),
    tb(["Entidade", "Personalidade", "Criação", "Destaques"], [0.2, 0.18, 0.2, 0.42], [
        ("Autarquia", "Público", "**Lei cria**", "Bens públicos, imunidade, precatório, servidores estatutários; agências reguladoras = regime especial"),
        ("Fundação", "Público ou privado", "Lei cria / autoriza", "**LC** define áreas de atuação"),
        ("Empresa pública", "Privado", "**Lei autoriza**", "Capital **100% público**; **qualquer** forma; federal na **Justiça Federal**"),
        ("Sociedade de economia mista", "Privado", "**Lei autoriza**", "Capital misto, **maioria votante pública**; só **S.A.**; federal na **Justiça Estadual** (Súmula 556)"),
    ]),
    bl("Subsidiárias: autorização legislativa (pode ser **genérica**, STF).",
       "Estatais: CLT + **concurso**; licitam pela **Lei 13.303/2016**; não falem.",
       "Terceiro setor (Sistema S, OS, OSCIP) **não** integra a Administração."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Desconcentrar = **órgão**; descentralizar = **entidade**.",
       "Outorga = **lei**; delegação = **contrato/ato**.",
       "Órgão **não** tem personalidade.",
       "Lei **cria** autarquia; lei **autoriza** EP, SEM e fundação privada.",
       "SEM = **S.A.**; EP = qualquer forma.",
       "EP federal → **Justiça Federal**; SEM federal → **Justiça Estadual**.",
       "Agência reguladora = **autarquia especial**.",
       "OS = contrato de **gestão**; OSCIP = termo de **parceria**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ORGANIZAÇÃO ADMINISTRATIVA",
    "rootSub": "direta e indireta",
    "left": [
        {"label": "Desconcentração", "items": ["Cria órgãos", "Mesma pessoa jurídica", "Com hierarquia"]},
        {"label": "Descentralização", "items": ["Outra pessoa", "Sem hierarquia", "Controle finalístico"]},
        {"label": "Outorga e delegação", "items": ["Outorga: lei, titularidade", "Delegação: contrato ou ato", "Delegação: só execução"]},
        {"label": "Órgãos", "items": ["Sem personalidade", "Teoria do órgão", "Súmula 525 do STJ"]},
    ],
    "right": [
        {"label": "Autarquia", "items": ["Direito público", "Lei cria", "Bens públicos, precatório"]},
        {"label": "Fundação", "items": ["Pública ou privada", "Lei complementar: áreas", "Finalidade social"]},
        {"label": "Empresa pública", "items": ["Capital 100% público", "Qualquer forma", "Justiça Federal"]},
        {"label": "Economia mista", "items": ["Capital misto", "Sociedade anônima", "Justiça Estadual"]},
    ],
}

QUIZ = quiz([
    ("C", "Na desconcentração, criam-se órgãos dentro da mesma pessoa jurídica, mantida a relação de hierarquia.",
     "Distribuição interna de competências."),
    ("E", "Na descentralização por delegação, transfere-se a titularidade do serviço por meio de lei.",
     "A delegação transfere só a execução, por contrato ou ato. Titularidade transfere-se por outorga, mediante lei."),
    ("C", "Os órgãos públicos não possuem personalidade jurídica.",
     "São centros de competência despersonalizados."),
    ("E", "A empresa pública deve ser constituída sob a forma de sociedade anônima.",
     "A empresa pública admite qualquer forma; a SEM é que deve ser S.A."),
    ("C", "A autarquia é criada por lei específica.",
     "Art. 37, XIX."),
    ("E", "As sociedades de economia mista federais têm suas causas processadas e julgadas pela Justiça Federal.",
     "Súmula 556 do STF: Justiça Estadual."),
    ("C", "As agências reguladoras são autarquias em regime especial.",
     "Têm autonomia reforçada e dirigentes com mandato fixo."),
    ("E", "Entre o ente político e a autarquia por ele criada há subordinação hierárquica.",
     "Há vinculação e controle finalístico."),
    ("C", "Os empregados das empresas estatais ingressam por concurso público, embora regidos pela CLT.",
     "Art. 37, II."),
    ("E", "As organizações sociais integram a administração indireta.",
     "Integram o terceiro setor."),
], 10)

SOURCES = ["Constituição Federal, art. 37, XIX e XX; Decreto-Lei 200/1967; Lei 13.303/2016; Súmula 556 do STF; Súmula 525 do STJ.", SRC_R]
