# -- coding: utf-8 --
"""Legislação Penal Especial · Estatuto do Desarmamento — RESUMO (revisão)."""
from common import *
from lpe_armas_aprof import TOPIC

MATERIAL = material(
    "lpe-armas-01", "LPE", TOPIC, "resumo",
    "Estatuto do Desarmamento (Lei 10.826/2003)", "Legislação Penal Especial · Armas",
    "lpe_estatuto_desarmamento", "LPE_Estatuto_Desarmamento_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 10.826/2003",
    ["Estatuto do", "Desarmamento"], RES_SUB,
    RES_ITEMS("posse, porte, restrito, proibido e penas"),
    "Tópico do edital: Estatuto do Desarmamento — Legislação Penal Especial",
    "Base: Lei 10.826/2003; STF, ADI 3112.", 25)

THEORY = [
    exam("O que a banca cobra", "**Posse x porte**, **penas** e **jurisprudência**."),
    tb(["Crime", "Pena e pontos-chave"], [0.3, 0.7], [
        ("**12 Posse (permitido)**", "Detenção 1 a 3; casa ou trabalho; registro vencido: administrativo (STJ)"),
        ("**13 Omissão de cautela**", "Detenção 1 a 2; culposo; empresa: comunicar em 24 h"),
        ("**14 Porte (permitido)**", "Reclusão 2 a 4; inafiançabilidade inconstitucional"),
        ("**15 Disparo**", "Reclusão 2 a 4; lugar habitado ou via pública; subsidiário"),
        ("**16 Restrito**", "Reclusão 3 a 6; § 1º: numeração raspada, explosivo, venda a criança"),
        ("**16, § 2º Proibido**", "Reclusão 4 a 12; hediondo"),
        ("**17 Comércio ilegal**", "Reclusão 6 a 12; hediondo; agente disfarçado"),
        ("**18 Tráfico internacional**", "Reclusão 8 a 16; hediondo; Justiça Federal"),
        ("**Aumentos**", "19: metade (restrito ou proibido nos 17 e 18); 20: metade (agente de segurança ou reincidente específico); 21-A: 2/3 (Lei 15.358)"),
        ("**Jurisprudência**", "Desmuniciada: crime; inapta por laudo: atípica; munição pequena isolada: insignificância possível"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Casa ou trabalho: **posse**.",
       "Fora: **porte**.",
       "Posse: **detenção 1 a 3**.",
       "Porte: **reclusão 2 a 4**.",
       "Restrito: **3 a 6**.",
       "Proibido: **4 a 12**, hediondo.",
       "Comércio: **6 a 12**.",
       "Desmuniciada: **crime**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DESARMAMENTO",
    "rootSub": "Lei 10.826/2003",
    "left": [
        {"label": "Registro", "items": ["Posse em casa", "Sinarm", "25 anos"]},
        {"label": "Porte", "items": ["Regra: proibido", "PRF: art. 6º", "Autorização PF"]},
        {"label": "Permitido", "items": ["Posse: 1 a 3", "Porte: 2 a 4", "Disparo: 2 a 4"]},
        {"label": "Restrito", "items": ["3 a 6 anos", "Numeração raspada", "Explosivo"]},
    ],
    "right": [
        {"label": "Hediondos", "items": ["Proibido: 4 a 12", "Comércio: 6 a 12", "Tráfico: 8 a 16"]},
        {"label": "Aumentos", "items": ["Art. 19: metade", "Art. 20: metade", "Art. 21-A: 2/3"]},
        {"label": "STF", "items": ["ADI 3112", "Fiança cabe", "Liberdade provisória"]},
        {"label": "STJ", "items": ["Desmuniciada: crime", "Inapta: atípica", "Registro vencido"]},
    ],
}

QUIZ = quiz([
    ("C", "A posse irregular de arma de uso permitido é punida com detenção de 1 a 3 anos.", "Art. 12."),
    ("E", "Portar arma de uso permitido em via pública configura posse irregular.", "É porte (art. 14)."),
    ("C", "A omissão de cautela é crime culposo.", "Art. 13."),
    ("E", "O porte de arma desmuniciada é atípico.", "Perigo abstrato."),
    ("C", "O comércio ilegal de arma de fogo é crime hediondo.", "Lei 8.072/1990."),
    ("E", "O STF manteve a inafiançabilidade do porte ilegal de arma de uso permitido.", "ADI 3112."),
    ("C", "A pena do uso proibido é de reclusão de 4 a 12 anos.", "Art. 16, § 2º."),
    ("E", "O tráfico internacional de armas é julgado pela Justiça Estadual.", "Federal."),
    ("C", "A venda de arma a adolescente sujeita o agente às penas do art. 16.", "§ 1º, V."),
    ("E", "O disparo de arma de fogo absorve o homicídio tentado praticado com o mesmo disparo.", "O disparo é subsidiário: responde pela tentativa."),
], 10)

SOURCES = ["Lei 10.826/2003; STF; STJ.", SRC_R]
