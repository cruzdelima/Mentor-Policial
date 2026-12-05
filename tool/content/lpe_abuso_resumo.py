# -- coding: utf-8 --
"""Legislação Penal Especial · Abuso de autoridade — RESUMO (revisão)."""
from common import *
from lpe_abuso_aprof import TOPIC

MATERIAL = material(
    "lpe-abuso-01", "LPE", TOPIC, "resumo",
    "Abuso de autoridade (Lei 13.869/2019)", "Legislação Penal Especial · Abuso de autoridade",
    "lpe_abuso_autoridade", "LPE_Abuso_Autoridade_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 13.869/2019",
    ["Abuso de", "autoridade"], RES_SUB,
    RES_ITEMS("dolo específico, efeitos e crimes policiais"),
    "Tópico do edital: Abuso de autoridade — Legislação Penal Especial",
    "Base: Lei 13.869/2019.", 25)

THEORY = [
    exam("O que a banca cobra", "**Dolo específico**, **hermenêutica**, **efeitos** e **crimes do dia a dia policial**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Sujeito ativo**", "Qualquer agente público, mesmo transitório e sem remuneração"),
        ("**Dolo específico**", "Prejudicar, beneficiar, capricho ou satisfação pessoal; sem culpa"),
        ("**Hermenêutica**", "Divergência de interpretação ou de avaliação de provas não é crime"),
        ("**Ação**", "Pública incondicionada; privada subsidiária"),
        ("**Efeitos**", "Indenizar; inabilitação 1 a 5 anos e perda do cargo só com reincidência e motivação"),
        ("**Restritivas**", "Prestação de serviços; suspensão do cargo de 1 a 6 meses com perda dos vencimentos"),
        ("**Prisão**", "Não comunicar flagrante; nota de culpa em 24 h; exibir preso; interrogar quem calou; não se identificar; interrogatório noturno "
         "(salvo flagrante ou consentimento); impedir advogado; celas mistas"),
        ("**Investigação**", "Invadir domicílio (não há crime com fundados indícios de flagrante, socorro, desastre); busca após 21 h ou antes das 5 h; prova "
         "ilícita; divulgar gravação; atribuir culpa em rede social; negar acesso aos autos"),
        ("**Algemas**", "Art. 17 vetado; vale a SV 11"),
        ("**Procedimento**", "CPP e Lei 9.099/1995"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Sem dolo específico: **não é crime**.",
       "Divergência de interpretação: **atípica**.",
       "Ação: **pública incondicionada**.",
       "Perda do cargo: **reincidência**.",
       "Nota de culpa: **24 h**.",
       "Interrogatório noturno: salvo **flagrante**.",
       "Busca: entre **5 h e 21 h**.",
       "Algemas: **SV 11**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ABUSO DE AUTORIDADE",
    "rootSub": "Lei 13.869/2019",
    "left": [
        {"label": "Sujeito", "items": ["Agente público", "Transitório", "Sem remuneração"]},
        {"label": "Dolo", "items": ["Prejudicar", "Beneficiar", "Capricho"]},
        {"label": "Ação e efeitos", "items": ["Incondicionada", "Indenizar", "Perda: reincidência"]},
        {"label": "Restritivas", "items": ["Serviços", "Suspensão 1 a 6 m", "Substitutivas"]},
    ],
    "right": [
        {"label": "Prisão", "items": ["Comunicar flagrante", "Nota de culpa", "Celas mistas"]},
        {"label": "Interrogatório", "items": ["Silêncio", "Noturno", "Advogado"]},
        {"label": "Domicílio", "items": ["Sem mandado", "21 h às 5 h", "Flagrante: exceção"]},
        {"label": "Investigação", "items": ["Prova ilícita", "Rede social", "Acesso aos autos"]},
    ],
}

QUIZ = quiz([
    ("C", "O abuso de autoridade exige finalidade específica do agente.", "Art. 1º, § 1º."),
    ("E", "A divergência na avaliação das provas configura abuso de autoridade.", "§ 2º."),
    ("C", "A perda do cargo depende de reincidência em crime de abuso de autoridade.", "Art. 4º, parágrafo único."),
    ("E", "Os crimes de abuso de autoridade são de ação penal privada.", "Pública incondicionada."),
    ("C", "Interrogar o preso à noite, sem flagrante e sem seu consentimento assistido, é crime.", "Art. 18."),
    ("E", "Impedir a entrevista reservada do preso com seu advogado é conduta atípica.", "Art. 20."),
    ("C", "Usar prova sabendo de sua ilicitude é abuso de autoridade.", "Art. 25, parágrafo único."),
    ("E", "O particular jamais responde por abuso de autoridade.", "Pode ser coautor ou partícipe."),
    ("C", "A suspensão do exercício do cargo, como pena restritiva, varia de 1 a 6 meses.", "Art. 5º, II."),
    ("E", "O art. 17 da Lei 13.869/2019 regula validamente o uso de algemas.", "Foi vetado."),
], 10)

SOURCES = ["Lei 13.869/2019; SV 11.", SRC_R]
