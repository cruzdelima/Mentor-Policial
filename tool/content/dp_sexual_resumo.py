# -- coding: utf-8 --
"""Direito Penal · Crimes contra a dignidade sexual — RESUMO (revisão)."""
from common import *
from dp_sexual_aprof import TOPIC

MATERIAL = material(
    "dp-sexual-01", "DP", TOPIC, "resumo",
    "Crimes contra a dignidade sexual", "Direito Penal · Parte Especial",
    "direito_penal_dignidade_sexual", "Direito_Penal_Dignidade_Sexual_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 213 a 234-C",
    ["Crimes contra a", "dignidade sexual"], RES_SUB,
    RES_ITEMS("estupro, importunação, assédio, vulneráveis e ação penal"),
    "Tópico do edital: Crimes contra a dignidade sexual — Direito Penal",
    "Base: CP, arts. 213 a 234-C (Leis 15.280/2025 e 15.353/2026).", 20)

THEORY = [
    exam("O que a banca cobra", "**Distinções** entre os tipos e as **penas novas** dos crimes contra vulnerável."),
    tb(["Crime", "Pena e ponto-chave"], [0.32, 0.68], [
        ("Estupro", "Violência ou grave ameaça: **6 a 10**; vítima 14 a 18 ou lesão grave: **8 a 12**; morte: **12 a 30**"),
        ("Tipo misto", "Conjunção **e** ato libidinoso, mesmo contexto: crime **único**"),
        ("Violação mediante fraude", "**2 a 6**"),
        ("Importunação (215-A)", "**Sem anuência**, sem violência: **1 a 5**"),
        ("Assédio (216-A)", "**Superior hierárquico**: detenção **1 a 2**"),
        ("Registro da intimidade", "Detenção **6 meses a 1 ano**; montagem também"),
        ("Estupro de vulnerável", "**< 14** ou sem resistência: **10 a 18**; lesão grave **12 a 24**; morte **20 a 40**"),
        ("Presunção", "**Absoluta** (§ 4º-A, Lei 15.353/2026; Súm. **593**)"),
        ("Arts. 218 a 218-B", "**6 a 14**; **5 a 12**; **7 a 16** (Lei 15.280/2025)"),
        ("Divulgação (218-C)", "**4 a 10**; vingança ou relação íntima: **+1/3 a 2/3**"),
        ("Ação penal", "**Pública incondicionada** (art. 225)"),
        ("Aumentos", "Concurso: **+1/4**; autoridade/parente: **+ metade**; coletivo ou corretivo: **+1/3 a 2/3**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Estupro: **crime comum**.",
       "Sem violência e sem anuência: **importunação**.",
       "Assédio: precisa de **hierarquia**.",
       "Vulnerável: **10 a 18** anos de pena.",
       "Consentimento do menor de 14: **irrelevante**.",
       "Ação: **incondicionada**.",
       "Concurso de pessoas: **+1/4**.",
       "Gravidez: **+ metade a 2/3**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DIGNIDADE SEXUAL",
    "rootSub": "arts. 213 a 234-C",
    "left": [
        {"label": "Estupro", "items": ["Violência ou ameaça", "6 a 10 anos", "Crime comum"]},
        {"label": "Sem violência", "items": ["Fraude: 2 a 6", "Importunação: 1 a 5", "Sem anuência"]},
        {"label": "Assédio", "items": ["Superior hierárquico", "Detenção 1 a 2", "Menor de 18: + 1/3"]},
        {"label": "Intimidade", "items": ["Registro: 216-B", "Divulgação: 4 a 10", "Vingança: aumenta"]},
    ],
    "right": [
        {"label": "Vulnerável", "items": ["Menor de 14", "Sem resistência", "10 a 18 anos"]},
        {"label": "Presunção", "items": ["Absoluta", "Consentimento: nada", "Súmula 593"]},
        {"label": "Ação penal", "items": ["Incondicionada", "Lei 13.718/2018", "Segredo de justiça"]},
        {"label": "Aumentos", "items": ["Concurso: + 1/4", "Parente: + metade", "Coletivo: 1/3 a 2/3"]},
    ],
}

QUIZ = quiz([
    ("C", "O estupro admite homem ou mulher como sujeito ativo ou passivo.", "Crime comum."),
    ("E", "A importunação sexual pressupõe violência ou grave ameaça.", "Pressupõe ausência de anuência; com violência, é estupro."),
    ("C", "Desde a Lei 15.280/2025, o estupro de vulnerável é punido com reclusão de dez a dezoito anos e multa.", "Art. 217-A."),
    ("E", "O consentimento do menor de 14 anos afasta o estupro de vulnerável se ele tiver experiência sexual anterior.", "Súmula 593 do STJ; art. 217-A, § 5º."),
    ("C", "Os crimes contra a liberdade sexual são de ação penal pública incondicionada.", "Art. 225."),
    ("E", "O assédio sexual dispensa relação de hierarquia ou ascendência.", "É elementar do art. 216-A."),
    ("C", "A pena do estupro é aumentada de um quarto se cometido em concurso de duas ou mais pessoas.", "Art. 226, I."),
    ("E", "A divulgação de cena de nudez sem consentimento é punida com detenção de seis meses a um ano.", "Reclusão de 4 a 10 anos e multa (art. 218-C, Lei 15.280/2025)."),
    ("C", "Pratica estupro de vulnerável quem mantém relação sexual com pessoa embriagada que não pode oferecer resistência.", "Art. 217-A, § 1º."),
    ("E", "O estupro de vítima de 16 anos é punido com a pena do estupro de vulnerável.", "É estupro qualificado (art. 213, § 1º): 8 a 12 anos."),
], 10)

SOURCES = ["CP, arts. 213 a 234-C; Leis 13.718/2018, 15.280/2025 e 15.353/2026; Súmula 593 do STJ.", SRC_R]
