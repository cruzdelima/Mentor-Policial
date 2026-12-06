# -- coding: utf-8 --
"""Direito Processual Penal · Medidas assecuratórias — RESUMO (revisão)."""
from common import *
from dpp_assecuratorias_aprof import TOPIC

MATERIAL = material(
    "dpp-assecuratorias-01", "DPP", TOPIC, "resumo",
    "Medidas assecuratórias", "Direito Processual Penal · Medidas assecuratórias",
    "dpp_assecuratorias", "DPP_Medidas_Assecuratorias_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 125 a 144-A",
    ["Medidas", "assecuratórias"], RES_SUB,
    RES_ITEMS("sequestro, hipoteca legal, arresto e alienação antecipada"),
    "Tópico do edital: Medidas assecuratórias — Direito Processual Penal",
    "Base: CPP, arts. 125 a 144-A.", 18)

THEORY = [
    exam("O que a banca cobra", "**Origem do bem** (ilícita ou lícita) e os prazos de **60** e **15 dias**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Sequestro", "Bens adquiridos com os **proventos** do crime, ainda que com terceiro"),
        ("Requisito", "**Indícios veementes** da origem ilícita"),
        ("Momento", "Qualquer fase, **até antes da denúncia**; MP, ofendido, representação do delegado"),
        ("Levantamento", "Sem ação penal em **60 dias**; caução do terceiro; absolvição ou extinção"),
        ("Embargos", "Acusado e terceiro de boa-fé: julgados **após o trânsito**"),
        ("Hipoteca legal", "**Imóveis lícitos**; certeza da infração + indícios suficientes de autoria"),
        ("Arresto prévio", "Revogado se a hipoteca não for inscrita em **15 dias**"),
        ("Arresto de móveis", "Sem imóveis ou imóveis insuficientes"),
        ("MP promove", "Interesse da Fazenda ou ofendido **pobre**"),
        ("Após a condenação", "Leilão (sequestro); autos ao **cível** (hipoteca/arresto)"),
        ("Art. 133-A", "Uso do bem pelos **órgãos de segurança pública**"),
        ("Alienação antecipada", "Deterioração; 2º leilão em 10 dias, mínimo **80%**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Dinheiro do crime: **sequestro**.",
       "Bem lícito: **hipoteca** ou **arresto**.",
       "Sequestro sem ação em **60 dias**: cai.",
       "Arresto sem hipoteca em **15 dias**: cai.",
       "Absolvição: levanta tudo.",
       "Bem pode servir à **polícia** (133-A).",
       "Leilão antecipado: mínimo **80%**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ASSECURATÓRIAS",
    "rootSub": "CPP, arts. 125 a 144-A",
    "left": [
        {"label": "Sequestro", "items": ["Origem ilícita", "Indícios veementes", "Até com terceiro"]},
        {"label": "Levantamento", "items": ["Sem ação: 60 dias", "Caução do terceiro", "Absolvição"]},
        {"label": "Embargos", "items": ["Acusado", "Terceiro de boa-fé", "Após o trânsito"]},
        {"label": "Destino", "items": ["Leilão público", "Uso pela polícia", "Fundo Penitenciário"]},
    ],
    "right": [
        {"label": "Hipoteca legal", "items": ["Imóveis lícitos", "Certeza da infração", "Pedido do ofendido"]},
        {"label": "Arresto", "items": ["Prévio: 15 dias", "Móveis penhoráveis", "Falta de imóveis"]},
        {"label": "MP promove", "items": ["Fazenda Pública", "Ofendido pobre", "A requerimento"]},
        {"label": "Alienação", "items": ["Deterioração", "Leilão eletrônico", "Mínimo de 80%"]},
    ],
}

QUIZ = quiz([
    ("C", "O sequestro recai sobre bens adquiridos com os proventos da infração, ainda que transferidos a terceiro.", "Art. 125."),
    ("E", "A hipoteca legal exige apenas indícios veementes da origem ilícita do imóvel.", "Exige certeza da infração e indícios suficientes de autoria (art. 134)."),
    ("C", "O sequestro será levantado se a ação penal não for intentada em sessenta dias da conclusão da diligência.", "Art. 131, I."),
    ("E", "O arresto prévio do imóvel é revogado se a hipoteca legal não for inscrita em trinta dias.", "Quinze dias (art. 136)."),
    ("C", "A absolvição do réu por sentença irrecorrível leva ao levantamento do arresto e ao cancelamento da hipoteca.", "Art. 141."),
    ("E", "O sequestro só pode ser decretado após o recebimento da denúncia.", "Pode ser antes da denúncia (art. 127)."),
    ("C", "O juiz pode autorizar o uso de bem sequestrado pelos órgãos de segurança pública, se houver interesse público.", "Art. 133-A."),
    ("E", "No segundo leilão da alienação antecipada, o valor mínimo é de 50% da avaliação.", "80% (art. 144-A, § 2º)."),
    ("C", "Os embargos do terceiro de boa-fé só serão julgados após o trânsito em julgado da sentença condenatória.", "Art. 130, parágrafo único."),
    ("E", "O Ministério Público nunca pode promover a hipoteca legal, que é medida privativa do ofendido.", "Art. 142."),
], 10)

SOURCES = ["CPP, arts. 125 a 144-A.", SRC_R]
