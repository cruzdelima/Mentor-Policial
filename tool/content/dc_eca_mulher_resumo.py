# -- coding: utf-8 --
"""Direito Constitucional · ECA, Estatuto da Juventude e Lei Maria da Penha — RESUMO (revisão)."""
from common import *
from dc_eca_mulher_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-eca-mulher-01", "DC", TOPIC, "resumo",
    "ECA, Estatuto da Juventude e Lei Maria da Penha", "Direito Constitucional · Família, criança, jovem e mulher",
    "constitucional_eca_juventude_mulher", "Constitucional_ECA_Juventude_Maria_da_Penha_RESUMO.pdf",
    "Direito Constitucional  ·  Criança, jovem e mulher",
    ["ECA, Juventude e", "Maria da Penha"], RES_SUB,
    RES_ITEMS("idades, apreensão, medidas, jovens e violência doméstica"),
    "Tópico do edital: ECA, Estatuto da Juventude e Lei Maria da Penha — Direito Constitucional",
    "Base: Leis 8.069/1990, 12.852/2013 e 11.340/2006 e súmulas do STJ.", 45)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "**Idades, prazos** e **o que o policial deve fazer**: apreensão de adolescente, afastamento do agressor, medidas protetivas."),

    h2("1. ECA"),
    tb(["Regra", "Conteúdo"], [0.34, 0.66], [
        ("Criança / adolescente", "Até **12 incompletos** / **12 a 18**; excepcionalmente até **21**"),
        ("Ato infracional", "Conduta descrita como crime ou contravenção; idade **na data do fato**"),
        ("Criança infratora", "Só **medidas de proteção** (art. 101)"),
        ("Apreensão", "Só em **flagrante** ou por **ordem escrita e fundamentada do juiz**; comunicação **imediata** ao juiz e à família"),
        ("Transporte", "**Proibido** em compartimento fechado de viatura em condições indignas ou de risco"),
        ("Internação provisória", "Máximo **45 dias**"),
        ("Internação", "Reavaliação a cada **6 meses**; máximo **3 anos**; liberação aos **21**"),
        ("Cabimento da internação", "**Violência ou grave ameaça**; **reiteração** em infrações graves; **descumprimento** reiterado (até 3 meses)"),
        ("PSC / LA", "PSC até **6 meses**, **8 h semanais**; liberdade assistida **mínimo 6 meses**"),
        ("Conselho Tutelar", "**5 membros**, **4 anos**, eleitos pela população; recondução permitida; não jurisdicional"),
    ]),
    bl("Maus-tratos e castigo físico: comunicação **obrigatória** ao Conselho Tutelar (art. 13).",
       "Crimes: privar de liberdade ilegalmente (230); **não comunicar** a apreensão (231); vexame (232); corrupção de menores (244-B, crime formal — Súmula 500).",
       "Tráfico, por si só, **não obriga** a internação (Súmula 492)."),

    h2("2. Estatuto da Juventude"),
    bl("Jovem: **15 a 29 anos**. De 15 a 18: **ECA** e, excepcionalmente, o Estatuto.",
       "**Meia-entrada** para estudantes e jovens de **baixa renda** (até 40% dos ingressos).",
       "Transporte interestadual: **2 vagas gratuitas** + **2 com 50%** de desconto para jovens de baixa renda (ID Jovem).",
       "Segurança pública: prioridade a jovens em **risco**, vulneráveis e **egressos** do sistema prisional."),

    h2("3. Lei Maria da Penha"),
    bl("Violência **baseada no gênero**, na unidade doméstica, na família ou em relação íntima de afeto, **sem exigir coabitação** (Súmula 600).",
       "Cinco formas: **física, psicológica, sexual, patrimonial e moral** (calúnia, difamação, injúria).",
       "Atendimento policial **especializado, ininterrupto**, preferencialmente por **servidoras**.",
       "Pedido de medidas protetivas ao juiz em **48 h**; juiz decide em **48 h**.",
       "Medidas protetivas **sem** depender de tipificação, inquérito ou BO; valem **enquanto houver risco**.",
       "Descumprir medida protetiva: **reclusão de 2 a 5 anos e multa** (art. 24-A); fiança no flagrante **só pelo juiz**.",
       "Renúncia à representação: **só perante o juiz**, em audiência.",
       "**Sem Lei 9.099** (art. 41); sem cesta básica ou multa isolada (art. 17)."),
    key("Afastamento do lar (art. 12-C)",
        "Risco atual ou iminente: afasta o **juiz**; o **delegado** (município **sem comarca**); o **policial** (sem comarca e **sem delegado "
        "disponível**). Juiz comunicado em **24 h** e decide em **24 h**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Criança até **12 incompletos**; jovem **15 a 29**.",
       "Apreensão: **flagrante** ou **ordem judicial** escrita.",
       "Internação: **45 dias** (provisória), **6 meses** (reavaliação), **3 anos** (máximo), **21** (liberação).",
       "Conselho Tutelar: **5** membros, **4** anos.",
       "Maria da Penha: **não** exige coabitação.",
       "Violência moral = **calúnia, difamação, injúria**.",
       "Afastamento pelo **policial**: sem comarca e sem delegado; juiz em **24 h**.",
       "Lesão corporal doméstica: ação **incondicionada** (Súmula 542).",
       "**Sem** insignificância (589), **sem** substituição por restritiva com violência (588), **sem** sursis processual (536).",
       "Descumprir protetiva: **2 a 5 anos**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIANÇA, JOVEM E MULHER",
    "rootSub": "ECA · Juventude · Maria da Penha",
    "left": [
        {"label": "ECA: idades", "items": ["Criança até 12 incompletos", "Adolescente de 12 a 18", "Excepcionalmente até 21"]},
        {"label": "Apreensão", "items": ["Flagrante ou ordem judicial", "Comunicar juiz e família", "Sem compartimento fechado"]},
        {"label": "Internação", "items": ["Provisória: 45 dias", "Reavaliação: 6 meses", "Máximo 3 anos, liberação aos 21"]},
        {"label": "Conselho Tutelar", "items": ["Cinco membros", "Mandato de quatro anos", "Não jurisdicional"]},
        {"label": "Juventude", "items": ["Jovem: 15 a 29 anos", "Meia-entrada", "Vagas no transporte"]},
    ],
    "right": [
        {"label": "Violência doméstica", "items": ["Baseada no gênero", "Casa, família ou afeto", "Sem exigir coabitação"]},
        {"label": "Formas", "items": ["Física e psicológica", "Sexual e patrimonial", "Moral: crimes contra a honra"]},
        {"label": "Polícia", "items": ["Atendimento ininterrupto", "Pedido ao juiz em 48 h", "Afastar o agressor do lar"]},
        {"label": "Medidas protetivas", "items": ["Sem depender de inquérito", "Valem enquanto houver risco", "Descumprir: 2 a 5 anos"]},
        {"label": "Súmulas do STJ", "items": ["542: lesão incondicionada", "589: sem insignificância", "600: sem coabitação"]},
    ],
}

