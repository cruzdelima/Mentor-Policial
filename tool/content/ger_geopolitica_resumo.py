# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Geopolítica brasileira — RESUMO (revisão)."""
from common import *
from ger_geopolitica_aprof import TOPIC

MATERIAL = material(
    "ger-geopolitica-01", "GER", TOPIC, "resumo",
    "Geopolítica brasileira", "Conhecimentos Gerais e Ética · Geopolítica",
    "geopolitica_brasileira", "Geopolitica_Brasileira_RESUMO.pdf",
    "Geopolítica  ·  Território, população, economia e ambiente",
    ["Geopolítica", "brasileira"], RES_SUB,
    RES_ITEMS("território, regiões, Censo 2022, transportes, comércio exterior e biomas"),
    "Tópico do edital: Geopolítica brasileira — Conhecimentos Gerais e Ética",
    "Base: IBGE, CF e legislação ambiental; dados conferidos em dezembro de 2026.", 30)

THEORY = [
    exam("O que a banca cobra", "**Conceitos** de território e região, **dados atuais** e a relação com **rodovias, fronteiras e ambiente**."),
    tb(["Tema", "Ponto-chave"], [0.28, 0.72], [
        ("**Território**", "Tordesilhas (1494); **Madri (1750)**, uti possidetis; Acre (1903); 10 vizinhos (não: **Chile e Equador**)"),
        ("**Fronteira e mar**", "Faixa de fronteira **150 km**; mar territorial **12 milhas**; ZEE **200 milhas**"),
        ("**Regiões**", "IBGE: 5, por **limites estaduais**; geoeconômicas: Amazônia, Nordeste, Centro-Sul (cortam estados); Amazônia Legal: **9 estados**"),
        ("**Economia**", "Indústria concentrada no Sudeste e desconcentração; agronegócio no Cerrado; **MATOPIBA**; China maior parceiro"),
        ("**Censo 2022**", "**203,1 milhões**; **87,4% urbana**; Norte e Nordeste menos urbanos; favelas: 8,1%"),
        ("**Rede urbana**", "**São Paulo**: grande metrópole nacional; **Rio** e **Brasília**: metrópoles nacionais"),
        ("**Migrações**", "Êxodo rural; nordestinos ao Sudeste; fronteira agrícola; **retorno**; pendular; venezuelanos por **Roraima**"),
        ("**Transportes**", "Cerca de **65%** rodoviário; BR **0** radial, **1** longitudinal, **2** transversal, **3** diagonal, **4** ligação"),
        ("**Blocos**", "Mercosul (1991; Bolívia plena; Venezuela suspensa); acordo com a **UE** em vigor provisório desde **maio de 2026**; BRICS com **11** membros"),
        ("**Ambiente**", "Reserva Legal **80/35/20** na Amazônia Legal; 20% fora; SNUC: proteção integral x uso sustentável"),
        ("**Biomas**", "Amazônia 49%; Cerrado 24%; Mata Atlântica 13% (**mais devastada**); Caatinga (**só no Brasil**); Pampa; Pantanal (**menor**)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Madri: **uti possidetis**.",
       "Sem fronteira: **Chile e Equador**.",
       "Faixa: **150 km**.",
       "Urbana: **87,4%**.",
       "Grande metrópole: **São Paulo**.",
       "Cargas: **65%** rodovia.",
       "BR-1xx: **norte–sul**.",
       "China: **maior parceiro**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "GEOPOLÍTICA",
    "rootSub": "Brasil",
    "left": [
        {"label": "Território", "items": ["Madri: uti possidetis", "Acre em 1903", "Faixa de 150 km"]},
        {"label": "Regiões", "items": ["IBGE: limites estaduais", "Geoeconômicas: 3", "Amazônia Legal: 9"]},
        {"label": "População", "items": ["203,1 milhões", "87,4% urbana", "Envelhecimento"]},
        {"label": "Migrações", "items": ["Êxodo rural", "Retorno ao Nordeste", "Venezuelanos: RR"]},
    ],
    "right": [
        {"label": "Cidades", "items": ["SP: grande metrópole", "Rio e Brasília", "Conurbação"]},
        {"label": "Transportes", "items": ["65% rodoviário", "BR-1: norte-sul", "Arco Norte"]},
        {"label": "Mundo", "items": ["China: 1º parceiro", "Mercosul e UE", "BRICS: 11"]},
        {"label": "Ambiente", "items": ["Reserva: 80/35/20", "Amazônia: 49%", "Caatinga: só Brasil"]},
    ],
}

QUIZ = quiz([
    ("C", "O Tratado de Petrópolis, de 1903, incorporou o Acre ao território brasileiro.", "Acordo com a Bolívia."),
    ("E", "A zona econômica exclusiva brasileira estende-se até 12 milhas náuticas da costa.", "Vai até 200 milhas; 12 é o mar territorial."),
    ("C", "As regiões geoeconômicas do Brasil não respeitam os limites estaduais.", "Seguem processos econômicos."),
    ("E", "O Centro-Oeste é a região mais populosa do país, segundo o Censo 2022.", "É o Sudeste; o Centro-Oeste é a menos populosa."),
    ("C", "A migração pendular corresponde ao deslocamento diário entre o local de moradia e o de trabalho ou estudo.", "Comum nas metrópoles."),
    ("E", "As rodovias federais com numeração iniciada por 0 são as transversais.", "São as radiais (partem de Brasília)."),
    ("C", "O Pantanal é o bioma de menor extensão no Brasil.", "Cerca de 2%."),
    ("E", "O Mercosul foi criado pelo Tratado de Montevidéu, em 2001.", "Tratado de Assunção, 1991."),
    ("C", "O Cerrado é chamado de berço das águas por abrigar nascentes de importantes bacias hidrográficas.", "Característica do bioma."),
    ("E", "A Zona Franca de Manaus foi criada para concentrar a indústria no Sudeste.", "Visava levar indústria à Amazônia."),
], 10)

SOURCES = ["IBGE; CF; Leis 8.617/1993, 9.985/2000 e 12.651/2012; PNL 2025.", SRC_R]
