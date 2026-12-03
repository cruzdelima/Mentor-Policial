# -- coding: utf-8 --
"""Legislação Institucional · Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023) — RESUMO (revisão)."""
from common import *
from inst_lei_organica_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "inst-lei-organica-01", "INST", TOPIC, "resumo",
    "Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023)", "Legislação Institucional · Polícias e Bombeiros Militares",
    "institucional_lei_organica", "Institucional_Lei_Organica_PM_BM_RESUMO.pdf",
    "Legislação Institucional  ·  Lei 14.751/2023",
    ["Lei Orgânica Nacional", "das PMs e dos CBMs"], RES_SUB,
    RES_ITEMS("princípios, competências, ingresso, quadros e garantias"),
    "Tópico do edital: Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023) — CFO CBMPE e CFO PMPE",
    "Base: Lei 14.751/2023, com as partes vetadas promulgadas em 2024.", 25)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra", "Natureza, **princípios**, **competências**, **ingresso**, **quadros**, **Comandante-Geral** e **garantias**."),
    h2("1. Natureza, princípios e competências"),
    bl("Instituições **militares, permanentes, exclusivas e típicas de Estado**; forças auxiliares e reserva do Exército; **subordinadas aos "
       "Governadores**.",
       "Doze princípios: hierarquia, disciplina, **direitos humanos**, legalidade, impessoalidade, publicidade, moralidade, eficiência, "
       "efetividade, razoabilidade e proporcionalidade, universalidade e participação comunitária.",
       "PM: ordem pública, **polícia ostensiva**, polícia judiciária militar, trânsito e ambiental.",
       "CBM: incêndio, **perícia administrativa** (depois da perícia criminal), busca e salvamento, defesa civil, segurança contra incêndio."),
    h2("2. Comando, ingresso e quadros"),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("Comandante-Geral", "Ativa, último posto, **QOEM**, com **CCEM**; ato do **Governador**; plano de comando em **60 dias**"),
        ("Estrutura", "Direção, assessoramento, apoio, execução e **correição** (corregedoria)"),
        ("Praças especiais", "Aspirante, **cadete** e aluno-oficial"),
        ("Ingresso", "Brasileiro, concurso, **nível superior** (implantação em até 6 anos), **toxicológico**, sem tatuagem ofensiva visível"),
        ("QOEM", "Bacharel em **Direito** nas PMs; sem limite de idade no concurso"),
        ("QOE / QP", "QOE até **tenente-coronel**; QP até **subtenente**"),
        ("Promoção", "Antiguidade e merecimento; bravura, post mortem, inatividade, preterição"),
    ]),
    h2("3. Garantias e vedações"),
    bl("Livre **porte de arma** com a identidade militar; prisão em unidade **militar ou especial**; **assistência jurídica**.",
       "Preso só por **ordem judicial escrita** ou em **flagrante**; estabilidade após **3 anos**; permanência mínima de **1 ano** na unidade.",
       "Vedado **gerenciar** empresa (pode ser cotista ou acionista) e divulgar imagem de **custodiado** sem ordem judicial.",
       "Candidato: menos de **10 anos**, afastado; mais de 10, **agregado** e, se eleito, reserva na diplomação.",
       "Datas: **21 de abril** (PMs) e **2 de julho** (CBMs). Revogou a maior parte do **DL 667/1969**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Subordinação: **Governador**.",
       "Doze princípios, com **direitos humanos**.",
       "Ingresso: **nível superior**.",
       "QOEM: bacharel em **Direito**.",
       "Comandante: QOEM, com **CCEM**.",
       "Estabilidade: **3 anos**.",
       "Prisão: ordem judicial ou flagrante.",
       "21/4 (PM) e 2/7 (BM)."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 14.751/2023",
    "rootSub": "Lei Orgânica Nacional das PMs e CBMs",
    "left": [
        {"label": "Natureza", "items": ["Militares e permanentes", "Típicas de Estado", "Subordinadas ao Governador"]},
        {"label": "Princípios", "items": ["Hierarquia e disciplina", "Direitos humanos", "Participação comunitária"]},
        {"label": "Competências", "items": ["PM: polícia ostensiva", "CBM: incêndio e resgate", "Polícia judiciária militar"]},
        {"label": "Comando", "items": ["Oficial do QOEM", "Curso de Estado-Maior", "Plano em 60 dias"]},
    ],
    "right": [
        {"label": "Ingresso", "items": ["Concurso público", "Nível superior", "Exame toxicológico"]},
        {"label": "Quadros", "items": ["QOEM: Direito", "QOE até tenente-coronel", "QP até subtenente"]},
        {"label": "Garantias", "items": ["Porte de arma", "Estabilidade: 3 anos", "Prisão só judicial"]},
        {"label": "Outras regras", "items": ["Candidato: 10 anos", "Vedada a gerência", "Datas: 21/4 e 2/7"]},
    ],
}

QUIZ = quiz([
    ("C", "As polícias militares e os corpos de bombeiros militares subordinam-se aos Governadores dos Estados, do DF e dos Territórios.", "Art. 7º."),
    ("E", "A Lei 14.751/2023 não prevê a participação e a interação comunitária entre os princípios das corporações.", "É o princípio do art. 3º, XII."),
    ("C", "Aos corpos de bombeiros militares compete a perícia administrativa de incêndio e explosão.", "Arts. 2º, § 2º, e 6º."),
    ("E", "O Comandante-Geral pode ser oficial de qualquer quadro, desde que do último posto.", "Deve ser do QOEM, com o Curso de Comando e Estado-Maior."),
    ("C", "A escolaridade de nível superior é requisito de ingresso nas corporações.", "Art. 13, IX, com implantação em até seis anos (art. 39)."),
    ("E", "O Quadro de Praças permite progressão até o posto de segundo-tenente.", "O QP permite progressão até subtenente (art. 15, V)."),
    ("C", "É garantia do militar estadual a identidade militar com livre porte de arma, com fé pública em todo o território nacional.", "Art. 18, IV."),
    ("E", "O militar estadual pode ser preso por ordem escrita de seu comandante, independentemente de flagrante.", "Só por ordem judicial escrita ou em flagrante (art. 18, parágrafo único)."),
    ("C", "O militar candidato com menos de dez anos de serviço deve afastar-se da atividade.", "Art. 22, I."),
    ("E", "A data nacional das polícias militares é 2 de julho.", "É 21 de abril; 2 de julho é a dos CBMs (art. 35)."),
], 10)

SOURCES = ["Lei 14.751/2023 e promulgação das partes vetadas (2024).", SRC_R]
