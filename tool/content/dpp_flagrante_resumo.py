# -- coding: utf-8 --
"""Direito Processual Penal · Prisão em flagrante — RESUMO (revisão)."""
from common import *
from dpp_flagrante_aprof import TOPIC

MATERIAL = material(
    "dpp-flagrante-01", "DPP", TOPIC, "resumo",
    "Prisão em flagrante e audiência de custódia", "Direito Processual Penal · Prisões",
    "dpp_flagrante", "DPP_Prisao_Flagrante_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 301 a 310-A",
    ["Prisão em", "flagrante"], RES_SUB,
    RES_ITEMS("espécies, auto, prazos e custódia"),
    "Tópico do edital: Prisão em flagrante — Direito Processual Penal",
    "Base: CPP, arts. 301 a 310-A; Leis 15.272/2025 e 15.358/2026.", 25)

THEORY = [
    exam("O que a banca cobra", "**Espécies**, **prazos do auto**, **custódia** e **vedações**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Sujeitos**", "Qualquer do povo pode; polícia deve"),
        ("**Próprio**", "Está cometendo ou acaba de cometer"),
        ("**Impróprio**", "Perseguido logo após (perseguição ininterrupta)"),
        ("**Presumido**", "Encontrado logo depois com instrumentos ou objetos"),
        ("**Doutrina**", "Preparado: ilegal (Súm. 145); esperado: válido; forjado: crime; diferido: Orcrim comunica, Drogas autoriza"),
        ("**Auto**", "Condutor, testemunhas, interrogatório; sem testemunhas: 2 da apresentação"),
        ("**Prazos**", "Comunicação imediata (juiz, MP, família); auto ao juiz e nota de culpa em 24 h; fiança do delegado: pena máx. até 4"),
        ("**Custódia**", "24 h; videoconferência como regra (Lei 15.358/2026); relaxar, converter ou liberdade"),
        ("**Lei 15.272**", "§ 5º: reiteração, violência, outra custódia, pendência de processo, fuga, prova; art. 310-A: DNA"),
        ("**Sem flagrante**", "Menor potencial com compromisso; usuário de drogas; socorro no trânsito; Presidente"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Polícia **deve** prender.",
       "Presumido: **sem perseguição**.",
       "Preparado: **crime impossível**.",
       "Nota de culpa: **24 h**.",
       "Custódia: **24 h**, vídeo.",
       "Delegado: fiança até **4 anos**.",
       "Socorro no trânsito: **sem flagrante**.",
       "Parlamentar: só **inafiançável**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "FLAGRANTE",
    "rootSub": "CPP, arts. 301 a 310-A",
    "left": [
        {"label": "Sujeitos", "items": ["Povo: pode", "Polícia: deve", "Folga também"]},
        {"label": "Art. 302", "items": ["Próprio", "Impróprio", "Presumido"]},
        {"label": "Doutrina", "items": ["Preparado: ilegal", "Esperado: válido", "Diferido"]},
        {"label": "Auto", "items": ["Condutor", "Testemunhas", "Interrogatório"]},
    ],
    "right": [
        {"label": "Prazos", "items": ["Comunicação imediata", "Auto: 24 h", "Nota de culpa: 24 h"]},
        {"label": "Custódia", "items": ["24 h", "Videoconferência", "Relaxar ou converter"]},
        {"label": "Lei 15.272", "items": ["Reiteração", "Violência", "Coleta de DNA"]},
        {"label": "Sem flagrante", "items": ["Menor potencial", "Usuário", "Socorro"]},
    ],
}

QUIZ = quiz([
    ("C", "Considera-se em flagrante quem é encontrado, logo depois, com armas que façam presumir ser ele o autor da infração.", "Presumido."),
    ("E", "O policial de folga não está obrigado a efetuar a prisão em flagrante.", "Flagrante obrigatório para agentes."),
    ("C", "O flagrante preparado configura crime impossível.", "Súmula 145."),
    ("E", "A nota de culpa deve ser entregue ao preso em 48 horas.", "24 horas."),
    ("C", "O delegado pode arbitrar fiança em crime com pena máxima de 4 anos.", "Art. 322."),
    ("E", "O usuário de drogas flagrado com porção para consumo pessoal deve ser preso em flagrante.", "Art. 48, § 2º."),
    ("C", "A audiência de custódia deve ocorrer em até 24 horas após a prisão.", "Art. 310."),
    ("E", "A prisão ilegal deve ser convertida em preventiva.", "Deve ser relaxada."),
    ("C", "Na ação controlada da Lei de Drogas, a não atuação policial depende de autorização judicial.", "Art. 53, II."),
    ("E", "O Presidente da República pode ser preso em flagrante por crime inafiançável.", "Não sofre prisão antes da sentença (CF, art. 86, § 3º)."),
], 10)

SOURCES = ["CPP, arts. 301 a 310-A; CF; CTB; Leis 9.099/1995 e 11.343/2006.", SRC_R]
