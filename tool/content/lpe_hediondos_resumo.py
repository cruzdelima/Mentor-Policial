# -- coding: utf-8 --
"""Legislação Penal Especial · Crimes hediondos — RESUMO (revisão)."""
from common import *
from lpe_hediondos_aprof import TOPIC

MATERIAL = material(
    "lpe-hediondos-01", "LPE", TOPIC, "resumo",
    "Crimes hediondos (Lei 8.072/1990)", "Legislação Penal Especial · Hediondos",
    "lpe_hediondos", "LPE_Crimes_Hediondos_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 8.072/1990",
    ["Crimes", "hediondos"], RES_SUB,
    RES_ITEMS("rol, equiparados, vedações e progressão"),
    "Tópico do edital: Crimes hediondos — Legislação Penal Especial",
    "Base: Lei 8.072/1990; LEP, art. 112.", 20)

THEORY = [
    exam("O que a banca cobra", "**Está no rol?** e **quais as consequências**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Sistema**", "Legal, rol taxativo; consumados ou tentados; equiparados: TTT"),
        ("**Vida**", "Homicídio qualificado ou por grupo de extermínio; feminicídio; vicaricídio; lesão gravíssima ou seguida de morte contra agentes"),
        ("**Patrimônio**", "Roubo com restrição de liberdade, arma de fogo, lesão grave ou morte; extorsão qualificada; extorsão mediante sequestro; "
         "furto com explosivo"),
        ("**Sexuais e outros**", "Estupro; estupro de vulnerável; 218-B; epidemia com morte; art. 273; crimes contra crianças (Lei 14.811)"),
        ("**Parágrafo único**", "Genocídio; arma de uso proibido; comércio e tráfico de armas; orcrim para hediondo; CPM; ECA; domínio social "
         "estruturado"),
        ("**Não são**", "Tráfico privilegiado (SV 63); associação para o tráfico; roubo simples; homicídio simples comum"),
        ("**Vedações**", "Anistia, graça, indulto, fiança; liberdade provisória sem fiança cabe"),
        ("**Regime**", "Fechado obrigatório: inconstitucional (HC 111.840)"),
        ("**Temporária**", "30 + 30 dias"),
        ("**Progressão (2026)**", "70% primário; 75% com morte, comando, milícia, feminicídio; 80% reincidente; 85% reincidente com morte"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Rol **taxativo**.",
       "Tentado também é **hediondo**.",
       "Roubo com **arma de fogo**: hediondo.",
       "Furto com **explosivo**: hediondo.",
       "Associação para o tráfico: **não**.",
       "Temporária: **30 + 30**.",
       "Primário: **70%**.",
       "Regime fechado obrigatório: **inconstitucional**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "HEDIONDOS",
    "rootSub": "Lei 8.072/1990",
    "left": [
        {"label": "Sistema", "items": ["Legal", "Rol taxativo", "TTT equiparados"]},
        {"label": "Vida", "items": ["Homicídio qualificado", "Feminicídio", "Vicaricídio"]},
        {"label": "Patrimônio", "items": ["Roubo com arma", "Latrocínio", "Furto com explosivo"]},
        {"label": "Parágrafo único", "items": ["Arma proibida", "Orcrim hedionda", "Antifacção"]},
    ],
    "right": [
        {"label": "Não são", "items": ["Tráfico privilegiado", "Associação tráfico", "Roubo simples"]},
        {"label": "Vedações", "items": ["Anistia e graça", "Indulto", "Fiança"]},
        {"label": "Prisão", "items": ["Temporária 30 + 30", "Regime pelo CP", "Apelar: fundamentar"]},
        {"label": "Progressão", "items": ["70% primário", "75% com morte", "80% e 85%"]},
    ],
}

QUIZ = quiz([
    ("C", "O latrocínio tentado é crime hediondo.", "Consumado ou tentado."),
    ("E", "O roubo majorado pelo concurso de pessoas é crime hediondo.", "Não está no rol."),
    ("C", "A extorsão mediante sequestro é hedionda em sua forma simples.", "Inciso IV."),
    ("E", "O tráfico privilegiado é hediondo.", "SV 63."),
    ("C", "O comércio ilegal de arma de fogo é crime hediondo.", "Parágrafo único, III."),
    ("E", "Os crimes hediondos admitem indulto.", "Vedado."),
    ("C", "A temporária, nos crimes hediondos, é de 30 dias, prorrogáveis por igual período.", "Art. 2º, § 4º."),
    ("E", "O regime inicial fechado é obrigatório para os crimes hediondos, segundo o STF.", "Inconstitucional."),
    ("C", "O feminicídio praticado por primário exige 75% da pena para a progressão, vedado o livramento, após a Lei 15.358/2026.", "Art. 112, VI."),
    ("E", "O estupro de vulnerável não integra o rol dos crimes hediondos.", "Inciso VI."),
], 10)

SOURCES = ["Lei 8.072/1990; LEP, art. 112; STF.", SRC_R]
