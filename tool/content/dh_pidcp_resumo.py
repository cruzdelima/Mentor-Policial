# -- coding: utf-8 --
"""Direitos Humanos · Pacto Internacional sobre Direitos Civis e Políticos — RESUMO (revisão)."""
from common import *
from dh_pidcp_aprof import TOPIC

MATERIAL = material(
    "dh-pidcp-01", "DH", TOPIC, "resumo",
    "Pacto Internacional sobre Direitos Civis e Políticos", "Direitos Humanos · Sistema global",
    "direitos_humanos_pidcp", "Direitos_Humanos_PIDCP_RESUMO.pdf",
    "Direitos Humanos  ·  PIDCP (1966)",
    ["Pacto Internacional sobre", "Direitos Civis e Políticos"], RES_SUB,
    RES_ITEMS("pena de morte, inderrogáveis e Comitê"),
    "Tópico do edital: Pacto Internacional sobre Direitos Civis e Políticos — Direitos Humanos",
    "Base: PIDCP (1966), Decreto 592/1992.", 25)

THEORY = [
    exam("O que a banca cobra", "Pena de morte, **direitos inderrogáveis**, **Comitê** e **Protocolos**."),
    h2("1. Pontos-chave"),
    bl("ONU, **1966**; Brasil: **Decreto 592/1992**; supralegal; aplicação **imediata**.",
       "Art. 1º: **autodeterminação dos povos** (comum aos dois Pactos).",
       "Pena de morte: crimes mais graves; nunca a **menor de 18** nem execução de **grávida**.",
       "Experiências médicas só com **livre consentimento**; processados separados dos condenados; jovens separados dos adultos.",
       "Prisão por **obrigação contratual**: proibida. Prisão preventiva **não** é a regra.",
       "A lei **proibirá** propaganda de guerra e apologia do ódio (art. 20)."),
    tb(["Inderrogáveis (art. 4º)", "Comitê de Direitos Humanos"], [0.5, 0.5], [
        ("Vida e proibição de tortura", "**18 membros**, mandato de **4 anos**"),
        ("Escravidão e servidão", "Atuam a **título pessoal**"),
        ("Prisão por dívida contratual", "Examina **relatórios** dos Estados"),
        ("Legalidade penal e personalidade jurídica", "Comunicações **interestatais** (com declaração)"),
        ("Pensamento, consciência e religião", "Petições **individuais**: **1º Protocolo**"),
    ]),
    nt("2º Protocolo: **abolição da pena de morte**. O Brasil aderiu aos dois Protocolos em 2009."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Decreto **592/1992**.",
       "Autodeterminação no **art. 1º**.",
       "Menor de 18 e **grávida**: sem pena de morte.",
       "Sem regra dos 70 anos.",
       "Dívida **contratual**: sem prisão.",
       "Religião é **inderrogável**.",
       "Comitê: **18** membros, **4** anos.",
       "Petição individual: **Protocolo**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PIDCP",
    "rootSub": "Pacto de Direitos Civis e Políticos",
    "left": [
        {"label": "Origem", "items": ["ONU, 1966", "Decreto 592/1992", "Aplicação imediata"]},
        {"label": "Vida", "items": ["Crimes mais graves", "Menor de 18: nunca", "Grávida: não executa"]},
        {"label": "Liberdade", "items": ["Juiz sem demora", "Preventiva não é regra", "Sem prisão contratual"]},
        {"label": "Processo", "items": ["Presunção de inocência", "Não se autoincriminar", "Recurso superior"]},
    ],
    "right": [
        {"label": "Emergência", "items": ["Ameaça à nação", "Proclamação oficial", "Aviso à ONU"]},
        {"label": "Inderrogáveis", "items": ["Vida e tortura", "Escravidão", "Religião e legalidade"]},
        {"label": "Comitê", "items": ["Dezoito membros", "Mandato de 4 anos", "Relatórios"]},
        {"label": "Protocolos", "items": ["Petições individuais", "Fim da pena de morte", "Brasil aderiu em 2009"]},
    ],
}

QUIZ = quiz([
    ("C", "O direito à autodeterminação dos povos está previsto no art. 1º do PIDCP.", "Comum aos dois Pactos."),
    ("E", "O PIDCP proíbe a pena de morte para maiores de setenta anos.", "Essa regra é do Pacto de San José."),
    ("C", "A sentença de morte não pode ser executada em mulher grávida.", "Art. 6º, 5."),
    ("E", "O PIDCP admite prisão por descumprimento de obrigação contratual.", "Art. 11 proíbe."),
    ("C", "A proibição de tortura é inderrogável, mesmo em emergência que ameace a nação.", "Art. 4º, 2."),
    ("E", "A liberdade de reunião é inderrogável segundo o PIDCP.", "Não consta do art. 4º, 2."),
    ("C", "O Comitê de Direitos Humanos compõe-se de dezoito membros.", "Art. 28."),
    ("E", "Os membros do Comitê de Direitos Humanos representam os governos de seus países.", "Atuam a título pessoal."),
    ("C", "O exame de petições individuais pelo Comitê depende do Primeiro Protocolo Facultativo.", "Protocolo de 1966."),
    ("E", "O Segundo Protocolo Facultativo ao PIDCP trata das petições individuais.", "Trata da abolição da pena de morte."),
], 10)

SOURCES = ["PIDCP (1966), Decreto 592/1992; Protocolos Facultativos.", SRC_R]
