# -- coding: utf-8 --
"""Direito Processual Penal · Medidas cautelares, liberdade provisória e fiança — RESUMO (revisão)."""
from common import *
from dpp_cautelares_aprof import TOPIC

MATERIAL = material(
    "dpp-cautelares-01", "DPP", TOPIC, "resumo",
    "Medidas cautelares, liberdade provisória e fiança", "Direito Processual Penal · Prisões",
    "dpp_cautelares", "DPP_Cautelares_Fianca_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 282 a 350-B",
    ["Cautelares, liberdade", "provisória e fiança"], RES_SUB,
    RES_ITEMS("art. 282, art. 319, fiança e inafiançáveis"),
    "Tópico do edital: Cautelares, liberdade provisória e fiança — Direito Processual Penal",
    "Base: CPP, arts. 282 a 350-B.", 25)

THEORY = [
    exam("O que a banca cobra", "**Regras do art. 282**, **rol do art. 319**, **fiança** e **inafiançáveis**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Art. 282**", "Necessidade e adequação; isoladas ou cumuladas; não de ofício; contraditório em 5 dias, salvo urgência"),
        ("**Descumprimento**", "Substitui, cumula ou, em último caso, preventiva"),
        ("**Art. 319**", "Comparecimento; proibição de lugares; de contato; de sair da comarca; recolhimento noturno; suspensão de função; internação "
         "provisória; fiança; monitoração"),
        ("**Art. 320**", "Sair do país: passaporte em 24 h"),
        ("**Liberdade provisória**", "Com ou sem fiança; inafiançável admite sem fiança; pobreza: dispensa (art. 350)"),
        ("**Quem concede**", "Delegado: pena máx. até 4 anos; juiz: demais, em 48 h"),
        ("**Valores**", "1 a 100 SM (até 4 anos); 10 a 200 SM (acima); reduz 2/3, aumenta 1.000 vezes"),
        ("**Obrigações**", "Comparecer; não mudar de residência; não se ausentar mais de 8 dias sem avisar"),
        ("**Quebra e perda**", "Quebra: metade; perda total: condenado não se apresenta"),
        ("**Inafiançáveis**", "Racismo, TTTH, grupos armados"),
        ("**Lei 15.280**", "Protetivas para crimes sexuais e vítimas vulneráveis (arts. 350-A e 350-B)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Cautelar: **não de ofício**.",
       "Contraditório: **5 dias**.",
       "Delegado: fiança até **4 anos**.",
       "Juiz: decide em **48 h**.",
       "Quebra: perde **metade**.",
       "Inafiançável: **liberdade sem fiança**.",
       "Ausência: **8 dias**.",
       "Passaporte: **24 h**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CAUTELARES",
    "rootSub": "Liberdade provisória e fiança",
    "left": [
        {"label": "Art. 282", "items": ["Necessidade", "Adequação", "Não de ofício"]},
        {"label": "Art. 319 (1)", "items": ["Comparecimento", "Lugares e contato", "Comarca"]},
        {"label": "Art. 319 (2)", "items": ["Recolhimento noturno", "Suspensão de função", "Internação"]},
        {"label": "Art. 319 (3)", "items": ["Fiança", "Monitoração", "Passaporte (320)"]},
    ],
    "right": [
        {"label": "Fiança", "items": ["Delegado: até 4", "Juiz: 48 h", "1 a 100 SM"]},
        {"label": "Obrigações", "items": ["Comparecer", "Residência", "8 dias"]},
        {"label": "Quebra", "items": ["Metade", "Perda total", "Cassação"]},
        {"label": "Inafiançáveis", "items": ["Racismo", "TTTH", "Grupos armados"]},
    ],
}

QUIZ = quiz([
    ("C", "A monitoração eletrônica é medida cautelar diversa da prisão.", "Art. 319, IX."),
    ("E", "O delegado pode conceder fiança em crime com pena máxima de 6 anos.", "Só até 4 anos."),
    ("C", "O quebramento da fiança importa a perda de metade do seu valor.", "Art. 343."),
    ("E", "As cautelares dispensam sempre o contraditório prévio.", "Contraditório em 5 dias, salvo urgência."),
    ("C", "O crime de tortura é inafiançável.", "CF, art. 5º, XLIII."),
    ("E", "Crime inafiançável impede qualquer forma de liberdade provisória.", "Cabe sem fiança."),
    ("C", "O juiz pode dispensar a fiança do preso pobre.", "Art. 350."),
    ("E", "A suspensão do exercício de função pública não está prevista no rol do art. 319.", "Inciso VI."),
    ("C", "A fiança pode ser prestada enquanto não transitar em julgado a sentença condenatória.", "Art. 334."),
    ("E", "O condenado que não se apresenta para cumprir a pena perde metade do valor da fiança.", "Perde a totalidade (art. 344)."),
], 10)

SOURCES = ["CPP, arts. 282 a 350-B; CF, art. 5º.", SRC_R]
