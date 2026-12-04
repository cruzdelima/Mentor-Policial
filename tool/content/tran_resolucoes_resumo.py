# -- coding: utf-8 --
"""Legislação de Trânsito · Resoluções do CONTRAN (principais) — RESUMO (revisão)."""
from common import *
from tran_resolucoes_aprof import TOPIC

MATERIAL = material(
    "tran-resolucoes-01", "TRAN", TOPIC, "resumo",
    "Resoluções do CONTRAN (principais)", "Legislação de Trânsito · Resoluções do CONTRAN",
    "transito_resolucoes", "Transito_Resolucoes_CONTRAN_RESUMO.pdf",
    "Legislação de Trânsito  ·  Resoluções do CONTRAN",
    ["Resoluções", "do CONTRAN"], RES_SUB,
    RES_ITEMS("álcool, velocidade, emergência, licenciamento, vidros e capacete"),
    "Tópico do edital: Resoluções do CONTRAN (principais) — Legislação de Trânsito",
    "Base: Resoluções do CONTRAN em vigor em novembro de 2026.", 30)

THEORY = [
    exam("O que a banca cobra", "Os **números** das resoluções e quais normas estão **em vigor** (a 432/2013 foi revogada)."),
    tb(["Resolução", "Ponto-chave"], [0.26, 0.74], [
        ("**1.031/2026** (álcool)", "Pré-teste não autua; etilômetro só para álcool; **0,05 mg/L** infração, **0,34 mg/L** crime; desconto "
         "**0,032** abaixo de 0,40 (8% até 2,00; 30% acima); ao menos **dois sinais**"),
        ("**798/2020** (velocidade)", "Medidores fixo, estático, móvel e **portátil** (manual); desconto de **7 km/h** até 107 km/h e **7%** "
         "acima"),
        ("**36/1998** (emergência)", "Pisca-alerta + triângulo a **30 m** ou mais da traseira"),
        ("**110/2000** (licenciamento)", "Finais **1-2** set.; **3-5** out.; **6-8** nov.; **9-0** dez."),
        ("**960/2022** (vidros)", "Para-brisa **75%** (colorido 70%); laterais dianteiros **70%**; demais **28%**"),
        ("**940/2022** (capacete)", "**INMETRO**, retrorrefletivo, viseira ou óculos, **jugular** afivelada"),
        ("**882/2021** (dimensões)", "Largura **2,60 m**; altura **4,40 m**; simples **14 m**; acima, **AET**"),
        ("**810/2020** (danos)", "Pequena, média e **grande monta** (baixa)"),
        ("**1.020/2025** (habilitação)", "Autoescola opcional; 30 questões (20 acertos); **2 h** de aula"),
        ("**508/2014** e **525/2015**", "Passageiros em veículo de carga (sem linha regular); fiscalização do **tempo de direção**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("432 **revogada**.",
       "**0,05** e **0,34** mg/L.",
       "Desconto: **0,032**.",
       "Radar: **7 km/h** ou **7%**.",
       "Triângulo: **30 m**.",
       "9 e 0: **dezembro**.",
       "Vidros: **75/70/28**.",
       "Altura: **4,40 m**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "RESOLUÇÕES",
    "rootSub": "CONTRAN, em vigor",
    "left": [
        {"label": "Álcool 1.031", "items": ["0,05 mg/L: infração", "0,34 mg/L: crime", "Pré-teste não autua"]},
        {"label": "Desconto", "items": ["Até 0,40: 0,032", "0,40 a 2,00: 8%", "Acima: 30%"]},
        {"label": "Velocidade 798", "items": ["Fixo e estático", "Móvel e portátil", "7 km/h ou 7%"]},
        {"label": "Emergência 36", "items": ["Pisca-alerta", "Triângulo", "30 metros"]},
    ],
    "right": [
        {"label": "Licenciamento 110", "items": ["1 e 2: setembro", "3 a 8: out. e nov.", "9 e 0: dezembro"]},
        {"label": "Vidros 960", "items": ["Para-brisa 75%", "Laterais 70%", "Demais 28%"]},
        {"label": "Veículo", "items": ["Capacete INMETRO", "Altura 4,40 m", "Grande monta: baixa"]},
        {"label": "Habilitação 1.020", "items": ["Autoescola opcional", "30 questões", "2 h de aula"]},
    ],
}

QUIZ = quiz([
    ("C", "A Resolução CONTRAN 1.031/2026 revogou a Resolução 432/2013.", "Revogação expressa."),
    ("E", "O resultado do pré-teste com etilômetro passivo é suficiente para a autuação pelo art. 165.", "É apenas indicativo."),
    ("C", "Para medições do etilômetro entre 0,40 e 2,00 mg/L, o erro máximo admissível é de 8%.", "Anexo I da Res. 1.031/2026."),
    ("E", "O medidor de velocidade estático é aquele direcionado manualmente pelo agente ao veículo alvo.",
     "Esse é o portátil; o estático fica em veículo parado ou suporte."),
    ("C", "Em medição de velocidade de até 107 km/h, desconta-se 7 km/h para obter a velocidade considerada.", "Res. 798/2020."),
    ("E", "Os veículos com placa de final 1 ou 2 têm até dezembro para o licenciamento.", "Até setembro (Res. 110/2000)."),
    ("C", "A transmitância luminosa mínima do para-brisa incolor é de 75%.", "Res. 960/2022."),
    ("E", "A largura máxima dos veículos, sem autorização especial, é de 3,00 m.", "É de 2,60 m."),
    ("C", "Com o veículo imobilizado na via, o condutor deve acionar o pisca-alerta e colocar o triângulo a, no mínimo, 30 metros da traseira.",
     "Res. 36/1998."),
    ("E", "O etilômetro pode ser usado para constatar a influência de qualquer substância psicoativa.", "Só de álcool."),
], 10)

SOURCES = ["Resoluções CONTRAN 36/1998, 110/2000, 508/2014, 525/2015, 798/2020, 810/2020, 882/2021, 940/2022, 960/2022, 1.020/2025 e "
           "1.031/2026.", SRC_R]