QUIZ = quiz([
    ("C", "Segundo o ECA, à criança que pratica ato infracional correspondem apenas medidas de proteção.",
     "Art. 105. Medidas socioeducativas são aplicadas a adolescentes."),
    ("E", "A internação do adolescente pode durar até cinco anos, se o ato infracional for praticado com violência à pessoa.",
     "O período máximo de internação é de três anos (art. 121, § 3º)."),
    ("C", "O Conselho Tutelar é composto de cinco membros, escolhidos pela população local para mandato de quatro anos.",
     "Art. 132 do ECA."),
    ("E", "O Estatuto da Juventude considera jovens as pessoas com idade entre dezoito e trinta e cinco anos.",
     "Jovens são as pessoas entre 15 e 29 anos (art. 1º, § 1º)."),
    ("C", "A Lei Maria da Penha prevê como formas de violência doméstica e familiar contra a mulher a violência física, psicológica, sexual, patrimonial e moral.",
     "Art. 7º."),
    ("E", "Para configurar violência doméstica em relação íntima de afeto, a Lei Maria da Penha exige que agressor e vítima residam juntos.",
     "Não se exige coabitação (art. 5º, III; Súmula 600 do STJ)."),
    ("C", "Quando o município não for sede de comarca e não houver delegado disponível, o policial pode afastar imediatamente o agressor do lar, comunicando o juiz em vinte e quatro horas.",
     "Art. 12-C, III, e § 1º."),
    ("E", "As medidas protetivas de urgência só podem ser concedidas após a instauração de inquérito policial.",
     "Independem de inquérito, boletim de ocorrência, ação judicial ou tipificação penal (art. 19, § 5º)."),
    ("C", "Nos crimes praticados com violência doméstica e familiar contra a mulher, não se aplica a Lei 9.099/1995.",
     "Art. 41 da Lei Maria da Penha e Súmula 536 do STJ."),
    ("E", "A apreensão de adolescente deve ser comunicada ao juiz no prazo de quarenta e oito horas.",
     "A comunicação ao juiz e à família deve ser incontinenti, isto é, imediata (art. 107)."),
], 10)

SOURCES = [
    "Leis 8.069/1990, 12.852/2013 e 11.340/2006; Súmulas 492, 500, 536, 542, 588, 589 e 600 do STJ.",
    SRC_R,
]
