# -- coding: utf-8 --
"""Física · Magnetismo e eletromagnetismo — RESUMO (revisão)."""
from common import *
from fis_magnetismo_aprof import TOPIC

MATERIAL = material(
    "fis-magnetismo-01", "FIS", TOPIC, "resumo",
    "Magnetismo e eletromagnetismo", "Física · Eletromagnetismo",
    "fisica_magnetismo", "Fisica_Magnetismo_Eletromagnetismo_RESUMO.pdf",
    "Física  ·  Eletromagnetismo",
    ["Magnetismo e", "eletromagnetismo"], RES_SUB,
    RES_ITEMS("ímãs, campo de correntes, força magnética, indução e transformadores"),
    "Tópico do edital: Magnetismo e eletromagnetismo — Física",
    "Base: física do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Conceitos de ímãs**, **Faraday/Lenz** e o **transformador**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Polos", "Iguais repelem; opostos atraem; inseparáveis"),
        ("Linhas de campo", "Saem do N e entram no S"),
        ("Terra", "Norte geográfico ≈ sul magnético"),
        ("Fio", "B = μ0·i/(2πd); linhas circulares"),
        ("Solenoide", "B = μ0·n·i; campo uniforme; eletroímã"),
        ("Força na carga", "F = |q|·v·B·sen θ; parada ou paralela: zero"),
        ("Força no fio", "F = B·i·L·sen θ (motor)"),
        ("Fluxo", "Φ = B·A·cos θ (weber)"),
        ("Faraday", "Fluxo variável induz fem"),
        ("Lenz", "Corrente induzida se opõe à variação"),
        ("Transformador", "Up/Us = Np/Ns; só CA; potência conservada"),
        ("CA no Brasil", "60 Hz"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Não existe **monopolo**.",
       "Bússola: norte aponta o **norte geográfico**.",
       "Corrente **cria** campo.",
       "Ímã parado: **sem** indução.",
       "Gerador: mecânica → **elétrica**.",
       "Abaixou a tensão? A corrente **sobe**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ELETROMAGNETISMO",
    "rootSub": "Magnetismo e indução",
    "left": [
        {"label": "Ímãs", "items": ["Norte e sul", "Inseparáveis", "Iguais repelem"]},
        {"label": "Terra", "items": ["Grande ímã", "Bússola", "Norte geográfico"]},
        {"label": "Correntes", "items": ["Fio: circular", "Solenoide", "Eletroímã"]},
        {"label": "Força", "items": ["Carga em movimento", "Fio com corrente", "Paralela: zero"]},
    ],
    "right": [
        {"label": "Faraday", "items": ["Fluxo variável", "Fem induzida", "Mais rápido, maior"]},
        {"label": "Lenz", "items": ["Oposição", "Conservação", "Sinal de menos"]},
        {"label": "Máquinas", "items": ["Gerador", "Motor", "Transformador"]},
        {"label": "Correntes", "items": ["CC: pilhas", "CA: 60 Hz", "Transmissão"]},
    ],
}

QUIZ = quiz([
    ("C", "Não existe polo magnético isolado.", "Inseparabilidade."),
    ("E", "O norte da bússola aponta para o polo norte magnético da Terra.", "Aponta para o sul magnético (norte geográfico)."),
    ("C", "Corrente elétrica gera campo magnético ao seu redor.", "Oersted."),
    ("E", "A força magnética sobre uma carga é máxima quando ela se move paralelamente ao campo.", "É nula nesse caso."),
    ("C", "A variação do fluxo magnético em uma espira induz força eletromotriz.", "Faraday."),
    ("E", "A corrente induzida reforça a variação de fluxo que a produziu.", "Opõe-se (Lenz)."),
    ("C", "O gerador transforma energia mecânica em elétrica.", "Indução."),
    ("E", "Um transformador com Np = 200 e Ns = 1.000, ligado a 110 V, fornece 22 V.", "Fornece 550 V (elevador)."),
    ("C", "O transformador não funciona com corrente contínua constante.", "Sem fluxo variável."),
    ("E", "A tesla é a unidade de fluxo magnético.", "Fluxo: weber; campo: tesla."),
], 10)

SOURCES = ["Física do ensino médio.", SRC_R]
