# -- coding: utf-8 --
"""Química · Aspectos químicos do fogo e da combustão — RESUMO (revisão)."""
from common import *
from qui_fogo_aprof import TOPIC

MATERIAL = material(
    "qui-fogo-01", "QUI", TOPIC, "resumo",
    "Aspectos químicos do fogo e da combustão", "Química · Química do fogo",
    "quimica_fogo", "Quimica_Fogo_Combustao_RESUMO.pdf",
    "Química  ·  Química do fogo",
    ["Química do fogo", "e da combustão"], RES_SUB,
    RES_ITEMS("tetraedro, pontos de temperatura, gases tóxicos, extinção e classes"),
    "Tópico do edital: Aspectos químicos do fogo e da combustão — Química",
    "Base: química do ensino médio e manuais de combate a incêndio.", 16)

THEORY = [
    exam("O que a banca cobra", "**Tetraedro**, **fulgor x combustão x ignição**, **CO** e **classe x agente**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Combustão", "Oxirredução exotérmica; O2 oxidante; combustível redutor"),
        ("Tetraedro", "Combustível, comburente, calor, reação em cadeia"),
        ("Fulgor", "Inflama com fonte externa; chama não se mantém"),
        ("Combustão (ponto)", "Chama se mantém"),
        ("Ignição", "Inflama sem fonte externa"),
        ("Limites", "Entre LII e LSI (metano ≈ 5% a 15%)"),
        ("Incompleta", "CO e fuligem; chama amarela"),
        ("CO", "Carboxiemoglobina; afinidade > 200 × O2"),
        ("Extinção", "Resfriamento, abafamento, isolamento, química"),
        ("Classes", "A sólidos; B líquidos e gases; C elétricos; D metais; K óleos"),
        ("Agentes", "Água (A); espuma (B); CO2 e pó (B, C); pó especial (D)"),
        ("Fenômenos", "Flashover, backdraft, BLEVE, explosão de poeira"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Queimam os **vapores**.",
       "Gasolina: fulgor **abaixo de zero**.",
       "CO: **incolor e inodoro**.",
       "Pó químico **quebra** a reação em cadeia.",
       "Energizado: **sem água**.",
       "Metal e gordura: **sem água**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "QUÍMICA DO FOGO",
    "rootSub": "Combustão e extinção",
    "left": [
        {"label": "Tetraedro", "items": ["Combustível", "Comburente", "Calor e cadeia"]},
        {"label": "Pontos", "items": ["Fulgor", "Combustão", "Ignição"]},
        {"label": "Limites", "items": ["LII e LSI", "Mistura pobre", "Mistura rica"]},
        {"label": "Produtos", "items": ["CO2 e água", "CO e fuligem", "HCN e HCl"]},
    ],
    "right": [
        {"label": "Extinção", "items": ["Resfriamento", "Abafamento", "Isolamento"]},
        {"label": "Classes", "items": ["A, B, C", "D: metais", "K: gorduras"]},
        {"label": "Agentes", "items": ["Água", "Espuma e CO2", "Pós químicos"]},
        {"label": "Fenômenos", "items": ["Flashover", "Backdraft", "BLEVE"]},
    ],
}

QUIZ = quiz([
    ("C", "O comburente mais comum é o oxigênio do ar.", "≈ 21%."),
    ("E", "No ponto de fulgor, a chama se mantém após a retirada da fonte de calor.", "Isso é o ponto de combustão."),
    ("C", "A autoignição ocorre sem fonte externa de chama.", "Ponto de ignição."),
    ("E", "Acima do limite superior de inflamabilidade, a mistura queima com mais intensidade.", "Rica demais: não queima."),
    ("C", "A chama amarelada e a fumaça escura indicam combustão incompleta.", "Fuligem."),
    ("E", "O CO tem cheiro forte e característico, o que facilita sua detecção.", "Incolor e inodoro."),
    ("C", "Fechar a válvula de um botijão em chamas é exemplo de extinção por isolamento.", "Retira o combustível."),
    ("E", "Incêndios de classe K envolvem metais pirofóricos.", "Óleos e gorduras de cozinha."),
    ("C", "O pó químico à base de bicarbonato de sódio é indicado para as classes B e C.", "Pó BC."),
    ("E", "O flashover é a explosão causada pela entrada de ar em ambiente pobre em oxigênio.", "Isso é backdraft."),
], 10)

SOURCES = ["Manuais de combate a incêndio; ABNT NBR 12693.", SRC_R]
