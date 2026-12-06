# -- coding: utf-8 --
"""Química · Reações químicas e estequiometria — RESUMO (revisão)."""
from common import *
from qui_reacoes_aprof import TOPIC

MATERIAL = material(
    "qui-reacoes-01", "QUI", TOPIC, "resumo",
    "Reações químicas e estequiometria", "Química · Transformações da matéria",
    "quimica_reacoes", "Quimica_Reacoes_Estequiometria_RESUMO.pdf",
    "Química  ·  Transformações da matéria",
    ["Reações químicas e", "estequiometria"], RES_SUB,
    RES_ITEMS("tipos de reação, mol, estequiometria e termoquímica"),
    "Tópico do edital: Reações químicas e estequiometria — Química",
    "Base: química geral do ensino médio.", 20)

THEORY = [
    exam("O que a banca cobra", "**Balancear**, converter **mol ↔ massa ↔ volume** e o sinal do **ΔH**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Síntese / análise", "A + B → AB / AB → A + B"),
        ("Simples troca", "Metal mais reativo desloca o menos reativo"),
        ("Dupla troca", "Ocorre se formar precipitado, gás ou água"),
        ("Lavoisier", "Massa conservada: balancear"),
        ("Proust", "Proporções fixas"),
        ("Mol", "6,02 × 10²³; n = m/M"),
        ("Gases", "22,4 L/mol nas CNTP; PV = nRT"),
        ("Metano", "16 g CH4 → 44 g CO2 + 36 g H2O"),
        ("Limitante", "Acaba primeiro; o outro sobra"),
        ("Pureza / rendimento", "Multiplique pela porcentagem"),
        ("ΔH", "Exotérmica < 0; endotérmica > 0"),
        ("Hess / ligações", "Soma de etapas; rompidas − formadas"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Coeficientes = proporção **em mol**.",
       "CO2 = **44 g/mol**; H2O = **18 g/mol**.",
       "1 mol de gás nas CNTP: **22,4 L**.",
       "Combustão: **exotérmica**.",
       "Quebrar ligação **absorve** energia.",
       "Catalisador **não** muda ΔH."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ESTEQUIOMETRIA",
    "rootSub": "Reações e cálculos",
    "left": [
        {"label": "Tipos", "items": ["Síntese", "Decomposição", "Simples e dupla troca"]},
        {"label": "Leis", "items": ["Lavoisier", "Proust", "Balanceamento"]},
        {"label": "Mol", "items": ["6,02 × 10 a 23", "n = m/M", "22,4 L"]},
        {"label": "Cálculo", "items": ["Proporção", "Limitante", "Excesso"]},
    ],
    "right": [
        {"label": "Correções", "items": ["Pureza", "Rendimento", "Porcentagem"]},
        {"label": "Exotérmica", "items": ["Libera calor", "Delta H < 0", "Combustão"]},
        {"label": "Endotérmica", "items": ["Absorve calor", "Delta H > 0", "Fotossíntese"]},
        {"label": "Hess", "items": ["Caminho não importa", "Inverte: troca sinal", "Energia de ligação"]},
    ],
}

QUIZ = quiz([
    ("C", "Em uma reação de dupla troca, a formação de um precipitado favorece a ocorrência da reação.", "Força motriz."),
    ("E", "A massa molar do CO2 é 28 g/mol.", "44 g/mol."),
    ("C", "Nas CNTP, 0,5 mol de um gás ideal ocupa 11,2 L.", "0,5 · 22,4."),
    ("E", "Na reação CH4 + 2 O2 → CO2 + 2 H2O, a proporção em mol entre CH4 e O2 é 1 : 1.", "1 : 2."),
    ("C", "O reagente limitante é o que se esgota primeiro na reação.", "Determina o produto."),
    ("E", "Uma reação com ΔH = +50 kJ libera calor.", "Absorve (endotérmica)."),
    ("C", "A neutralização entre ácido e base é exotérmica.", "Libera calor."),
    ("E", "O catalisador diminui o ΔH da reação.", "Não altera o ΔH."),
    ("C", "36 g de água correspondem a 2 mol.", "36/18."),
    ("E", "A formação de ligações químicas absorve energia.", "Libera."),
], 10)

SOURCES = ["Feltre; Usberco e Salvador.", SRC_R]
