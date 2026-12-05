# -- coding: utf-8 --
"""Direito Processual Penal · Juiz das garantias e ANPP — RESUMO (revisão)."""
from common import *
from dpp_garantias_aprof import TOPIC

MATERIAL = material(
    "dpp-garantias-01", "DPP", TOPIC, "resumo",
    "Juiz das garantias e acordo de não persecução penal", "Direito Processual Penal · Pacote Anticrime",
    "dpp_juiz_garantias_anpp", "DPP_Juiz_Garantias_ANPP_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 3º-A a 3º-F e 28-A",
    ["Juiz das garantias", "e ANPP"], RES_SUB,
    RES_ITEMS("decisão do STF, requisitos e vedações do ANPP"),
    "Tópico do edital: Juiz das garantias e ANPP — Direito Processual Penal",
    "Base: CPP, arts. 3º-A a 3º-F e 28-A; STF, ADIs 6298 e outras.", 20)

THEORY = [
    exam("O que a banca cobra", "**Decisão do STF** sobre o juiz das garantias e **requisitos e vedações** do ANPP."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Juiz das garantias**", "Controla a legalidade da investigação e os direitos do investigado; obrigatório (STF)"),
        ("**Fim da competência**", "Oferecimento da denúncia"),
        ("**Não se aplica**", "Tribunais (originária), júri, violência doméstica, menor potencial ofensivo"),
        ("**Invalidado**", "Art. 3º-D (impedimento); autos acautelados na secretaria"),
        ("**Prorrogação do IP preso**", "Uma vez, até 15 dias"),
        ("**ANPP: requisitos**", "Não ser caso de arquivamento; confissão formal e circunstanciada; sem violência ou grave ameaça; pena mínima < 4"),
        ("**Condições**", "Reparar; renunciar a bens; serviço (mínima reduzida de 1/3 a 2/3); prestação pecuniária; outra"),
        ("**Vedações**", "Transação cabível; reincidente ou habitual; benefício em 5 anos; violência doméstica ou contra a mulher"),
        ("**Homologação**", "Audiência; voluntariedade e legalidade; juiz devolve se inadequado"),
        ("**Efeitos**", "Cumprido: extinção da punibilidade; descumprido: rescisão e denúncia; recusa do MP: órgão superior"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Garantias até o **oferecimento**.",
       "Fora: **júri** e **violência doméstica**.",
       "Prorroga IP preso: **15 dias**.",
       "ANPP: **confissão**.",
       "Pena mínima **< 4 anos**.",
       "Sem **violência ou grave ameaça**.",
       "Benefício anterior: **5 anos**.",
       "Cumprido: **extingue** a punibilidade."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PACOTE ANTICRIME",
    "rootSub": "Garantias e ANPP",
    "left": [
        {"label": "Juiz das garantias", "items": ["Legalidade", "Direitos do preso", "Obrigatório"]},
        {"label": "Competência", "items": ["Até o oferecimento", "Custódia", "Cautelares"]},
        {"label": "Exceções", "items": ["Tribunais", "Júri", "Violência doméstica"]},
        {"label": "STF", "items": ["3º-D inválido", "Autos remetidos", "Diligência pontual"]},
    ],
    "right": [
        {"label": "ANPP requisitos", "items": ["Confissão", "Sem violência", "Mínima < 4"]},
        {"label": "Condições", "items": ["Reparar dano", "Serviço", "Prestação pecuniária"]},
        {"label": "Vedações", "items": ["Transação cabível", "Reincidente", "5 anos"]},
        {"label": "Efeitos", "items": ["Homologação", "Rescisão", "Extinção"]},
    ],
}

QUIZ = quiz([
    ("C", "A competência do juiz das garantias termina com o oferecimento da denúncia, segundo o STF.", "ADI 6298 e outras."),
    ("E", "O juiz das garantias atua nos processos de competência originária dos tribunais.", "Excluídos."),
    ("C", "O ANPP pressupõe que não seja caso de arquivamento.", "Art. 28-A."),
    ("E", "O ANPP é cabível para reincidente, desde que a pena mínima seja baixa.", "Vedado (§ 2º, II)."),
    ("C", "O cumprimento integral do ANPP extingue a punibilidade.", "§ 13."),
    ("E", "O juiz é obrigado a homologar o ANPP firmado entre MP e investigado.", "Pode devolver ou recusar."),
    ("C", "A recusa do MP em propor o ANPP pode ser revista pelo órgão superior do MP.", "§ 14."),
    ("E", "A violência doméstica não impede o ANPP quando a pena mínima é inferior a 4 anos.", "Vedação expressa."),
    ("C", "O juiz das garantias decide sobre interceptação telefônica e busca e apreensão durante a investigação.", "Art. 3º-B."),
    ("E", "O ANPP é firmado sem a participação de defensor.", "Firmam MP, investigado e defensor."),
], 10)

SOURCES = ["CPP, arts. 3º-A a 3º-F e 28-A; STF.", SRC_R]
