# -- coding: utf-8 --
"""Física · Termodinâmica — RESUMO (revisão)."""
from common import *
from fis_termodinamica_aprof import TOPIC

MATERIAL = material(
    "fis-termodinamica-01", "FIS", TOPIC, "resumo",
    "Termodinâmica", "Física · Termodinâmica",
    "fisica_termodinamica", "Fisica_Termodinamica_RESUMO.pdf",
    "Física  ·  Termodinâmica",
    ["Termodinâmica"], RES_SUB,
    RES_ITEMS("gases, transformações, 1ª e 2ª leis, Carnot e cotidiano"),
    "Tópico do edital: Termodinâmica — Física",
    "Base: física do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Transformações gasosas**, **1ª lei** e **Carnot**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Clapeyron", "PV = nRT (T em kelvin)"),
        ("Lei geral", "P1V1/T1 = P2V2/T2"),
        ("Isotérmica", "PV constante; ΔU = 0; Q = W"),
        ("Isobárica", "V/T constante; W = P·ΔV"),
        ("Isocórica", "P/T constante; W = 0; ΔU = Q"),
        ("Adiabática", "Q = 0; ΔU = −W"),
        ("1ª lei", "ΔU = Q − W"),
        ("Trabalho", "Área sob a curva P × V"),
        ("2ª lei", "Calor flui do quente para o frio; η < 100%"),
        ("Rendimento", "η = W/Q1 = 1 − Q2/Q1"),
        ("Carnot", "η = 1 − Tf/Tq; 2 isotérmicas + 2 adiabáticas"),
        ("Cotidiano", "Extintor de CO2 esfria; bomba de pneu aquece"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Kelvin **sempre**.",
       "Isotérmica: ΔU = **0**.",
       "Isocórica: W = **0**.",
       "Adiabática: Q = **0**.",
       "Carnot: 1 − Tf/Tq.",
       "Rendimento de **100%**: impossível."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TERMODINÂMICA",
    "rootSub": "Gases e máquinas",
    "left": [
        {"label": "Gases", "items": ["PV = nRT", "Kelvin", "22,4 L na CNTP"]},
        {"label": "Isotérmica", "items": ["PV constante", "Delta U = 0", "Q = W"]},
        {"label": "Isobárica", "items": ["V/T constante", "W = P·Delta V", "Expansão"]},
        {"label": "Isocórica", "items": ["P/T constante", "W = 0", "Botijão aquecido"]},
    ],
    "right": [
        {"label": "Adiabática", "items": ["Q = 0", "Comprime: aquece", "Expande: esfria"]},
        {"label": "1ª lei", "items": ["Delta U = Q - W", "Conservação", "Ciclo: Delta U = 0"]},
        {"label": "2ª lei", "items": ["Quente para frio", "Nunca 100%", "Entropia"]},
        {"label": "Carnot", "items": ["1 - Tf/Tq", "Isotérmicas", "Adiabáticas"]},
    ],
}

QUIZ = quiz([
    ("C", "Na transformação isotérmica, o produto P·V permanece constante.", "Boyle."),
    ("E", "Na transformação isobárica, o volume é inversamente proporcional à temperatura absoluta.", "É diretamente proporcional."),
    ("C", "Se um gás recebe 300 J de calor sem realizar trabalho, sua energia interna aumenta 300 J.", "ΔU = Q."),
    ("E", "Na transformação adiabática, o trabalho é sempre nulo.", "Q é nulo; W não."),
    ("C", "Uma máquina de Carnot entre 500 K e 400 K tem rendimento de 20%.", "1 − 400/500."),
    ("E", "Uma máquina real pode ter rendimento maior que o da máquina de Carnot operando entre as mesmas temperaturas.", "Carnot é o máximo."),
    ("C", "O trabalho de um gás é dado pela área sob a curva no gráfico pressão × volume.", "Propriedade gráfica."),
    ("E", "Um cilindro de gás fechado e aquecido mantém a pressão constante.", "A pressão sobe (isocórica)."),
    ("C", "A expansão rápida de um gás tende a resfriá-lo.", "Adiabática."),
    ("E", "O calor flui espontaneamente do corpo frio para o quente.", "Do quente para o frio."),
], 10)

SOURCES = ["Física do ensino médio.", SRC_R]
