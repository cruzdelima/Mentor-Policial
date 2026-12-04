# -- coding: utf-8 --
"""Legislação de Trânsito · Infrações de trânsito — RESUMO (revisão)."""
from common import *
from tran_infracoes_aprof import TOPIC

MATERIAL = material(
    "tran-infracoes-01", "TRAN", TOPIC, "resumo",
    "Infrações de trânsito", "Legislação de Trânsito · CTB",
    "transito_infracoes", "Transito_Infracoes_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 161 a 255",
    ["Infrações", "de trânsito"], RES_SUB,
    RES_ITEMS("natureza, valores, pontos e as infrações mais cobradas"),
    "Tópico do edital: Infrações de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 161 a 259; Res. CONTRAN 1.031/2026.", 35)

THEORY = [
    exam("O que a banca cobra", "**Natureza**, **multiplicador**, **suspensão** e **medida administrativa** de cada infração."),
    tb(["Natureza", "Multa / pontos"], [0.4, 0.6], [
        ("**Gravíssima**", "R$ 293,47 / **7**"),
        ("**Grave**", "R$ 195,23 / **5**"),
        ("**Média**", "R$ 130,16 / **4**"),
        ("**Leve**", "R$ 88,38 / **3**"),
    ]),
    tb(["Multiplicador", "Infrações"], [0.2, 0.8], [
        ("**60x**", "Organizador de bloqueio deliberado da via (253-A)"),
        ("**20x**", "Bloqueio deliberado da via (253-A) + suspensão de 12 meses"),
        ("**10x**", "**Álcool** e **recusa** (165, 165-A); **racha** (173); exibição (174); manobra perigosa (175); **forçar passagem** (191); "
         "todos com suspensão"),
        ("**5x**", "Sinistro com vítima sem socorro (176, + suspensão); ultrapassar pelo **acostamento** ou em interseção (202); ultrapassagem "
         "proibida pela **contramão** (203); toxicológico (165-B, C, D)"),
        ("**3x**", "Velocidade **acima de 50%** (218, + suspensão); transitar em **calçada ou acostamento** (193); dirigir **sem CNH** ou "
         "**suspenso** (162, I e II)"),
        ("**2x**", "Categoria diferente (162, III)"),
    ]),
    bl("Velocidade: até 20% **média**; até 50% **grave**; acima, **gravíssima**.",
       "Celular na mão: **gravíssima**; fone ou uma só mão: **média**. Sem cinto: **grave**. Criança sem dispositivo: **gravíssima**.",
       "Etilômetro: infração a partir de **0,05 mg/L** (descontado o erro); crime a partir de **0,34 mg/L**. Pré-teste não autua.",
       "Estacionar **na pista** da rodovia: gravíssima; **no acostamento**: leve. **Parar** na pista: grave.",
       "**Não geram pontos** (art. 259, § 4º): infrações com **suspensão específica**, as documentais do proprietário e as de passageiros de "
       "ônibus de longa distância."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("7, 5, 4 e **3 pontos**.",
       "Álcool e recusa: **10x**.",
       "Racha: **10x**.",
       "Acostamento: **5x**.",
       "Linha amarela: **5x**.",
       "Velocidade +50%: **3x**.",
       "Celular na mão: **gravíssima**.",
       "Bloqueio: **20x e 60x**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INFRAÇÕES",
    "rootSub": "CTB, arts. 161 a 255",
    "left": [
        {"label": "Valores", "items": ["Gravíssima: 7 pontos", "Grave: 5 pontos", "Média 4, leve 3"]},
        {"label": "Álcool", "items": ["10x + 12 meses", "Recusa: igual", "0,05 mg/L"]},
        {"label": "Perigo", "items": ["Racha: 10x", "Forçar passagem: 10x", "Sem socorro: 5x"]},
        {"label": "Bloqueio", "items": ["20x + 12 meses", "Organizador: 60x", "Remoção"]},
    ],
    "right": [
        {"label": "Ultrapassagem", "items": ["Acostamento: 5x", "Contramão proibida: 5x", "Pela direita: média"]},
        {"label": "Velocidade", "items": ["Até 20%: média", "Até 50%: grave", "Acima: 3x + suspensão"]},
        {"label": "Direção", "items": ["Celular na mão", "Fone: média", "Cinto: grave"]},
        {"label": "Estacionar", "items": ["Pista: gravíssima", "Acostamento: leve", "Vaga especial: gravíssima"]},
    ],
}

QUIZ = quiz([
    ("C", "A infração grave gera cinco pontos no prontuário do condutor.", "Art. 259, II."),
    ("E", "Forçar passagem entre veículos em sentidos opostos é infração grave, sem suspensão.", "Gravíssima, 10x e suspensão (art. 191)."),
    ("C", "Transitar com o veículo pelo acostamento é infração gravíssima, com multa multiplicada por três.", "Art. 193."),
    ("E", "Deixar de usar o cinto de segurança é infração média.", "É grave (art. 167)."),
    ("C", "Pela Resolução CONTRAN 1.031/2026, a medição de 0,34 mg/L ou mais no etilômetro caracteriza também o crime de embriaguez ao volante.",
     "Art. 306 do CTB e Res. 1.031/2026."),
    ("E", "Estacionar na pista de rolamento de rodovia é infração leve.", "É gravíssima (art. 181, V)."),
    ("C", "Ultrapassar pela direita veículo de transporte coletivo parado para embarque de passageiros é infração gravíssima.", "Art. 200."),
    ("E", "Transpor bloqueio viário policial é infração média.", "Gravíssima com suspensão (art. 210)."),
    ("C", "Na reincidência em doze meses, a multa por dirigir sob influência de álcool é aplicada em dobro.", "Art. 165, parágrafo único."),
    ("E", "Usar a buzina entre 22h e 6h é infração grave.", "É leve (art. 227, III)."),
], 10)

SOURCES = ["CTB, arts. 161 a 259; Res. CONTRAN 1.031/2026.", SRC_R]
