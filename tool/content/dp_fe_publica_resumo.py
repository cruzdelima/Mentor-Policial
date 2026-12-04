# -- coding: utf-8 --
"""Direito Penal · Crimes contra a fé pública — RESUMO (revisão)."""
from common import *
from dp_fe_publica_aprof import TOPIC

MATERIAL = material(
    "dp-fe-publica-01", "DP", TOPIC, "resumo",
    "Crimes contra a fé pública", "Direito Penal · Parte Especial",
    "direito_penal_fe_publica", "Direito_Penal_Fe_Publica_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 289 a 311-A",
    ["Crimes contra", "a fé pública"], RES_SUB,
    RES_ITEMS("moeda falsa, falsidades, uso, falsa identidade e veículos"),
    "Tópico do edital: Crimes contra a fé pública — Direito Penal",
    "Base: CP, arts. 289 a 311-A.", 20)

THEORY = [
    exam("O que a banca cobra", "**Material x ideológica**, equiparações e **súmulas**."),
    tb(["Crime", "Pena e ponto-chave"], [0.32, 0.68], [
        ("Moeda falsa", "**3 a 12**; boa-fé e repasse: detenção **6 meses a 2 anos**"),
        ("Falsificação grosseira", "**Estelionato**, Justiça estadual (Súm. **73**)"),
        ("Documento público", "**2 a 6**; funcionário: **+1/6**"),
        ("Equiparados a público", "Paraestatal, **cheque**/título, ações, livros mercantis, **testamento particular**"),
        ("Documento particular", "**1 a 5**; **cartão** de crédito/débito equiparado"),
        ("Falsidade ideológica", "Conteúdo falso: **1 a 5** (público) / **1 a 3** (particular)"),
        ("Uso de documento falso", "**Mesma pena** da falsificação; falsificador que usa: só o falso"),
        ("Falsa identidade", "Detenção **3 meses a 1 ano**; perante a polícia: **crime** (Súm. **522**)"),
        ("Absorção", "Falso exaurido no estelionato (Súm. **17**)"),
        ("Competência", "Órgão a que foi **apresentado** (Súm. **546**)"),
        ("Sinal de veículo (311)", "Placa, chassi: **3 a 6**; comercial: **4 a 8**"),
        ("Certames (311-A)", "**1 a 4**; com dano: **2 a 6**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Material: **forma**; ideológica: **conteúdo**.",
       "Cheque: **público** por equiparação.",
       "Cartão: **particular** por equiparação.",
       "Uso: **mesma pena** do falso.",
       "Falsa identidade na delegacia: **crime**.",
       "Moeda grosseira: **estelionato**.",
       "Falso no estelionato: **absorvido**.",
       "Placa adulterada: **art. 311**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "FÉ PÚBLICA",
    "rootSub": "arts. 289 a 311-A",
    "left": [
        {"label": "Moeda falsa", "items": ["3 a 12 anos", "Boa-fé: privilegiada", "Grosseira: Súm. 73"]},
        {"label": "Doc. público", "items": ["2 a 6 anos", "Cheque equiparado", "Testamento particular"]},
        {"label": "Doc. particular", "items": ["1 a 5 anos", "Cartão equiparado", "Forma falsa"]},
        {"label": "Ideológica", "items": ["Conteúdo falso", "Público: 1 a 5", "Particular: 1 a 3"]},
    ],
    "right": [
        {"label": "Uso", "items": ["Pena do falso", "Autor do falso: só ele", "Formal"]},
        {"label": "Identidade", "items": ["Falsa: subsidiária", "Súmula 522", "Doc. alheio: 308"]},
        {"label": "Súmulas STJ", "items": ["17: absorção", "73: grosseira", "546: competência"]},
        {"label": "Outros", "items": ["Placa, chassi: 311", "3 a 6 anos", "Certames: 311-A"]},
    ],
}

QUIZ = quiz([
    ("C", "O cheque é equiparado a documento público para fins penais.", "Art. 297, § 2º."),
    ("E", "Na falsidade ideológica, a forma do documento é falsificada.", "A forma é verdadeira; o conteúdo é falso."),
    ("C", "O uso de documento falso tem a mesma pena da falsificação.", "Art. 304."),
    ("E", "Atribuir-se falsa identidade perante a polícia para esconder antecedentes é fato atípico.", "Súmula 522 do STJ."),
    ("C", "A falsificação grosseira de moeda pode configurar estelionato, de competência da Justiça estadual.", "Súmula 73 do STJ."),
    ("E", "O cartão de crédito é equiparado a documento público.", "A documento particular (art. 298, parágrafo único)."),
    ("C", "Adulterar o chassi de veículo é crime punido com reclusão de três a seis anos e multa.", "Art. 311."),
    ("E", "O falsificador que usa o documento que falsificou responde pelos dois crimes.", "Responde só pela falsificação."),
    ("C", "O falso que se exaure no estelionato é por este absorvido.", "Súmula 17 do STJ."),
    ("E", "A moeda falsa admite o princípio da insignificância.", "Não admite: o bem jurídico é a fé pública."),
], 10)

SOURCES = ["CP, arts. 289 a 311-A; Súmulas 17, 73, 522 e 546 do STJ.", SRC_R]
