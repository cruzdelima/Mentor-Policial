# -- coding: utf-8 --
"""Direito Penal · Crimes contra a Administração Pública — RESUMO (revisão)."""
from common import *
from dp_adm_publica_aprof import TOPIC

MATERIAL = material(
    "dp-adm-publica-01", "DP", TOPIC, "resumo",
    "Crimes contra a Administração Pública", "Direito Penal · Parte Especial",
    "direito_penal_adm_publica", "Direito_Penal_Crimes_Contra_Administracao_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 312 a 359",
    ["Crimes contra a", "Administração Pública"], RES_SUB,
    RES_ITEMS("funcionário público, crimes funcionais, de particular e contra a justiça"),
    "Tópico do edital: Crimes contra a Administração Pública — Direito Penal",
    "Base: CP, arts. 312 a 359.", 25)

THEORY = [
    exam("O que a banca cobra", "Os **verbos** que separam os crimes e o **peculato culposo**."),
    tb(["Crime", "Ponto-chave"], [0.32, 0.68], [
        ("Funcionário (327)", "Transitório ou **sem remuneração**; equiparado; comissão: **+1/3**"),
        ("Peculato", "**Apropriar/desviar** (posse) ou **subtrair** (facilidade): **2 a 12**"),
        ("Peculato culposo", "Reparação **antes** da sentença irrecorrível: **extingue**; depois: **reduz metade**"),
        ("Concussão", "**Exigir**: **2 a 12**; formal"),
        ("Corrupção passiva", "**Solicitar, receber, aceitar**: **2 a 12**"),
        ("Privilegiada", "Cede a **pedido**: detenção **3 meses a 1 ano**"),
        ("Prevaricação", "**Sentimento pessoal**: detenção **3 meses a 1 ano**"),
        ("Resistência", "Violência ou ameaça contra ato **legal**; não executado: **1 a 3**"),
        ("Desobediência / desacato", "Ordem legal sem violência / **ofensa** ao funcionário"),
        ("Corrupção ativa", "**Oferecer ou prometer**: **2 a 12**"),
        ("Descaminho / contrabando", "Imposto de mercadoria **permitida** / mercadoria **proibida**"),
        ("Medida protetiva (338-A)", "Descumprir: reclusão **2 a 5**"),
        ("Falso testemunho", "**2 a 4**; retratação antes da sentença: **impune**"),
        ("Súm. 599 STJ", "**Sem** insignificância (salvo descaminho)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**Exigir**: concussão.",
       "**Solicitar**: corrupção passiva.",
       "**Oferecer**: corrupção ativa.",
       "Sentimento pessoal: **prevaricação**.",
       "Peculato culposo: reparar **antes** extingue.",
       "Resistência: ato **legal**.",
       "Desacato: **continua** crime.",
       "Sem bagatela: **Súm. 599**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ADMINISTRAÇÃO PÚBLICA",
    "rootSub": "arts. 312 a 359",
    "left": [
        {"label": "Funcionário", "items": ["Sem remuneração", "Equiparado", "Comissão: + 1/3"]},
        {"label": "Peculato", "items": ["Apropriar, desviar", "Subtrair: furto", "Culposo: reparar"]},
        {"label": "Concussão", "items": ["Exigir", "Formal", "2 a 12 anos"]},
        {"label": "Corrupção passiva", "items": ["Solicitar, receber", "Aceitar promessa", "Pedido: privilegiada"]},
    ],
    "right": [
        {"label": "Prevaricação", "items": ["Sentimento pessoal", "Ato de ofício", "319-A: celular"]},
        {"label": "Particular", "items": ["Resistência", "Desobediência", "Desacato"]},
        {"label": "Ativa e aduana", "items": ["Oferecer ou prometer", "Descaminho: imposto", "Contrabando: proibida"]},
        {"label": "Justiça", "items": ["Medida protetiva", "Falso testemunho", "Favorecimento"]},
    ],
}

QUIZ = quiz([
    ("C", "Exigir vantagem indevida em razão da função configura concussão.", "Art. 316."),
    ("E", "Aceitar promessa de vantagem indevida em razão da função configura concussão.", "Configura corrupção passiva (art. 317)."),
    ("C", "No peculato culposo, a reparação do dano antes da sentença irrecorrível extingue a punibilidade.", "Art. 312, § 3º."),
    ("E", "O estagiário de órgão público não é considerado funcionário público para fins penais.", "É, pois exerce função pública, ainda que transitória (art. 327)."),
    ("C", "Na prevaricação, o agente atua para satisfazer interesse ou sentimento pessoal.", "Art. 319."),
    ("E", "A resistência dispensa violência ou ameaça.", "Exige violência ou ameaça; sem elas, pode haver desobediência."),
    ("C", "O descaminho consiste em iludir o pagamento de imposto devido pela entrada ou saída de mercadoria permitida.", "Art. 334."),
    ("E", "Admite-se o princípio da insignificância no peculato de pequeno valor.", "Súmula 599 do STJ."),
    ("C", "O desacato continua sendo crime no ordenamento brasileiro.", "STF, ADPF 496."),
    ("E", "O falso testemunho não admite retratação.", "A retratação antes da sentença afasta a punibilidade (art. 342, § 2º)."),
], 10)

SOURCES = ["CP, arts. 312 a 359; Súmula 599 do STJ.", SRC_R]
