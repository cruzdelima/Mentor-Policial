# -- coding: utf-8 --
"""Direito Administrativo · Serviços públicos — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-servicos-01", "DA", "DA-08", "resumo",
    "Serviços públicos: conceito, princípios e delegação", "Direito Administrativo · Serviços públicos",
    "administrativo_servicos", "Administrativo_Servicos_Publicos_RESUMO.pdf",
    "Direito Administrativo  ·  Serviços públicos",
    ["Serviços", "públicos"], RES_SUB,
    RES_ITEMS("serviço adequado, concessão, permissão e extinção"),
    "Tópico do edital: Serviços públicos — Direito Administrativo",
    "Base: Constituição Federal (art. 175) e Lei 8.987/1995.", 30)

THEORY = [
    exam("O que a banca cobra", "**Serviço adequado**, **interrupção**, **concessão × permissão** e **encampação × caducidade**."),
    h2("1. Base"),
    bl("Art. 175: diretamente ou por **concessão/permissão**, **sempre por licitação**. Delega-se a **execução**, não a titularidade.",
       "**Uti universi** (gerais, impostos) × **uti singuli** (individuais, taxa/tarifa).",
       "Serviço adequado (art. 6º): **regularidade, continuidade, eficiência, segurança, atualidade, generalidade, cortesia e modicidade**.",
       "Não é descontinuidade: interrupção em **emergência** ou **com aviso**, por razão **técnica/segurança** ou **inadimplemento**; nunca a partir de "
       "**sexta, fim de semana, feriado ou véspera**."),
    h2("2. Delegação"),
    tb(["", "Concessão", "Permissão"], [0.2, 0.4, 0.4], [
        ("Forma", "Contrato", "Contrato de **adesão**, precário"),
        ("Quem", "**PJ ou consórcio**", "**PF ou PJ**"),
        ("Licitação", "**Concorrência** ou diálogo competitivo", "Sim"),
        ("Prazo", "Determinado", "Revogável"),
    ]),
    bl("Concessionária responde **objetivamente** a usuários e **não usuários**; poder concedente, **subsidiariamente**.",
       "PPP (Lei 11.079): patrocinada ou administrativa; **5 a 35 anos**; mínimo **R$ 10 milhões**."),
    h2("3. Extinção"),
    tb(["Forma", "Resumo"], [0.24, 0.76], [
        ("Encampação", "**Interesse público**; **lei** específica; **indenização prévia**"),
        ("Caducidade", "**Inexecução** do concessionário; **decreto** após processo"),
        ("Rescisão", "Pelo concessionário, por **ação judicial**"),
        ("Advento do termo", "Fim do prazo; **reversão** dos bens"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Sempre **licitação** (art. 175).",
       "Delega a **execução**, não a titularidade.",
       "Corte por inadimplemento com **aviso**: válido.",
       "Concessão: **PJ/consórcio**; permissão: **PF/PJ**, adesão.",
       "Encampação = **interesse público + lei + indenização prévia**.",
       "Caducidade = **culpa do concessionário**, por **decreto**.",
       "Rescisão pelo concessionário: **judicial**.",
       "Responsabilidade objetiva também perante **não usuário**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SERVIÇOS PÚBLICOS",
    "rootSub": "art. 175 · Lei 8.987/1995",
    "left": [
        {"label": "Conceito", "items": ["Titularidade do Estado", "Execução delegável", "Sempre com licitação"]},
        {"label": "Classificação", "items": ["Gerais: impostos", "Individuais: taxa ou tarifa", "Próprios e impróprios"]},
        {"label": "Serviço adequado", "items": ["Regularidade e continuidade", "Atualidade e generalidade", "Modicidade das tarifas"]},
        {"label": "Interrupção", "items": ["Emergência ou aviso prévio", "Técnica ou inadimplemento", "Nunca sexta ou véspera"]},
    ],
    "right": [
        {"label": "Concessão", "items": ["Pessoa jurídica ou consórcio", "Concorrência ou diálogo", "Prazo determinado"]},
        {"label": "Permissão", "items": ["Pessoa física ou jurídica", "Contrato de adesão", "Precária"]},
        {"label": "Extinção", "items": ["Encampação: interesse público", "Caducidade: inexecução", "Rescisão: judicial"]},
        {"label": "Responsabilidade", "items": ["Objetiva", "Usuário e não usuário", "Estado: subsidiária"]},
    ],
}

QUIZ = quiz([
    ("C", "A prestação de serviços públicos por concessão ou permissão será sempre precedida de licitação.", "Art. 175."),
    ("E", "A concessão de serviço público pode ser outorgada a pessoa física.", "Só a pessoa jurídica ou consórcio de empresas."),
    ("C", "A permissão de serviço público pode ser feita a pessoa física ou jurídica.", "Lei 8.987/1995, art. 2º, IV."),
    ("E", "A interrupção do serviço por inadimplemento, após prévio aviso, caracteriza descontinuidade vedada pela lei.", "Não caracteriza (art. 6º, § 3º)."),
    ("C", "A caducidade decorre da inexecução total ou parcial do contrato pelo concessionário.", "Art. 38."),
    ("E", "A encampação dispensa lei autorizativa e indenização.", "Exige lei específica e indenização prévia."),
    ("C", "A segurança pública é serviço uti universi, custeado por impostos.", "Serviço geral e indivisível."),
    ("E", "A rescisão da concessão por iniciativa do concessionário é feita por ato unilateral dele.", "Depende de ação judicial."),
    ("C", "A responsabilidade objetiva da concessionária alcança terceiros não usuários do serviço.", "STF, RE 591.874."),
    ("E", "A modicidade das tarifas não integra o conceito legal de serviço adequado.", "Integra (art. 6º, § 1º)."),
], 10)

SOURCES = ["Constituição Federal, art. 175; Lei 8.987/1995; Lei 11.079/2004; STF, RE 591.874.", SRC_R]
