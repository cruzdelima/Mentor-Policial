# -- coding: utf-8 --
"""Direito Penal · Princípios do Direito Penal — RESUMO (revisão)."""
from common import *
from dp_principios_aprof import TOPIC

MATERIAL = material(
    "dp-principios-01", "DP", TOPIC, "resumo",
    "Princípios do Direito Penal", "Direito Penal · Fundamentos",
    "direito_penal_principios", "Direito_Penal_Principios_RESUMO.pdf",
    "Direito Penal  ·  CF, art. 5º, e Código Penal, art. 1º",
    ["Princípios do", "Direito Penal"], RES_SUB,
    RES_ITEMS("legalidade, intervenção mínima, insignificância e princípios da pena"),
    "Tópico do edital: Princípios do Direito Penal — Direito Penal",
    "Base: CF, art. 5º; CP, art. 1º; súmulas do STJ.", 20)

THEORY = [
    exam("O que a banca cobra", "**Legalidade**, **insignificância** e as **vedações** de pena da CF."),
    tb(["Princípio", "Regra"], [0.32, 0.68], [
        ("Reserva legal", "Só **lei** federal; **MP não** cria crime"),
        ("Anterioridade", "Lei **anterior**; retroage só para **beneficiar**"),
        ("Taxatividade", "Tipo **claro e preciso**"),
        ("Analogia", "Só ***in bonam partem***"),
        ("Lei penal em branco", "Homogênea (lei) ou heterogênea (ato infralegal); é **válida**"),
        ("Intervenção mínima", "*Ultima ratio*: **subsidiariedade** e **fragmentariedade**"),
        ("Insignificância", "Exclui **tipicidade material**; 4 vetores do STF"),
        ("Sem insignificância", "Adm. pública (**Súm. 599**), violência doméstica (**Súm. 589**), violência ou grave ameaça"),
        ("Descaminho", "Insignificância até **R$ 20 mil**"),
        ("Lesividade", "Sem punir autolesão, pensamento, modo de ser"),
        ("Culpabilidade", "Sem **responsabilidade objetiva**"),
        ("Pessoalidade", "Pena não passa do condenado; reparação passa **até a herança**"),
        ("Humanidade", "Sem morte (salvo **guerra declarada**), perpétua, forçados, banimento, cruéis"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**MP** não cria crime.",
       "Analogia: só **a favor**.",
       "Insignificância: **tipicidade material**.",
       "Adm. pública: **sem** bagatela (exceto descaminho).",
       "Violência doméstica: **sem** bagatela.",
       "Pequeno valor **≠** insignificante.",
       "Pena **não** passa do condenado.",
       "Morte: só em **guerra declarada**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PRINCÍPIOS",
    "rootSub": "Direito Penal",
    "left": [
        {"label": "Legalidade", "items": ["Reserva legal", "Anterioridade", "Taxatividade"]},
        {"label": "Analogia", "items": ["Só a favor do réu", "Interpretação extensiva", "Lei em branco válida"]},
        {"label": "Intervenção mínima", "items": ["Ultima ratio", "Subsidiariedade", "Fragmentariedade"]},
        {"label": "Insignificância", "items": ["Tipicidade material", "4 vetores do STF", "Descaminho: R$ 20 mil"]},
    ],
    "right": [
        {"label": "Sem bagatela", "items": ["Adm. pública: 599", "Doméstica: 589", "Violência ou ameaça"]},
        {"label": "Lesividade", "items": ["Bem alheio", "Sem autolesão", "Sem direito do autor"]},
        {"label": "Culpabilidade", "items": ["Dolo ou culpa", "Sem resp. objetiva", "Limita a pena"]},
        {"label": "Penas vedadas", "items": ["Morte (salvo guerra)", "Perpétua, banimento", "Forçados, cruéis"]},
    ],
}

QUIZ = quiz([
    ("C", "Somente lei em sentido estrito pode definir crimes e cominar penas.", "CF, art. 5º, XXXIX."),
    ("E", "A medida provisória pode tratar de direito penal em caso de urgência.", "CF, art. 62, § 1º, I, *b*."),
    ("C", "O princípio da insignificância afasta a tipicidade material da conduta.", "Doutrina e jurisprudência do STF."),
    ("E", "O princípio da insignificância aplica-se a crime de lesão corporal praticado contra mulher no âmbito doméstico.", "Súmula 589 do STJ."),
    ("C", "A analogia *in malam partem* é vedada no Direito Penal.", "Legalidade."),
    ("E", "O STJ admite a insignificância em qualquer crime contra a administração pública.", "Súmula 599 do STJ (com a exceção do descaminho)."),
    ("C", "Nenhuma pena passará da pessoa do condenado.", "CF, art. 5º, XLV."),
    ("E", "A pena de caráter perpétuo é admitida em caso de guerra declarada.", "Só a pena de morte é ressalvada para a guerra declarada (CF, art. 5º, XLVII)."),
    ("C", "Pela fragmentariedade, o Direito Penal protege apenas os bens jurídicos mais importantes.", "Intervenção mínima."),
    ("E", "A lei penal em branco é inconstitucional por ofensa à reserva legal.", "É válida, pois o núcleo da conduta está na lei."),
], 10)

SOURCES = ["CF, art. 5º; CP, art. 1º; Súmulas 502, 589 e 599 do STJ.", SRC_R]
