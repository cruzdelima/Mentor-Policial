# -- coding: utf-8 --
"""Direitos Humanos · Pessoa com deficiência: convenções e Estatuto — RESUMO (revisão)."""
from common import *
from dh_deficiencia_aprof import TOPIC

MATERIAL = material(
    "dh-deficiencia-01", "DH", TOPIC, "resumo",
    "Pessoa com deficiência: convenções e Estatuto (Lei 13.146/2015)", "Direitos Humanos · Proteção específica",
    "direitos_humanos_deficiencia", "Direitos_Humanos_Pessoa_com_Deficiencia_RESUMO.pdf",
    "Direitos Humanos  ·  Convenção de Nova York e LBI",
    ["Pessoa com deficiência", "Convenção e Estatuto"], RES_SUB,
    RES_ITEMS("status, conceito, capacidade e percentuais"),
    "Tópico do edital: Pessoa com deficiência: convenções e Estatuto (Lei 13.146/2015) — Direitos Humanos",
    "Base: Decreto 6.949/2009, Decreto 9.522/2018 e Lei 13.146/2015.", 25)

THEORY = [
    exam("O que a banca cobra", "Status de **emenda**, **conceito**, **capacidade civil**, **curatela** e **percentuais**."),
    bl("Convenção de **Nova York** (2007) e Protocolo: **emenda constitucional** (Decreto 6.949/2009), o **primeiro** tratado com esse status. "
       "**Marraqueche** (deficiência visual) também.",
       "Conceito: impedimento de **longo prazo** (físico, mental, intelectual ou sensorial) + **barreiras** = deficiência (**modelo social**); "
       "avaliação **biopsicossocial**.",
       "Discriminação inclui **recusa de adaptação razoável** e de tecnologia assistiva; ninguém é obrigado a usar ação afirmativa.",
       "**Capacidade civil plena**: casar, ter filhos, **conservar a fertilidade** (sem esterilização compulsória), guarda, tutela e adoção.",
       "**Curatela**: extraordinária, proporcional, pelo **menor tempo**; só atos **patrimoniais e negociais** (nunca corpo, sexualidade, "
       "matrimônio, saúde, trabalho, **voto**).",
       "**Decisão apoiada**: a própria pessoa escolhe **2 apoiadores** idôneos.",
       "Absolutamente incapaz: só o **menor de 16**.",
       "Escola privada **não cobra** a mais; sem tratamento **forçado**."),
    tb(["Percentual", "Onde"], [0.25, 0.75], [
        ("**2%**", "Vagas de estacionamento (mínimo 1)"),
        ("**10%**", "Dormitórios em hotéis (mínimo 1) e frota de táxis"),
        ("**1 a cada 20**", "Veículos adaptados em locadoras"),
    ]),
    nt("Crimes: discriminar, **1 a 3 anos** (2 a 5 pela mídia); apropriar-se de bens, **1 a 4**; abandonar, **6 meses a 3 anos**; reter cartão, "
       "**6 meses a 2 anos**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Nova York: **emenda**.",
       "Impedimento + **barreiras**.",
       "Recusar adaptação = **discriminar**.",
       "Capacidade **plena**.",
       "Sem esterilização forçada.",
       "Curatela: só **patrimônio**.",
       "Decisão apoiada: **2** apoiadores.",
       "Estacionamento: **2%**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PESSOA COM DEFICIÊNCIA",
    "rootSub": "Convenção de Nova York e LBI",
    "left": [
        {"label": "Status", "items": ["Emenda constitucional", "Decreto 6.949/2009", "Marraqueche também"]},
        {"label": "Conceito", "items": ["Longo prazo", "Interação com barreiras", "Biopsicossocial"]},
        {"label": "Princípios", "items": ["Autonomia", "Inclusão plena", "Acessibilidade"]},
        {"label": "Discriminação", "items": ["Recusa de adaptação", "Sem tecnologia assistiva", "Crime: 1 a 3 anos"]},
    ],
    "right": [
        {"label": "Capacidade", "items": ["Casar e ter filhos", "Sem esterilização", "Adotar e ser tutor"]},
        {"label": "Curatela", "items": ["Extraordinária", "Só patrimonial", "Menor tempo possível"]},
        {"label": "Apoio", "items": ["Decisão apoiada", "Dois apoiadores", "Escolha da pessoa"]},
        {"label": "Percentuais", "items": ["Estacionamento: 2%", "Hotéis: 10%", "Táxis: 10%"]},
    ],
}

QUIZ = quiz([
    ("C", "A Convenção de Nova York foi o primeiro tratado aprovado no Brasil com equivalência de emenda constitucional.", "Decreto 6.949/2009."),
    ("E", "Para a LBI, a deficiência decorre exclusivamente do impedimento físico, independentemente de barreiras.", "Resulta da interação do impedimento com barreiras."),
    ("C", "A recusa de adaptação razoável configura discriminação.", "LBI, art. 4º, § 1º."),
    ("E", "A deficiência afeta a capacidade civil para o casamento.", "Não afeta (art. 6º, I)."),
    ("C", "A curatela afeta somente os atos de natureza patrimonial e negocial.", "Art. 85."),
    ("E", "A curatela suspende o direito ao voto da pessoa com deficiência.", "Não alcança o voto (art. 85, § 1º)."),
    ("C", "Na tomada de decisão apoiada, a pessoa com deficiência escolhe ao menos duas pessoas idôneas.", "CC, art. 1.783-A."),
    ("E", "A pessoa com deficiência intelectual é absolutamente incapaz.", "Só os menores de 16 anos são absolutamente incapazes."),
    ("C", "Devem ser reservadas 2% das vagas de estacionamento a veículos que transportem pessoa com deficiência com mobilidade reduzida.", "Art. 47."),
    ("E", "As escolas privadas podem cobrar taxa adicional para custear o atendimento educacional especializado.", "É vedado (art. 28, § 1º)."),
], 10)

SOURCES = ["Decreto 6.949/2009; Decreto 9.522/2018; Lei 13.146/2015.", SRC_R]
