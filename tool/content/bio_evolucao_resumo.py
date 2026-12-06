# -- coding: utf-8 --
"""Biologia · Evolução e classificação dos seres vivos — RESUMO (revisão)."""
from common import *
from bio_evolucao_aprof import TOPIC

MATERIAL = material(
    "bio-evolucao-01", "BIO", TOPIC, "resumo",
    "Evolução e classificação dos seres vivos", "Biologia · Evolução e diversidade",
    "biologia_evolucao", "Biologia_Evolucao_Classificacao_RESUMO.pdf",
    "Biologia  ·  Evolução e diversidade",
    ["Evolução e classificação", "dos seres vivos"], RES_SUB,
    RES_ITEMS("origem da vida, evidências, teorias, especiação e classificação"),
    "Tópico do edital: Evolução e classificação dos seres vivos — Biologia",
    "Base: biologia do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Lamarck × Darwin**, **homólogos × análogos** e **classificação**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Biogênese", "Vida vem de vida (Pasteur)"),
        ("Miller e Urey", "Aminoácidos a partir de gases simples"),
        ("Endossimbiose", "Mitocôndria e cloroplasto eram bactérias"),
        ("Homólogos", "Mesma origem (braço, asa de morcego)"),
        ("Análogos", "Mesma função (asa de ave e de inseto)"),
        ("Lamarck", "Uso e desuso; caracteres adquiridos"),
        ("Darwin", "Variação + seleção natural"),
        ("Teoria sintética", "Mutação, recombinação, seleção, deriva, migração"),
        ("Espécie", "Cruzam e geram descendentes férteis"),
        ("Categorias", "Reino, filo, classe, ordem, família, gênero, espécie"),
        ("Nome científico", "Gênero (maiúscula) + epíteto (minúscula), destacado"),
        ("Reinos e vírus", "Monera, Protoctista, Fungi, Plantae, Animalia; vírus acelulares"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Girafa que **estica**: Lamarck.",
       "Girafa que **sobrevive**: Darwin.",
       "Antibiótico **seleciona**; não cria resistência.",
       "Burro: **estéril**.",
       "*Aedes aegypti*: gênero + epíteto.",
       "Vírus: **sem reino**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "EVOLUÇÃO",
    "rootSub": "Diversidade da vida",
    "left": [
        {"label": "Origem", "items": ["Pasteur", "Oparin", "Miller e Urey"]},
        {"label": "Evidências", "items": ["Fósseis", "Homólogos", "DNA"]},
        {"label": "Lamarck", "items": ["Uso e desuso", "Adquiridos", "Refutado"]},
        {"label": "Darwin", "items": ["Variação", "Seleção natural", "Mais aptos"]},
    ],
    "right": [
        {"label": "Sintética", "items": ["Mutação", "Recombinação", "Deriva"]},
        {"label": "Espécie", "items": ["Prole fértil", "Isolamento", "Alopátrica"]},
        {"label": "Taxonomia", "items": ["Reino a espécie", "Lineu", "Binomial"]},
        {"label": "Reinos", "items": ["Monera a Animalia", "3 domínios", "Vírus: fora"]},
    ],
}

QUIZ = quiz([
    ("C", "Órgãos homólogos têm a mesma origem embrionária.", "Ancestral comum."),
    ("E", "Para Darwin, o uso frequente de um órgão o desenvolve e essa característica é herdada.", "Isso é Lamarck."),
    ("C", "A mutação é uma fonte de variabilidade genética.", "Teoria sintética."),
    ("E", "A seleção natural produz as mutações de que o organismo necessita.", "Seleciona variações já existentes."),
    ("C", "Indivíduos de espécies diferentes, em geral, não geram descendentes férteis.", "Isolamento reprodutivo."),
    ("E", "A família é uma categoria mais ampla que a ordem.", "A ordem é mais ampla."),
    ("C", "Em Homo sapiens, Homo é o gênero.", "Gênero com maiúscula."),
    ("E", "Os fungos são autótrofos fotossintetizantes.", "Heterótrofos."),
    ("C", "Os vírus não possuem estrutura celular.", "Acelulares."),
    ("E", "O apêndice vermiforme humano é exemplo de órgão análogo.", "É vestigial."),
], 10)

SOURCES = ["Amabis e Martho; Lopes e Rosso.", SRC_R]
