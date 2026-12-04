# -- coding: utf-8 --
"""Física · Eletricidade básica — RESUMO (revisão)."""
from common import *
from fis_eletricidade_aprof import TOPIC

MATERIAL = material(
    "fis-eletricidade-01", "FIS", TOPIC, "resumo",
    "Eletricidade básica", "Física · Eletricidade",
    "fisica_eletricidade", "Fisica_Eletricidade_RESUMO.pdf",
    "Física  ·  Eletricidade",
    ["Eletricidade", "básica"], RES_SUB,
    RES_ITEMS("eletrização, Coulomb, Ohm, potência, circuitos e segurança"),
    "Tópico do edital: Eletricidade básica — Física",
    "Base: eletricidade do ensino médio.", 25)

THEORY = [
    exam("O que a banca cobra", "**Eletrização**, **Ohm**, **potência e consumo**, **série x paralelo** e **segurança**."),
    tb(["Tema", "Fórmula ou regra"], [0.3, 0.7], [
        ("**Carga**", "**Q = n·e**; e = 1,6 × 10⁻¹⁹ C; iguais se repelem"),
        ("**Eletrização**", "Atrito: sinais **opostos**; contato: **mesmo** sinal; indução: oposto ao indutor"),
        ("**Coulomb**", "**F = k·q1·q2/d²**; dobrou d, F cai a **1/4**"),
        ("**Corrente**", "**i = Q/Δt** (A); sentido convencional **oposto** ao dos elétrons"),
        ("**Ohm**", "**U = R·i**; **R = ρ·L/A**"),
        ("**Potência**", "**P = U·i = R·i² = U²/R**"),
        ("**Consumo**", "**E = P·Δt** (kWh)"),
        ("**Série**", "Mesma **corrente**; Req = soma"),
        ("**Paralelo**", "Mesma **tensão**; Req menor que a menor; dois: **R1·R2/(R1 + R2)**"),
        ("**Medidores**", "Amperímetro em **série** (R nula); voltímetro em **paralelo** (R infinita)"),
        ("**Proteção**", "Fusível e disjuntor em **série**; DR contra fuga; aterramento"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Contato: **mesmo sinal**.",
       "Coulomb: **d²**.",
       "Corrente: contra os **elétrons**.",
       "Fio grosso: **menos R**.",
       "Tensão fixa: menos R, **mais P**.",
       "Casa: **paralelo**.",
       "Disjuntor: **série**.",
       "Curto: R **quase zero**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ELETRICIDADE",
    "rootSub": "Física · Básica",
    "left": [
        {"label": "Carga", "items": ["Quantizada", "Iguais se repelem", "Conservação"]},
        {"label": "Eletrização", "items": ["Atrito: opostos", "Contato: iguais", "Indução: oposto"]},
        {"label": "Coulomb", "items": ["F = kq1q2/d²", "Dobra d: F/4", "k = 9 × 10⁹"]},
        {"label": "Ohm", "items": ["U = R·i", "Fio grosso: menos R", "Efeito Joule"]},
    ],
    "right": [
        {"label": "Potência", "items": ["P = U·i", "P = U²/R", "Consumo em kWh"]},
        {"label": "Série", "items": ["Mesma corrente", "Req = soma", "Tensão se divide"]},
        {"label": "Paralelo", "items": ["Mesma tensão", "Req menor", "Instalação da casa"]},
        {"label": "Segurança", "items": ["Disjuntor em série", "Curto: corrente alta", "Classe C: sem água"]},
    ],
}

QUIZ = quiz([
    ("C", "Na eletrização por atrito, os dois corpos adquirem cargas de mesmo módulo e sinais opostos.", "Conservação da carga."),
    ("E", "Um corpo eletrizado positivamente recebeu prótons.", "Perdeu elétrons; os prótons não se movem."),
    ("C", "Um resistor de 20 Ω percorrido por 2 A está submetido a 40 V.", "U = R·i."),
    ("E", "Uma lâmpada de 100 W ligada por 10 horas consome 10 kWh.", "0,1 kW × 10 h = 1 kWh."),
    ("C", "Dois resistores iguais de 10 Ω em paralelo equivalem a 5 Ω.", "R/n = 10/2."),
    ("E", "Em uma associação em série, todos os resistores ficam submetidos à mesma tensão.", "Têm a mesma corrente; a tensão se divide."),
    ("C", "O voltímetro ideal, ligado em paralelo, tem resistência interna infinita.", "Para não desviar corrente."),
    ("E", "Em incêndio em equipamento energizado, o agente extintor mais indicado é a água.", "Água conduz; usar CO₂ ou pó químico."),
    ("C", "Um aparelho de 2.200 W ligado em 220 V é percorrido por corrente de 10 A.", "i = P/U."),
    ("E", "Aumentando o número de aparelhos ligados em paralelo em uma residência, a corrente total no circuito diminui.",
     "A resistência equivalente cai e a corrente total aumenta."),
], 10)

SOURCES = ["Eletricidade do ensino médio.", SRC_R]
