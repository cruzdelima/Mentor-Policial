# -- coding: utf-8 --
"""Direito Penal · Concurso de pessoas — RESUMO (revisão)."""
from common import *
from dp_concurso_aprof import TOPIC

MATERIAL = material(
    "dp-concurso-01", "DP", TOPIC, "resumo",
    "Concurso de pessoas", "Direito Penal · Teoria geral do crime",
    "direito_penal_concurso_pessoas", "Direito_Penal_Concurso_Pessoas_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 29 a 31",
    ["Concurso", "de pessoas"], RES_SUB,
    RES_ITEMS("requisitos, autoria, participação e comunicabilidade"),
    "Tópico do edital: Concurso de pessoas — Direito Penal",
    "Base: CP, arts. 29 a 31.", 20)

THEORY = [
    exam("O que a banca cobra", "**Monismo**, **autoria mediata** e os **§§ do art. 29**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Requisitos", "Pluralidade, relevância causal, **liame**, identidade de crime"),
        ("Liame subjetivo", "**Sem** necessidade de acordo prévio"),
        ("Autoria colateral", "Sem liame; incerta: **tentativa** para ambos"),
        ("Teoria", "**Monista** (art. 29); exceções: aborto, corrupção, falso testemunho"),
        ("Partícipe", "Acessoriedade **limitada**: fato típico e ilícito"),
        ("Domínio do fato", "Autor: quem **controla** o fato (mandante)"),
        ("Autoria mediata", "Usa **instrumento**: inimputável, coagido, em erro"),
        ("Menor importância", "Reduz **1/6 a 1/3**; só partícipe"),
        ("Cooperação distinta", "Pena do crime **menos grave**; + **até metade** se previsível"),
        ("Art. 30", "Pessoais **não** se comunicam, salvo **elementares**"),
        ("Art. 31", "Ajuste, instigação, auxílio: impunes se **não houver tentativa**"),
        ("Mão própria", "Sem coautoria; **com** participação"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Liame: **sem** acordo prévio.",
       "Monismo, com exceções **pluralistas**.",
       "Partícipe: fato **típico e ilícito**.",
       "Mandante: **autor** (domínio do fato).",
       "Menor importância: **1/6 a 1/3**.",
       "Quis menos: responde pelo **menos grave**.",
       "Elementar pessoal: **comunica** se sabida.",
       "Sem tentativa: **sem** punição do partícipe."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONCURSO DE PESSOAS",
    "rootSub": "arts. 29 a 31",
    "left": [
        {"label": "Requisitos", "items": ["Pluralidade", "Relevância causal", "Liame subjetivo"]},
        {"label": "Teorias", "items": ["Monista: regra", "Exceção pluralista", "Acessoriedade limit."]},
        {"label": "Autoria", "items": ["Executa o verbo", "Domínio do fato", "Coautoria funcional"]},
        {"label": "Autoria mediata", "items": ["Inimputável", "Coagido", "Induzido em erro"]},
    ],
    "right": [
        {"label": "Participação", "items": ["Induzir, instigar", "Auxiliar", "Menor: 1/6 a 1/3"]},
        {"label": "Cooperação distinta", "items": ["Quis crime menor", "Pena do menor", "Previsível: + metade"]},
        {"label": "Comunicabilidade", "items": ["Objetiva: sim", "Pessoal: não", "Elementar: sim"]},
        {"label": "Art. 31", "items": ["Ajuste e auxílio", "Sem tentativa", "Não punível"]},
    ],
}

QUIZ = quiz([
    ("C", "O CP adota, em regra, a teoria monista quanto ao concurso de pessoas.", "Art. 29."),
    ("E", "O concurso de pessoas exige ajuste prévio entre os agentes.", "Basta o liame subjetivo."),
    ("C", "A participação de menor importância pode reduzir a pena de um sexto a um terço.", "Art. 29, § 1º."),
    ("E", "Na cooperação dolosamente distinta, o agente responde pelo crime mais grave praticado pelo comparsa.", "Responde pelo menos grave que quis (art. 29, § 2º)."),
    ("C", "As elementares de caráter pessoal comunicam-se ao partícipe que delas tinha conhecimento.", "Art. 30."),
    ("E", "O instigador é punido mesmo que o crime não chegue a ser tentado.", "Art. 31."),
    ("C", "Na autoria mediata, o autor se vale de outra pessoa como instrumento.", "Doutrina."),
    ("E", "Os crimes de mão própria admitem coautoria.", "Admitem apenas participação."),
    ("C", "Pela teoria da acessoriedade limitada, basta que a conduta do autor seja típica e ilícita para punir o partícipe.", "Doutrina majoritária."),
    ("E", "O motivo do crime, circunstância pessoal, comunica-se a todos os concorrentes.", "Não se comunica (art. 30)."),
], 10)

SOURCES = ["CP, arts. 29 a 31.", SRC_R]
