# -- coding: utf-8 --
"""Física · Quantidade de movimento, impulso e colisões — RESUMO (revisão)."""
from common import *
from fis_momento_aprof import TOPIC

MATERIAL = material(
    "fis-momento-01", "FIS", TOPIC, "resumo",
    "Quantidade de movimento, impulso e colisões", "Física · Mecânica",
    "fisica_momento", "Fisica_Momento_RESUMO.pdf",
    "Física  ·  Mecânica",
    ["Impulso e", "colisões"], RES_SUB,
    RES_ITEMS("quantidade de movimento, impulso, conservação e colisões"),
    "Tópico do edital: Quantidade de movimento, impulso e colisões — Física",
    "Base: mecânica do ensino médio.", 25)

THEORY = [
    exam("O que a banca cobra", "**Conservação de Q** em colisões, **teorema do impulso** (air bag) e **tipos de colisão**."),
    tb(["Tema", "Fórmula ou regra"], [0.3, 0.7], [
        ("**Quantidade de movimento**", "**Q = m·v**, vetorial, kg·m/s"),
        ("**Impulso**", "**I = F·Δt**, N·s; área do gráfico **F x t**"),
        ("**Teorema do impulso**", "**I = ΔQ**: F·Δt = m·Δv"),
        ("**Cinto e air bag**", "Mesmo ΔQ, **mais tempo**, **menos força** média"),
        ("**Conservação**", "Sistema isolado: **Q antes = Q depois**"),
        ("**Recuo**", "m projétil·v projétil = m arma·v arma"),
        ("**Restituição**", "**e = afastamento / aproximação**"),
        ("**Elástica (e = 1)**", "Conserva Q e **Ec**; massas iguais **trocam** de velocidade"),
        ("**Parcialmente elástica**", "Conserva Q; perde parte da Ec"),
        ("**Perfeitamente inelástica (e = 0)**", "Conserva Q; corpos **juntos**; maior perda de Ec"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Q é **vetorial**.",
       "Impulso em **N·s**.",
       "**I = ΔQ**.",
       "Air bag: **mais tempo**.",
       "Q **sempre** se conserva.",
       "Ec: só na **elástica**.",
       "Inelástica: **juntos**.",
       "Massas iguais: **trocam**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "IMPULSO E COLISÕES",
    "rootSub": "Física · Mecânica",
    "left": [
        {"label": "Quantidade", "items": ["Q = m·v", "Vetorial", "kg·m/s"]},
        {"label": "Impulso", "items": ["I = F·Δt", "N·s", "Área de F x t"]},
        {"label": "Teorema", "items": ["I = ΔQ", "Mais tempo", "Menos força"]},
        {"label": "Conservação", "items": ["Sistema isolado", "Recuo de arma", "Explosão"]},
    ],
    "right": [
        {"label": "Elástica", "items": ["e = 1", "Conserva Ec", "Trocam velocidade"]},
        {"label": "Parcial", "items": ["0 < e < 1", "Conserva Q", "Perde Ec"]},
        {"label": "Inelástica", "items": ["e = 0", "Seguem juntos", "Maior perda"]},
        {"label": "Perícia", "items": ["Q antes = Q depois", "Marca de frenagem", "Velocidade de impacto"]},
    ],
}

QUIZ = quiz([
    ("C", "Um caminhão de 10 t a 2 m/s tem a mesma quantidade de movimento que um carro de 1.000 kg a 20 m/s.", "Ambos: 20.000 kg·m/s."),
    ("E", "Quantidade de movimento e energia cinética são grandezas vetoriais.", "Só a quantidade de movimento é vetorial."),
    ("C", "O impulso pode ser medido em N·s ou em kg·m/s.", "Unidades equivalentes."),
    ("E", "O cinto de segurança reduz a força sobre o passageiro porque diminui o tempo de parada.", "Ele aumenta o tempo de parada."),
    ("C", "Na explosão de um corpo inicialmente em repouso, a quantidade de movimento total dos fragmentos é nula.", "Conservação."),
    ("E", "Na colisão parcialmente elástica, a quantidade de movimento total diminui.", "Q se conserva em qualquer colisão."),
    ("C", "Na colisão perfeitamente inelástica, os corpos seguem juntos após o choque.", "e = 0."),
    ("E", "O coeficiente de restituição de uma colisão elástica é igual a zero.", "É igual a 1."),
    ("C", "Um carro de 800 kg a 15 m/s choca-se com outro de 1.200 kg, parado, e seguem juntos a 6 m/s.", "12.000 / 2.000 = 6 m/s."),
    ("E", "Uma força média de 1.000 N, durante 0,5 s, produz variação de quantidade de movimento de 2.000 kg·m/s.", "I = 500 N·s."),
], 10)

SOURCES = ["Quantidade de movimento e colisões no ensino médio.", SRC_R]
