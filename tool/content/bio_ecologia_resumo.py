# -- coding: utf-8 --
"""Biologia · Ecologia e ciências ambientais — RESUMO (revisão)."""
from common import *
from bio_ecologia_aprof import TOPIC

MATERIAL = material(
    "bio-ecologia-01", "BIO", TOPIC, "resumo",
    "Ecologia e ciências ambientais", "Biologia · Ecologia",
    "biologia_ecologia", "Biologia_Ecologia_Ciencias_Ambientais_RESUMO.pdf",
    "Biologia  ·  Ecologia",
    ["Ecologia e ciências", "ambientais"], RES_SUB,
    RES_ITEMS("conceitos, energia, ciclos, relações, biomas, problemas e leis"),
    "Tópico do edital: Ecologia e ciências ambientais — Biologia",
    "Base: biologia do ensino médio; legislação ambiental.", 20)

THEORY = [
    exam("O que a banca cobra", "**Conceitos**, **fluxo de energia**, **relações**, **biomas** e **problemas ambientais**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Níveis", "População, comunidade, ecossistema, biosfera"),
        ("Habitat x nicho", "Endereço x profissão"),
        ("Energia", "Unidirecional; ~10% por nível; pirâmide nunca invertida"),
        ("Bioacumulação", "Maior no topo (mercúrio, DDT)"),
        ("Ciclo do N", "Fixação por bactérias; nitrificação; desnitrificação"),
        ("Harmônicas", "Mutualismo, protocooperação, comensalismo, inquilinismo"),
        ("Desarmônicas", "Predação, parasitismo, competição, amensalismo"),
        ("Sucessão", "Primária (rocha nua) x secundária (após distúrbio)"),
        ("Biomas", "Caatinga só no Brasil; Mata Atlântica mais devastada"),
        ("Clima", "Efeito estufa (CO2, CH4) ≠ camada de ozônio (CFC)"),
        ("Saneamento", "Água, esgoto, resíduos, drenagem; meta 2033"),
        ("Leis", "9.605 crimes; 9.985 SNUC; 12.305 resíduos; 12.651 Código Florestal"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Energia **flui**; matéria **circula**.",
       "Leguminosa + bactéria: **mutualismo**.",
       "Liquens: **pioneiros**.",
       "Pernambuco: **Mata Atlântica** e **Caatinga**.",
       "Microplástico: **< 5 mm**.",
       "Mata ciliar: **APP**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ECOLOGIA",
    "rootSub": "Ambiente e vida",
    "left": [
        {"label": "Conceitos", "items": ["Ecossistema", "Habitat", "Nicho"]},
        {"label": "Energia", "items": ["Produtores", "10% por nível", "Decompositores"]},
        {"label": "Ciclos", "items": ["Carbono", "Nitrogênio", "Água"]},
        {"label": "Relações", "items": ["Mutualismo", "Parasitismo", "Competição"]},
    ],
    "right": [
        {"label": "Biomas", "items": ["Amazônia, Cerrado", "Caatinga", "Mata Atlântica"]},
        {"label": "Problemas", "items": ["Efeito estufa", "Desmatamento", "Microplásticos"]},
        {"label": "Saneamento", "items": ["Água e esgoto", "Resíduos", "Meta 2033"]},
        {"label": "Leis", "items": ["Art. 225 CF", "SNUC", "Código Florestal"]},
    ],
}

QUIZ = quiz([
    ("C", "População é o conjunto de indivíduos da mesma espécie que vivem em uma área.", "Definição."),
    ("E", "A matéria flui em sentido único nos ecossistemas, sem reciclagem.", "A matéria circula; a energia flui."),
    ("C", "Os liquens são organismos pioneiros na sucessão primária.", "Rocha nua."),
    ("E", "A relação entre onça e capivara é de mutualismo.", "Predação."),
    ("C", "O metano emitido pela pecuária contribui para o efeito estufa.", "Gás de efeito estufa."),
    ("E", "A Mata Atlântica é exclusiva do Brasil, assim como a Caatinga.", "Só a Caatinga é exclusiva."),
    ("C", "A eutrofização reduz o oxigênio disponível na água.", "Decomposição das algas."),
    ("E", "A Lei 9.605/1998 instituiu o Código Florestal.", "Trata dos crimes ambientais; o Código é a Lei 12.651/2012."),
    ("C", "Microplásticos são fragmentos de plástico com menos de 5 mm.", "Poluição."),
    ("E", "Os parques nacionais são unidades de conservação de uso sustentável.", "Proteção integral."),
], 10)

SOURCES = ["Legislação ambiental; IBGE; Amabis e Martho.", SRC_R]
