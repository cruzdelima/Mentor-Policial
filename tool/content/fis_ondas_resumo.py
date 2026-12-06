# -- coding: utf-8 --
"""Física · Ondas, óptica e radiação — RESUMO (revisão)."""
from common import *
from fis_ondas_aprof import TOPIC

MATERIAL = material(
    "fis-ondas-01", "FIS", TOPIC, "resumo",
    "Ondas, óptica e radiação", "Física · Ondas e óptica",
    "fisica_ondas_optica", "Fisica_Ondas_Optica_Radiacao_RESUMO.pdf",
    "Física  ·  Ondas e óptica",
    ["Ondas, óptica", "e radiação"], RES_SUB,
    RES_ITEMS("ondas, som, espelhos, refração, lentes e espectro"),
    "Tópico do edital: Ondas, óptica e radiação — Física",
    "Base: física do ensino médio.", 16)

THEORY = [
    exam("O que a banca cobra", "**v = λ·f**, **espelhos**, **lentes e visão** e o **espectro**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Mecânica x eletromagnética", "Precisa de meio x propaga no vácuo (c = 3 × 10⁸ m/s)"),
        ("Transversal x longitudinal", "Luz, corda x som no ar"),
        ("Equação", "v = λ·f; f fixa na refração"),
        ("Som", "340 m/s no ar; audível 20 Hz a 20 kHz"),
        ("Qualidades", "Altura (f), intensidade (amplitude), timbre (forma)"),
        ("Doppler", "Aproximação: mais agudo"),
        ("Espelho plano", "Virtual, direita, mesmo tamanho"),
        ("Convexo", "Virtual, direita, menor"),
        ("Gauss", "1/f = 1/p + 1/p'; f = R/2"),
        ("Refração", "n = c/v; Snell; meio mais refringente: aproxima da normal"),
        ("Visão", "Miopia: divergente; hipermetropia: convergente"),
        ("Espectro", "Rádio < micro < IV < visível < UV < X < gama"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Som no vácuo: **não**.",
       "Refração: **f não muda**.",
       "Sirene chegando: **mais aguda**.",
       "Retrovisor: **convexo**.",
       "Fibra óptica: **reflexão total**.",
       "Gama: **maior energia**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ONDAS E ÓPTICA",
    "rootSub": "Ondas, luz e radiação",
    "left": [
        {"label": "Ondas", "items": ["Mecânicas", "Eletromagnéticas", "v = lambda · f"]},
        {"label": "Som", "items": ["340 m/s no ar", "Altura e timbre", "Doppler"]},
        {"label": "Espelhos", "items": ["Plano: virtual", "Côncavo", "Convexo: menor"]},
        {"label": "Refração", "items": ["n = c/v", "Snell", "Reflexão total"]},
    ],
    "right": [
        {"label": "Lentes", "items": ["Bordas finas", "Bordas grossas", "Dioptria"]},
        {"label": "Visão", "items": ["Miopia: diverg.", "Hipermetropia", "Astigmatismo"]},
        {"label": "Espectro", "items": ["Rádio a gama", "Infravermelho", "Ultravioleta"]},
        {"label": "Ionizante", "items": ["Raios X", "Gama", "Proteção"]},
    ],
}

QUIZ = quiz([
    ("C", "Ondas eletromagnéticas propagam-se no vácuo.", "c = 3 × 10⁸ m/s."),
    ("E", "Na refração, a frequência da onda se altera.", "Permanece constante."),
    ("C", "Um som de 680 Hz no ar (340 m/s) tem comprimento de onda de 0,5 m.", "340/680."),
    ("E", "A intensidade de um som depende da sua frequência.", "Depende da amplitude."),
    ("C", "Espelhos convexos ampliam o campo visual e formam imagens menores.", "Retrovisores."),
    ("E", "No espelho plano, a imagem é real e invertida.", "Virtual e direita."),
    ("C", "A fibra óptica funciona com base na reflexão total.", "Ângulo limite."),
    ("E", "A hipermetropia é corrigida com lentes divergentes.", "Convergentes."),
    ("C", "O infravermelho é utilizado por câmeras térmicas.", "Calor radiante."),
    ("E", "As ondas de rádio têm maior frequência que os raios X.", "Menor."),
], 10)

SOURCES = ["Física do ensino médio.", SRC_R]
