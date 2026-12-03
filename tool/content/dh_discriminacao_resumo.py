# -- coding: utf-8 --
"""Direitos Humanos · Convenções contra a discriminação racial e contra a mulher — RESUMO (revisão)."""
from common import *
from dh_discriminacao_aprof import TOPIC

MATERIAL = material(
    "dh-discriminacao-01", "DH", TOPIC, "resumo",
    "Convenções contra a discriminação racial e contra a mulher", "Direitos Humanos · Proteção específica",
    "direitos_humanos_discriminacao", "Direitos_Humanos_Discriminacao_RESUMO.pdf",
    "Direitos Humanos  ·  Discriminação racial e mulher",
    ["Convenções contra", "a discriminação"], RES_SUB,
    RES_ITEMS("conceitos, ações afirmativas, comitês e Belém do Pará"),
    "Tópico do edital: Convenções contra a discriminação racial e contra a mulher — Direitos Humanos",
    "Base: Convenção de 1965, Convenção Interamericana de 2013, CEDAW e Belém do Pará.", 25)

THEORY = [
    exam("O que a banca cobra", "Os **conceitos**, as **ações afirmativas**, os **comitês** e o **status** de cada tratado."),
    tb(["Tratado", "Pontos-chave"], [0.3, 0.7], [
        ("**Racial (ONU, 1965)**", "Raça, cor, **descendência**, origem nacional ou étnica; não abrange cidadão x estrangeiro; difusão de ódio racial "
         "deve ser **crime**; **CERD**: 18 peritos; petição individual com **declaração** (Brasil, 2002)"),
        ("**Racismo (OEA, 2013)**", "Força de **emenda constitucional** (Decreto 10.932/2022); discriminação **indireta** e **múltipla**"),
        ("**CEDAW (ONU, 1979)**", "Distinção baseada no **sexo**, independente do **estado civil**; Comitê de **23** peritos; **Protocolo**: petições, sem "
         "reservas"),
        ("**Belém do Pará (OEA, 1994)**", "Violência **física, sexual ou psicológica**, baseada no **gênero**, pública ou privada, inclusive a tolerada pelo "
         "**Estado**; petição à **Comissão Interamericana**"),
    ]),
    bl("Ações afirmativas e **proteção à maternidade** **não** são discriminação; as medidas especiais são **temporárias**.",
       "CEDAW: mudar **padrões socioculturais** e estereótipos; vedada a demissão por **gravidez** ou **casamento**; casamento de **crianças** sem "
       "efeito.",
       "Caso **Maria da Penha** (2001): responsabilização pela **Comissão** Interamericana; origem da Lei 11.340/2006."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Racial: inclui **descendência**.",
       "Ação afirmativa **não** discrimina.",
       "CERD: **18** peritos.",
       "Racismo 2013: **emenda**.",
       "CEDAW: **23** peritos.",
       "Maternidade: proteção legítima.",
       "Belém: **público e privado**.",
       "Maria da Penha: **Comissão**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DISCRIMINAÇÃO",
    "rootSub": "Raça e gênero nos tratados",
    "left": [
        {"label": "Racial 1965", "items": ["Raça e descendência", "Ódio racial é crime", "Não cobre estrangeiro"]},
        {"label": "CERD", "items": ["Dezoito peritos", "Relatórios", "Petição com declaração"]},
        {"label": "Racismo 2013", "items": ["Força de emenda", "Discriminação indireta", "Ações afirmativas"]},
        {"label": "Ação afirmativa", "items": ["Temporária", "Não discrimina", "Cotas: ADPF 186"]},
    ],
    "right": [
        {"label": "CEDAW 1979", "items": ["Baseada no sexo", "Qualquer estado civil", "Fim dos estereótipos"]},
        {"label": "Comitê CEDAW", "items": ["Vinte e três peritos", "Protocolo: petições", "Sem reservas"]},
        {"label": "Belém do Pará", "items": ["Física, sexual, psíquica", "Pública e privada", "Tolerada pelo Estado"]},
        {"label": "Maria da Penha", "items": ["Comissão, 2001", "Omissão do Brasil", "Lei 11.340/2006"]},
    ],
}

QUIZ = quiz([
    ("C", "A Convenção de 1965 considera discriminação racial a distinção baseada em descendência.", "Art. 1º."),
    ("E", "As cotas raciais violam a Convenção contra a Discriminação Racial.", "Medidas especiais não são discriminação (art. 1º, 4)."),
    ("C", "A Convenção Interamericana contra o Racismo tem equivalência de emenda constitucional no Brasil.", "Decreto 10.932/2022."),
    ("E", "O CERD tem vinte e três membros.", "Tem dezoito; o Comitê CEDAW é que tem vinte e três."),
    ("C", "A CEDAW considera discriminatória a distinção baseada no sexo, independentemente do estado civil da mulher.", "Art. 1º."),
    ("E", "As medidas de proteção à maternidade configuram discriminação segundo a CEDAW.", "Não são discriminação (art. 4º, 2)."),
    ("C", "O Protocolo Facultativo à CEDAW prevê petições individuais.", "Decreto 4.316/2002."),
    ("E", "A Convenção de Belém do Pará não alcança a violência ocorrida no âmbito familiar.", "Alcança a violência na família e na unidade doméstica."),
    ("C", "Pela Convenção de Belém do Pará, a violência psicológica é forma de violência contra a mulher.", "Art. 1º."),
    ("E", "As petições com base na Convenção de Belém do Pará são dirigidas ao Comitê CEDAW.", "São dirigidas à Comissão Interamericana (art. 12)."),
], 10)

SOURCES = ["Decretos 65.810/1969, 10.932/2022, 4.377/2002, 4.316/2002 e 1.973/1996.", SRC_R]
