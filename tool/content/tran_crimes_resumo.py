# -- coding: utf-8 --
"""Legislação de Trânsito · Crimes de trânsito — RESUMO (revisão)."""
from common import *
from tran_crimes_aprof import TOPIC

MATERIAL = material(
    "tran-crimes-01", "TRAN", TOPIC, "resumo",
    "Crimes de trânsito", "Legislação de Trânsito · CTB",
    "transito_crimes", "Transito_Crimes_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 291 a 312-B",
    ["Crimes", "de trânsito"], RES_SUB,
    RES_ITEMS("penas, exceções da Lei 9.099/1995, flagrante e súmulas"),
    "Tópico do edital: Crimes de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 291 a 312-B; Súmulas 720 do STF e 575 do STJ.", 30)

THEORY = [
    exam("O que a banca cobra", "**Penas** (reclusão x detenção), exceções da **Lei 9.099/1995**, **flagrante** e tipo de **perigo**."),
    tb(["Crime", "Pena"], [0.52, 0.48], [
        ("302 Homicídio culposo", "Detenção **2 a 4**"),
        ("302, § 3º com álcool ou droga", "**Reclusão 5 a 8**"),
        ("303 Lesão culposa", "Detenção **6 m a 2**"),
        ("303, § 2º álcool + lesão grave", "**Reclusão 2 a 5**"),
        ("304 Omissão de socorro / 305 Fuga", "Detenção **6 m a 1**, ou multa"),
        ("306 Embriaguez", "Detenção **6 m a 3** (perigo **abstrato**)"),
        ("307 Violar suspensão judicial", "Detenção **6 m a 1** + nova suspensão"),
        ("308 Racha (risco)", "Detenção **6 m a 3**; lesão grave: **reclusão 3 a 6**; morte: **reclusão 5 a 10**"),
        ("309 Sem CNH gerando perigo", "Detenção **6 m a 1**, ou multa (perigo **concreto**)"),
        ("310 Entregar a direção", "Detenção **6 m a 1**, ou multa (perigo **abstrato**, Súmula 575)"),
        ("311 Velocidade perto de escola", "Detenção **6 m a 1**, ou multa (perigo **concreto**)"),
        ("312 Inovar no local", "Detenção **6 m a 1**, ou multa"),
    ]),
    bl("Aumento de **1/3 à metade** (302 e 303): sem CNH; faixa ou calçada; sem socorro; motorista profissional de passageiros.",
       "Lesão culposa: composição, transação e representação, **salvo** álcool, racha e **50 km/h** acima (inquérito obrigatório).",
       "Socorro **pronto e integral**: **sem flagrante e sem fiança**.",
       "Suspensão judicial: **2 meses a 5 anos**; cautelar de ofício, pelo MP ou por representação da autoridade policial.",
       "Álcool nos arts. 302, § 3º, e 303, § 2º: **não cabe** substituição por restritiva de direitos (art. 312-B)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Homicídio: **2 a 4**.",
       "Com álcool: **5 a 8**.",
       "Racha com morte: **5 a 10**.",
       "Etilômetro: **0,3 mg/L** (0,34 lido).",
       "Socorro: **sem flagrante**.",
       "9.099: exceto **50 km/h**.",
       "309: perigo **concreto**.",
       "310: Súmula **575**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIMES DE TRÂNSITO",
    "rootSub": "CTB, arts. 291 a 312-B",
    "left": [
        {"label": "Gerais", "items": ["CP, CPP e 9.099", "Suspensão: 2 m a 5 anos", "Socorro: sem flagrante"]},
        {"label": "Lesão culposa", "items": ["Transação cabe", "Exceto álcool e racha", "Exceto 50 km/h"]},
        {"label": "302 e 303", "items": ["Aumento de 1/3 a 1/2", "Álcool: reclusão", "Sem substituição"]},
        {"label": "304 e 305", "items": ["Socorro: subsidiário", "Morte instantânea", "Fuga: constitucional"]},
    ],
    "right": [
        {"label": "306", "items": ["6 dg ou 0,3 mg/L", "Sinais ou vídeo", "Perigo abstrato"]},
        {"label": "308", "items": ["Gera risco", "Lesão grave: 3 a 6", "Morte: 5 a 10"]},
        {"label": "309 e 311", "items": ["Perigo concreto", "Súmula 720 STF", "Escolas e hospitais"]},
        {"label": "307 e 310", "items": ["Suspensão judicial", "Entregar a direção", "Súmula 575 STJ"]},
    ],
}

QUIZ = quiz([
    ("C", "A lesão corporal culposa no trânsito é punida com detenção de seis meses a dois anos.", "Art. 303."),
    ("E", "O crime de racha que resulta em lesão corporal grave é punido com detenção de seis meses a três anos.",
     "Reclusão de 3 a 6 anos (art. 308, § 1º)."),
    ("C", "O crime de embriaguez ao volante se caracteriza com concentração igual ou superior a 0,3 mg de álcool por litro de ar alveolar.",
     "Art. 306, § 1º, I."),
    ("E", "O condutor que presta socorro imediato à vítima deve ser preso em flagrante, mas pode prestar fiança.",
     "Não se impõe flagrante nem se exige fiança (art. 301)."),
    ("C", "Para o STJ, entregar a direção a pessoa não habilitada é crime independentemente de perigo concreto.", "Súmula 575."),
    ("E", "O crime de dirigir sem habilitação do art. 309 dispensa a demonstração de perigo de dano.", "Exige perigo de dano."),
    ("C", "A suspensão cautelar da habilitação pode ser decretada pelo juiz mediante representação da autoridade policial.", "Art. 294."),
    ("E", "Aplica-se a transação penal à lesão culposa causada por condutor embriagado.", "Exceção do art. 291, § 1º, I."),
    ("C", "Afastar-se do local do sinistro para fugir à responsabilidade penal ou civil é crime punido com detenção de seis meses a um ano, ou "
     "multa.", "Art. 305."),
    ("E", "A pena de suspensão da habilitação começa a correr mesmo enquanto o condenado estiver preso.",
     "Não se inicia enquanto estiver recolhido a estabelecimento prisional (art. 293, § 2º)."),
], 10)

SOURCES = ["CTB, arts. 291 a 312-B; Súmulas 720 do STF e 575 do STJ.", SRC_R]
