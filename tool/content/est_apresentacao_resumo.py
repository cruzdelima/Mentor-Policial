# -- coding: utf-8 --
"""Estatística · Apresentação de dados: tabelas e gráficos — RESUMO (revisão)."""
from common import *
from est_apresentacao_aprof import TOPIC

MATERIAL = material(
    "est-apresentacao-01", "EST", TOPIC, "resumo",
    "Apresentação de dados: tabelas e gráficos", "Estatística · Estatística descritiva",
    "estatistica_apresentacao", "Estatistica_Apresentacao_Dados_RESUMO.pdf",
    "Estatística  ·  Estatística descritiva",
    ["Apresentação de dados:", "tabelas e gráficos"], RES_SUB,
    RES_ITEMS("frequências, classes, histograma, ogiva e boxplot"),
    "Tópico do edital: Apresentação de dados: tabelas e gráficos — Estatística",
    "Base: bibliografia clássica de estatística básica.", 15)

THEORY = [
    exam("O que a banca cobra", "Ler **tabelas de frequências** e escolher o **gráfico** certo."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("fi", "Frequência absoluta; soma = **n**"),
        ("fr = fi/n", "Frequência relativa; soma = **100%**"),
        ("Fi / Fr", "Acumuladas; a última = **n** / **100%**"),
        ("Amplitude da classe", "Limite superior − limite inferior"),
        ("Ponto médio", "Média dos limites"),
        ("Sturges", "k ≈ 1 + 3,3 · log n"),
        ("Séries", "Temporal (tempo), geográfica (local), específica (fato)"),
        ("Setores / barras", "Variáveis **qualitativas**"),
        ("Histograma", "Contínua em classes; barras **juntas**; área ∝ frequência"),
        ("Ogiva", "Frequências **acumuladas**"),
        ("Boxplot", "Mín., Q1, mediana, Q3, máx.; outlier além de **1,5·AIQ**"),
        ("Ramo-e-folhas", "Preserva os **dados originais**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("fr soma **100%**.",
       "Última Fi = **n**.",
       "Ponto médio: **(Li + Ls)/2**.",
       "Histograma: sem espaço entre barras.",
       "Ogiva: **acumulada**.",
       "Boxplot: caixa **Q1 a Q3**; linha = **mediana**.",
       "Linhas: evolução no **tempo**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TABELAS E GRÁFICOS",
    "rootSub": "Estatística descritiva",
    "left": [
        {"label": "Frequências", "items": ["Absoluta: fi", "Relativa: fi/n", "Acumulada: Fi"]},
        {"label": "Classes", "items": ["Amplitude", "Ponto médio", "Regra de Sturges"]},
        {"label": "Séries", "items": ["Temporal", "Geográfica", "Específica"]},
        {"label": "Qualitativas", "items": ["Setores", "Barras", "Colunas"]},
    ],
    "right": [
        {"label": "Contínuas", "items": ["Histograma", "Polígono", "Ogiva"]},
        {"label": "Boxplot", "items": ["Caixa: Q1 a Q3", "Linha: mediana", "Outliers"]},
        {"label": "Outros", "items": ["Ramo-e-folhas", "Dispersão", "Linhas no tempo"]},
        {"label": "Tabela", "items": ["Título", "Corpo", "Fonte"]},
    ],
}

QUIZ = quiz([
    ("C", "A frequência relativa de uma classe é a razão entre sua frequência absoluta e o total de observações.", "fr = fi/n."),
    ("E", "A soma das frequências absolutas é sempre igual a 100.", "É igual a n."),
    ("C", "O ponto médio da classe 10 |– 20 é 15.", "(10 + 20)/2."),
    ("E", "Na série geográfica, varia o tempo.", "Varia o local."),
    ("C", "O histograma é indicado para variáveis quantitativas contínuas agrupadas em classes.", "Barras justapostas."),
    ("E", "A ogiva representa as frequências simples, sem acumulação.", "Representa as acumuladas."),
    ("C", "No boxplot, a linha no interior da caixa indica a mediana.", "Q2."),
    ("E", "O gráfico de setores é o mais indicado para mostrar a evolução mensal das ocorrências ao longo de um ano.", "Para evolução no tempo, gráfico de linhas."),
    ("C", "A caixa do boxplot contém aproximadamente 50% das observações centrais.", "De Q1 a Q3."),
    ("E", "O diagrama de ramo-e-folhas não permite recuperar os dados originais.", "Permite."),
], 10)

SOURCES = ["BUSSAB e MORETTIN, Estatística Básica; TRIOLA, Introdução à Estatística.", SRC_R]
