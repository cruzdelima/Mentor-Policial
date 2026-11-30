# -- coding: utf-8 --
"""Direito Administrativo · Estado, governo e Administração Pública — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-estado-01", "DA", "DA-01", "resumo",
    "Estado, governo e Administração Pública", "Direito Administrativo · Noções introdutórias",
    "administrativo_estado", "Administrativo_Estado_Governo_Administracao_RESUMO.pdf",
    "Direito Administrativo  ·  Noções introdutórias",
    ["Estado, governo e", "Administração"], RES_SUB,
    RES_ITEMS("sentidos da Administração, regime jurídico e LINDB"),
    "Tópico do edital: Estado, governo e Administração Pública — Direito Administrativo",
    "Base: Constituição Federal, LINDB (arts. 20 a 30) e doutrina.", 35)

THEORY = [
    exam("O que a banca cobra",
         "Sentido **subjetivo × objetivo**, **governo × Administração**, **supremacia × indisponibilidade** e a **LINDB**."),
    h2("1. Conceitos de base"),
    tb(["Tema", "Resumo"], [0.3, 0.7], [
        ("Fontes", "**Lei** (primária); jurisprudência, doutrina e costumes (secundárias; costume nunca contra a lei). Sem código único"),
        ("Controle", "**Jurisdição única** (sistema inglês): tudo pode ir ao Judiciário"),
        ("Estado", "Pessoa jurídica de direito público: **povo, território, governo soberano**"),
        ("Função administrativa", "Típica do Executivo, mas exercida pelos **três Poderes**"),
        ("Governo", "Função **política**, discricionária, fixa diretrizes"),
        ("Administração", "Execução **neutra**, técnica, subordinada à lei"),
    ]),
    h2("2. Sentidos de Administração Pública"),
    bl("**Subjetivo** (orgânico, formal): **quem** — órgãos, agentes e entidades. Maiúsculas. Critério **formal**: direta + autarquias, "
       "fundações públicas, empresas públicas e sociedades de economia mista. Concessionárias **não** integram.",
       "**Objetivo** (material, funcional): **a atividade** — fomento, polícia administrativa, serviço público, intervenção. Minúsculas."),
    h2("3. Regime jurídico-administrativo"),
    tb(["Pilar", "Gera", "Exemplos"], [0.34, 0.18, 0.48], [
        ("Supremacia do interesse público", "Prerrogativas", "Desapropriação, cláusulas exorbitantes, autoexecutoriedade"),
        ("Indisponibilidade do interesse público", "Sujeições", "Licitação, concurso, motivação, prestação de contas"),
    ]),
    h2("4. LINDB (Lei 13.655/2018)"),
    bl("Art. 20: considerar as **consequências práticas**; nada de decidir só com valores abstratos.",
       "Art. 21: invalidação deve indicar as **consequências** e a forma de regularização.",
       "Art. 22: considerar as **dificuldades reais do gestor**.",
       "Art. 23: orientação nova exige **regime de transição**.",
       "Art. 24: não invalidar situação constituída por **mudança posterior de orientação**.",
       "Art. 26: **compromisso** com interessados. Art. 29: **consulta pública** prévia a atos normativos.",
       "Art. 28: agente responde por **dolo ou erro grosseiro**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Subjetivo = **quem**; objetivo = **o quê**.",
       "Função administrativa nos **três Poderes**.",
       "Concessionária **não** é Administração indireta.",
       "Supremacia → **prerrogativas**; indisponibilidade → **sujeições**.",
       "Costume **contra a lei** não vale.",
       "Jurisdição **única**.",
       "LINDB art. 20: **consequências práticas**.",
       "LINDB art. 28: **dolo ou erro grosseiro**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ADMINISTRAÇÃO PÚBLICA",
    "rootSub": "noções introdutórias",
    "left": [
        {"label": "Fontes", "items": ["Lei: fonte primária", "Jurisprudência e doutrina", "Costume nunca contra a lei"]},
        {"label": "Estado", "items": ["Povo, território, governo", "Pessoa jurídica de direito público", "Poderes e funções"]},
        {"label": "Governo", "items": ["Função política", "Fixa diretrizes", "Responsabilidade política"]},
        {"label": "Controle", "items": ["Jurisdição única", "Sistema inglês", "Art. 5º, XXXV"]},
    ],
    "right": [
        {"label": "Sentido subjetivo", "items": ["Quem exerce", "Órgãos, agentes, entidades", "Critério formal"]},
        {"label": "Sentido objetivo", "items": ["A atividade", "Fomento e polícia", "Serviço público e intervenção"]},
        {"label": "Regime jurídico", "items": ["Supremacia: prerrogativas", "Indisponibilidade: sujeições", "Princípios implícitos"]},
        {"label": "LINDB", "items": ["Consequências práticas", "Regime de transição", "Dolo ou erro grosseiro"]},
    ],
}

QUIZ = quiz([
    ("C", "Administração Pública em sentido objetivo corresponde à própria atividade administrativa.",
     "Sentido material ou funcional."),
    ("E", "As concessionárias de serviço público integram a Administração Pública em sentido subjetivo.",
     "Não integram: o critério é formal."),
    ("C", "O Poder Judiciário exerce função administrativa quando organiza seus serviços e realiza concursos.",
     "É função atípica do Judiciário."),
    ("E", "O dever de licitar decorre do princípio da supremacia do interesse público.",
     "Decorre da indisponibilidade do interesse público (sujeição)."),
    ("C", "A Administração pode valer-se de costumes como fonte do Direito Administrativo, desde que não contrariem a lei.",
     "Costume secundum ou praeter legem."),
    ("E", "O governo exerce atividade neutra e hierarquizada, enquanto a Administração exerce função política.",
     "Invertido: governo é político; Administração, neutra e subordinada."),
    ("C", "A LINDB determina que a decisão administrativa considere as consequências práticas de sua adoção.",
     "Art. 20."),
    ("E", "Pela LINDB, o agente público responde pessoalmente por qualquer erro em suas decisões técnicas.",
     "Só por dolo ou erro grosseiro (art. 28)."),
    ("C", "No Brasil vigora o sistema de jurisdição única, de modo que as decisões administrativas podem ser revistas pelo Judiciário.",
     "Art. 5º, XXXV."),
    ("E", "O Direito Administrativo brasileiro está reunido em um código nacional, aplicável a todos os entes.",
     "Não há codificação; cada ente tem suas leis, respeitadas as competências da União."),
], 10)

SOURCES = ["Constituição Federal; LINDB, arts. 20 a 30; Di Pietro e Bandeira de Mello.", SRC_R]
