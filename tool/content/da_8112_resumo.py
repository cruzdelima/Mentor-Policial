# -- coding: utf-8 --
"""Direito Administrativo · Lei 8.112/1990 — RESUMO (revisão)."""
from common import *
from da_8112_aprof import TOPIC

MATERIAL = material(
    "da-8112-01", "DA", TOPIC, "resumo",
    "Lei 8.112/1990: regime jurídico dos servidores federais", "Direito Administrativo · Servidores públicos",
    "administrativo_lei_8112", "Administrativo_Lei_8112_RESUMO.pdf",
    "Direito Administrativo  ·  Lei 8.112/1990",
    ["Lei 8.112/1990:", "servidores federais"], RES_SUB,
    RES_ITEMS("provimento, prazos, licenças, penalidades e PAD"),
    "Tópico do edital: Lei 8.112/1990 — Direito Administrativo",
    "Base: Lei 8.112/1990; SV 5.", 30)

THEORY = [
    exam("O que a banca cobra", "**Formas de provimento**, **prazos**, **licenças**, **penalidades** e **PAD**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Provimento**", "Nomeação (originária); promoção; readaptação; reversão (aposentado); aproveitamento (disponível); reintegração (demissão "
         "anulada); recondução (inabilitação ou reintegração do anterior)"),
        ("**Posse e exercício**", "Posse 30 dias (sem efeito); exercício 15 dias (exoneração); estabilidade 3 anos"),
        ("**Deslocamentos**", "Remoção: servidor, mesmo quadro; redistribuição: cargo, mesmo Poder"),
        ("**Vantagens**", "Indenizações (ajuda de custo, diárias, transporte, moradia); extra 50% até 2 h; noturno 22 h às 5 h, 25%"),
        ("**Férias**", "30 dias; acumula até 2 períodos; 12 meses para o 1º; até 3 etapas"),
        ("**Licenças**", "Capacitação: 3 meses por quinquênio; interesses particulares: fora do estágio probatório, até 3 anos, sem remuneração"),
        ("**Concessões**", "Sangue 1 dia; alistamento 2 dias; casamento e luto 8 dias"),
        ("**Penalidades**", "Advertência; suspensão até 90 (multa 50%); demissão; cassação; destituição"),
        ("**Demissão**", "Abandono > 30 dias seguidos; inassiduidade 60 dias em 12 meses; crime contra a administração; improbidade; corrupção"),
        ("**Prescrição**", "5 anos (demissão); 2 anos (suspensão); 180 dias (advertência); do conhecimento do fato"),
        ("**Processo**", "Sindicância 30 + 30; PAD 60 + 60, comissão de 3 estáveis; afastamento 60 + 60; julgamento 20 dias; defesa 10, 20, 15; sumário 30 + 15"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Posse: **30 dias**.",
       "Exercício: **15 dias**.",
       "Reintegração: **demissão anulada**.",
       "Interesses particulares: **3 anos**, sem salário.",
       "Suspensão: até **90 dias**.",
       "Abandono: **> 30 dias**.",
       "PAD: **60 + 60**.",
       "SV 5: **sem advogado** vale."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 8.112/1990",
    "rootSub": "Servidores federais",
    "left": [
        {"label": "Provimento", "items": ["Nomeação", "Reversão", "Reintegração"]},
        {"label": "Prazos", "items": ["Posse: 30 dias", "Exercício: 15", "Estabilidade: 3 anos"]},
        {"label": "Deslocamentos", "items": ["Remoção", "Redistribuição", "Substituição"]},
        {"label": "Direitos", "items": ["Férias: 30 dias", "Licenças", "Concessões"]},
    ],
    "right": [
        {"label": "Penalidades", "items": ["Advertência", "Suspensão: 90", "Demissão"]},
        {"label": "Demissão", "items": ["Abandono: 30", "Inassiduidade: 60", "Improbidade"]},
        {"label": "Prescrição", "items": ["5 anos", "2 anos", "180 dias"]},
        {"label": "Processo", "items": ["Sindicância 30", "PAD 60", "Rito sumário"]},
    ],
}

QUIZ = quiz([
    ("C", "A reversão é o retorno à atividade do servidor aposentado.", "Art. 25."),
    ("E", "O aproveitamento é o retorno do servidor demitido cuja demissão foi anulada.", "Isso é reintegração."),
    ("C", "O servidor que não entrar em exercício no prazo de 15 dias será exonerado.", "Art. 15."),
    ("E", "A licença para capacitação é de até 6 meses a cada quinquênio.", "Até 3 meses."),
    ("C", "A suspensão pode ser convertida em multa de 50% por dia de vencimento.", "Art. 130, § 2º."),
    ("E", "A demissão prescreve em 180 dias.", "5 anos."),
    ("C", "A sindicância tem prazo de 30 dias, prorrogável por igual período.", "Art. 145."),
    ("E", "O afastamento preventivo do servidor durante o PAD é sem remuneração.", "Com remuneração."),
    ("C", "A revisão do processo disciplinar não pode agravar a penalidade.", "Art. 182, parágrafo único."),
    ("E", "O rito sumário aplica-se a qualquer infração punível com demissão.", "Acumulação, abandono e inassiduidade."),
], 10)

SOURCES = ["Lei 8.112/1990; SV 5.", SRC_R]
