# -- coding: utf-8 --
"""Direito Penal · Crimes contra o patrimônio — RESUMO (revisão)."""
from common import *
from dp_patrimonio_aprof import TOPIC

MATERIAL = material(
    "dp-patrimonio-01", "DP", TOPIC, "resumo",
    "Crimes contra o patrimônio", "Direito Penal · Parte Especial",
    "direito_penal_patrimonio", "Direito_Penal_Crimes_Contra_Patrimonio_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 155 a 183-A",
    ["Crimes contra", "o patrimônio"], RES_SUB,
    RES_ITEMS("furto, roubo, extorsão, estelionato, receptação e imunidades"),
    "Tópico do edital: Crimes contra o patrimônio — Direito Penal",
    "Base: CP, arts. 155 a 183-A (atualizado até 2026).", 25)

THEORY = [
    exam("O que a banca cobra", "As **penas novas de 2026** e as súmulas de **consumação**."),
    tb(["Crime", "Pena e ponto-chave"], [0.32, 0.68], [
        ("Furto simples", "**1 a 6**; noturno **+1/3**; privilégio compatível com qualificadora objetiva (Súm. **511**)"),
        ("Furto qualificado", "**2 a 8**; explosivo, eletrônico, celular, veículo, animal, arma: **4 a 10**"),
        ("Roubo simples", "**6 a 10**"),
        ("Majorantes do roubo", "**1/3 a 1/2**; arma de fogo **+2/3**; restrita: **dobro**"),
        ("Latrocínio", "**24 a 30**; juiz singular (Súm. **603**); morte consumada = consumado (Súm. **610**)"),
        ("Consumação", "**Inversão da posse** (Súm. **582** STJ)"),
        ("Extorsão", "**4 a 10**; **formal** (Súm. **96**); vítima colabora"),
        ("Sequestro relâmpago", "**6 a 12**"),
        ("Extorsão mediante sequestro", "**8 a 15**; morte: **24 a 30**; delação: **1/3 a 2/3**"),
        ("Estelionato", "**1 a 5**; eletrônico **4 a 8**; ação **incondicionada** (2026)"),
        ("Receptação", "**2 a 6**; comercial **3 a 8**; culposa: detenção"),
        ("Imunidade (181)", "Cônjuge, ascendente, descendente: **isento**"),
        ("Sem imunidade (183)", "Violência, **estranho**, vítima **≥ 60 anos**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Furto **1 a 6**; roubo **6 a 10**.",
       "Latrocínio **24 a 30**.",
       "Celular furtado: **4 a 10**.",
       "Consumação: **inversão da posse**.",
       "Extorsão: **formal**.",
       "Estelionato: ação **incondicionada**.",
       "Receptação: **2 a 6**.",
       "Idoso: **sem** imunidade."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PATRIMÔNIO",
    "rootSub": "arts. 155 a 183-A",
    "left": [
        {"label": "Furto", "items": ["Simples: 1 a 6", "Qualificado: 2 a 8", "Celular: 4 a 10"]},
        {"label": "Roubo", "items": ["Simples: 6 a 10", "Arma de fogo: +2/3", "Restrita: dobro"]},
        {"label": "Latrocínio", "items": ["24 a 30 anos", "Juiz singular", "Morte: consumado"]},
        {"label": "Extorsão", "items": ["Formal: Súm. 96", "Relâmpago: 6 a 12", "Sequestro: 8 a 15"]},
    ],
    "right": [
        {"label": "Apropriação", "items": ["Posse anterior", "Dolo posterior", "1 a 4 anos"]},
        {"label": "Estelionato", "items": ["1 a 5 anos", "Eletrônico: 4 a 8", "Incondicionada"]},
        {"label": "Receptação", "items": ["Dolosa: 2 a 6", "Comercial: 3 a 8", "Animal: 3 a 8"]},
        {"label": "Imunidades", "items": ["Cônjuge e parentes", "Sem violência", "Vítima < 60 anos"]},
    ],
}

QUIZ = quiz([
    ("C", "O roubo simples é punido com reclusão de seis a dez anos.", "Lei 15.397/2026."),
    ("E", "O furto simples é punido com reclusão de um a quatro anos.", "Passou a 1 a 6 anos (Lei 15.397/2026)."),
    ("C", "O latrocínio é punido com reclusão de vinte e quatro a trinta anos.", "Art. 157, § 3º, II."),
    ("E", "A extorsão é crime material, que se consuma com o recebimento da vantagem.", "Súmula 96 do STJ."),
    ("C", "O estelionato é, atualmente, crime de ação penal pública incondicionada.", "Revogação do § 5º do art. 171 (Lei 15.397/2026)."),
    ("E", "A receptação dolosa simples é punida com reclusão de um a quatro anos.", "2 a 6 anos (Lei 15.397/2026)."),
    ("C", "O furto e o roubo consumam-se com a inversão da posse, ainda que breve.", "Súmula 582 do STJ; Tema 934."),
    ("E", "O filho que furta o pai de 70 anos é isento de pena.", "A imunidade não se aplica se a vítima tem 60 anos ou mais (art. 183, III)."),
    ("C", "O furto qualificado é punido com reclusão de dois a oito anos.", "Art. 155, § 4º."),
    ("E", "O latrocínio é julgado pelo tribunal do júri.", "Súmula 603 do STF."),
], 10)

SOURCES = ["CP, arts. 155 a 183-A; Súmulas 603 e 610 do STF; Súmulas 96, 511 e 582 do STJ.", SRC_R]
