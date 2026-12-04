# -- coding: utf-8 --
"""Física · Leis de Newton e aplicações — RESUMO (revisão)."""
from common import *
from fis_newton_aprof import TOPIC

MATERIAL = material(
    "fis-newton-01", "FIS", TOPIC, "resumo",
    "Leis de Newton e aplicações", "Física · Mecânica",
    "fisica_newton", "Fisica_Newton_RESUMO.pdf",
    "Física  ·  Mecânica",
    ["Leis de Newton", "e aplicações"], RES_SUB,
    RES_ITEMS("as três leis, forças, atrito, blocos, elevador e plano inclinado"),
    "Tópico do edital: Leis de Newton e aplicações — Física",
    "Base: dinâmica do ensino médio; g = 10 m/s².", 30)

THEORY = [
    exam("O que a banca cobra", "**Inércia**, **ação e reação**, **atrito** na frenagem e contas com **F = m·a**."),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("**1ª lei**", "Resultante nula: **repouso ou MRU** (cinto, air bag)"),
        ("**2ª lei**", "**FR = m·a**; N = kg·m/s²"),
        ("**3ª lei**", "Mesma intensidade e direção, sentidos opostos, **corpos diferentes**: não se anulam"),
        ("**Peso x massa**", "**P = m·g**; massa não muda com o lugar"),
        ("**Normal**", "Perpendicular ao apoio; **não** é a reação do peso"),
        ("**Hooke**", "**F = k·x**"),
        ("**Atrito**", "Estático até **μe·N**; cinético **μc·N**; μe maior; **não** depende da área"),
        ("**Frenagem**", "**a = μ·g**; **d = v²/(2μg)**; ABS usa o atrito **estático**"),
        ("**Blocos**", "**a = F / (m1 + m2)**; tração acelera só o de trás"),
        ("**Elevador**", "Sobe acelerando: **N = m(g + a)**; desce acelerando: **m(g - a)**; queda livre: **0**"),
        ("**Plano inclinado**", "**a = g·sen θ** (sem atrito); **N = P·cos θ**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("MRU: resultante **nula**.",
       "**F = m·a**.",
       "Ação e reação: **corpos diferentes**.",
       "Normal **não** é reação do peso.",
       "μe **maior** que μc.",
       "Frenagem: **sem massa**.",
       "ABS: atrito **estático**.",
       "Rampa: **g·sen θ**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEIS DE NEWTON",
    "rootSub": "Física · Mecânica",
    "left": [
        {"label": "1ª lei", "items": ["Inércia", "Repouso ou MRU", "Cinto e air bag"]},
        {"label": "2ª lei", "items": ["F = m·a", "Mesmo sentido", "Newton = kg·m/s²"]},
        {"label": "3ª lei", "items": ["Ação e reação", "Corpos diferentes", "Não se anulam"]},
        {"label": "Forças", "items": ["Peso: mg", "Normal ao apoio", "Mola: kx"]},
    ],
    "right": [
        {"label": "Atrito", "items": ["μe maior que μc", "Sem área", "Pneu empurra o chão"]},
        {"label": "Frenagem", "items": ["a = μg", "d = v²/2μg", "ABS: estático"]},
        {"label": "Blocos", "items": ["a = F/(m1+m2)", "Tração no cabo", "Atwood"]},
        {"label": "Elevador e rampa", "items": ["N = m(g + a)", "Queda: N = 0", "Rampa: g·seno"]},
    ],
}

QUIZ = quiz([
    ("C", "O cinto de segurança atua contra a tendência do corpo do passageiro de manter seu estado de movimento, explicada pela 1ª lei de "
     "Newton.", "Inércia."),
    ("E", "Numa colisão entre um carro e um caminhão, o caminhão exerce sobre o carro força de intensidade maior que a que recebe dele.",
     "Ação e reação têm a mesma intensidade."),
    ("C", "Um corpo de 70 kg pesa 700 N onde g = 10 m/s².", "P = m·g."),
    ("E", "Massa e peso são grandezas equivalentes, ambas medidas em quilogramas.", "Peso é força, em newtons."),
    ("C", "Na frenagem apenas pelo atrito, a distância de parada não depende da massa do veículo.", "d = v²/(2μg)."),
    ("E", "Com rodas travadas, o carro aproveita o atrito estático e para em distância menor.", "Rodas travadas: atrito cinético, menor."),
    ("C", "Dois blocos de 2 kg e 3 kg, encostados, empurrados por força de 10 N sem atrito, têm aceleração de 2 m/s².", "a = 10 / 5."),
    ("E", "Num elevador que desce acelerando, a normal sobre o passageiro é maior que o peso dele.", "N = m(g - a): menor."),
    ("C", "No plano inclinado, a normal é igual à componente do peso perpendicular ao plano, P·cos θ, quando não há outras forças nessa direção.",
     "N = P·cos θ."),
    ("E", "Uma força resultante de 600 N aplicada a uma moto de 200 kg produz aceleração de 30 m/s².", "a = 600 / 200 = 3 m/s²."),
], 10)

SOURCES = ["Dinâmica do ensino médio; g = 10 m/s².", SRC_R]
