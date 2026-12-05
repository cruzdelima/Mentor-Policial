# -- coding: utf-8 --
"""Legislação Penal Especial · Lei de Drogas — RESUMO (revisão)."""
from common import *
from lpe_drogas_aprof import TOPIC

MATERIAL = material(
    "lpe-drogas-01", "LPE", TOPIC, "resumo",
    "Lei de Drogas (Lei 11.343/2006)", "Legislação Penal Especial · Drogas",
    "lpe_drogas", "LPE_Lei_de_Drogas_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 11.343/2006",
    ["Lei de", "Drogas"], RES_SUB,
    RES_ITEMS("usuário, tráfico, privilégio, aumentos e procedimento"),
    "Tópico do edital: Lei de Drogas — Legislação Penal Especial",
    "Base: Lei 11.343/2006; STF.", 25)

THEORY = [
    exam("O que a banca cobra", "**Usuário x traficante**, **privilégio**, **associação** e **aumentos**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Art. 28**", "Advertência, serviços, medida educativa; sem prisão nem flagrante; prescreve em 2 anos"),
        ("**Maconha (STF)**", "Ilícito administrativo; até 40 g ou 6 plantas-fêmeas: presunção relativa de usuário; outras drogas: crime"),
        ("**Art. 33**", "5 a 15 anos; 18 verbos; crime único; agente disfarçado (§ 1º, IV)"),
        ("**§ 3º**", "Uso compartilhado: eventual, sem lucro, relacionamento, juntos: 6 meses a 1 ano"),
        ("**§ 4º**", "Redução de 1/6 a 2/3: primário, bons antecedentes, sem dedicação, sem orcrim; SV 59 (aberto) e SV 63 (não hediondo)"),
        ("**Outros**", "34 maquinário 3-10; 35 associação (2+, estável) 3-10; 36 financiar 8-20; 37 informante 2-6"),
        ("**Art. 40**", "1/6 a 2/3: transnacional, função pública, escolas e transportes, arma, interestadual (Súm. 587), criança"),
        ("**Art. 40-A**", "Lei 15.358: em dobro para facções e milícias"),
        ("**Regras**", "Inafiançável; sem graça, indulto, anistia, sursis; colaboração 1/3 a 2/3; art. 42 prepondera"),
        ("**Processo**", "IP 30 e 90 (dobráveis); laudo preliminar basta para o flagrante; defesa prévia antes do recebimento; ação controlada com "
         "autorização"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Usuário: **sem flagrante**.",
       "Maconha: **40 g ou 6 plantas**.",
       "Tráfico: **5 a 15**.",
       "Uso compartilhado: **6 m a 1 a**.",
       "Privilégio: **não hediondo**.",
       "Associação: **2 pessoas**.",
       "Interestadual: **sem cruzar divisa**.",
       "Facções: **pena em dobro**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI DE DROGAS",
    "rootSub": "Lei 11.343/2006",
    "left": [
        {"label": "Usuário", "items": ["Sem prisão", "Termo circunstanciado", "Maconha: STF"]},
        {"label": "Tráfico", "items": ["5 a 15 anos", "18 verbos", "Agente disfarçado"]},
        {"label": "Privilégio", "items": ["Primário", "Redução 1/6 a 2/3", "SV 59 e 63"]},
        {"label": "Outros crimes", "items": ["Associação: 2", "Financiar: 8 a 20", "Informante: 2 a 6"]},
    ],
    "right": [
        {"label": "Aumentos", "items": ["Transnacional", "Interestadual", "Escolas e ônibus"]},
        {"label": "Lei 15.358", "items": ["Art. 40-A", "Pena em dobro", "Facções e milícias"]},
        {"label": "Vedações", "items": ["Inafiançável", "Sem graça e indulto", "Sursis vedado"]},
        {"label": "Processo", "items": ["IP: 30 e 90", "Laudo preliminar", "Defesa prévia"]},
    ],
}

QUIZ = quiz([
    ("C", "O tráfico de drogas é punido com reclusão de 5 a 15 anos e multa.", "Art. 33."),
    ("E", "O porte de maconha para consumo pessoal continua sendo crime, segundo o STF.", "Ilícito administrativo."),
    ("C", "A associação para o tráfico pode ser formada por apenas duas pessoas.", "Art. 35."),
    ("E", "O tráfico privilegiado é crime hediondo.", "SV 63."),
    ("C", "O financiamento do tráfico é punido com reclusão de 8 a 20 anos.", "Art. 36."),
    ("E", "O tráfico interestadual exige que a droga efetivamente cruze a divisa entre Estados.", "Súmula 587."),
    ("C", "A colaboração voluntária pode reduzir a pena de 1/3 a 2/3.", "Art. 41."),
    ("E", "O informante colaborador do tráfico responde pelas penas do art. 33.", "Art. 37: 2 a 6 anos."),
    ("C", "O laudo de constatação preliminar basta para a lavratura do auto de prisão em flagrante.", "Art. 50, § 1º."),
    ("E", "O inquérito da Lei de Drogas com indiciado solto deve terminar em 30 dias.", "90 dias."),
], 10)

SOURCES = ["Lei 11.343/2006; STF; STJ.", SRC_R]
