# -- coding: utf-8 --
"""Direito Administrativo · Bens públicos — RESUMO (revisão)."""
from common import *
from da_bens_aprof import TOPIC

MATERIAL = material(
    "da-bens-01", "DA", TOPIC, "resumo",
    "Bens públicos", "Direito Administrativo · Bens públicos",
    "administrativo_bens_publicos", "Administrativo_Bens_Publicos_RESUMO.pdf",
    "Direito Administrativo  ·  Bens públicos",
    ["Bens", "públicos"], RES_SUB,
    RES_ITEMS("classificação, regime e uso privativo"),
    "Tópico do edital: Bens públicos — Direito Administrativo",
    "Base: CF; Código Civil, arts. 98 a 103.", 20)

THEORY = [
    exam("O que a banca cobra", "**Classificação**, **regime** e **uso privativo**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Conceito**", "Das pessoas jurídicas de direito público; estatais: privados (afetados a serviço: proteção)"),
        ("**Uso comum**", "Rios, mares, estradas, ruas, praças"),
        ("**Uso especial**", "Repartições, viaturas, escolas, hospitais"),
        ("**Dominicais**", "Patrimônio sem destinação: terras devolutas, prédios vazios"),
        ("**Afetação**", "Lei, ato ou fato; desafetação torna dominical"),
        ("**Regime**", "Inalienáveis enquanto afetados; impenhoráveis; imprescritíveis (sem usucapião); não oneráveis"),
        ("**Alienação**", "Interesse público, avaliação; imóveis: lei autorizativa e leilão"),
        ("**Ocupação irregular**", "Detenção; sem indenização (Súm. 619)"),
        ("**Uso privativo**", "Autorização (unilateral, precária, interesse do particular); permissão (unilateral, precária, interesse público); "
         "concessão (contrato)"),
        ("**União**", "Rios interestaduais, mar territorial, terrenos de marinha, recursos minerais, terras indígenas; fronteira 150 km"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Rodovia: **uso comum**.",
       "Repartição: **uso especial**.",
       "Terra devoluta: **dominical**.",
       "Usucapião: **nunca**.",
       "Dominical: **alienável**.",
       "Autorização: **precária**.",
       "Concessão: **contrato**.",
       "Fronteira: **150 km**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "BENS PÚBLICOS",
    "rootSub": "CC, arts. 98 a 103",
    "left": [
        {"label": "Uso comum", "items": ["Rodovias", "Rios", "Praças"]},
        {"label": "Uso especial", "items": ["Repartições", "Viaturas", "Escolas"]},
        {"label": "Dominicais", "items": ["Devolutas", "Prédios vazios", "Alienáveis"]},
        {"label": "Afetação", "items": ["Lei", "Ato", "Fato"]},
    ],
    "right": [
        {"label": "Regime", "items": ["Inalienável", "Impenhorável", "Imprescritível"]},
        {"label": "Uso privativo", "items": ["Autorização", "Permissão", "Concessão"]},
        {"label": "União", "items": ["Mar territorial", "Minérios", "Terras indígenas"]},
        {"label": "Súmulas", "items": ["340 STF", "619 STJ", "Detenção"]},
    ],
}

QUIZ = quiz([
    ("C", "As praças são bens de uso comum do povo.", "CC, art. 99, I."),
    ("E", "Os bens dominicais são inalienáveis.", "Podem ser alienados, com exigências legais."),
    ("C", "Os bens públicos não estão sujeitos a usucapião.", "Súmula 340 do STF."),
    ("E", "A permissão de uso tem natureza contratual.", "É ato unilateral e precário."),
    ("C", "A desafetação pode decorrer de lei.", "Também de ato ou fato."),
    ("E", "A viatura policial é bem dominical.", "Uso especial."),
    ("C", "Os terrenos de marinha são bens da União.", "CF, art. 20, VII."),
    ("E", "O particular que ocupa irregularmente bem público exerce posse.", "Mera detenção."),
    ("C", "Os bens públicos não podem ser objeto de penhora.", "Impenhorabilidade."),
    ("E", "A autorização de uso exige licitação em todos os casos.", "Em regra, dispensa."),
], 10)

SOURCES = ["CF; Código Civil; Lei 14.133/2021; súmulas.", SRC_R]
