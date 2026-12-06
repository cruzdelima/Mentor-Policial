# -- coding: utf-8 --
"""Biologia · Saúde e qualidade de vida das populações humanas — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:saude-e-qualidade-de-vida-das-populacoes-humanas"

MATERIAL = material(
    "bio-saude-02", "BIO", TOPIC, "aprofundado",
    "Saúde e qualidade de vida das populações humanas", "Biologia · Saúde",
    "biologia_saude_aprofundado", "Biologia_Saude_Qualidade_Vida_APROFUNDADO.pdf",
    "Biologia  ·  Saúde",
    ["Saúde e qualidade", "de vida"],
    ["Indicadores sociais e IDH, conceitos de epidemiologia, principais doenças no Brasil (agentes, transmissão e prevenção),",
     "Saúde Única, ISTs, drogas, obesidade, saúde mental, primeiros socorros e desenvolvimento sustentável, com 20 questões."],
    [("01", "Indicadores", "IDH, mortalidade infantil, esperança de vida"),
     ("02", "Epidemiologia", "endemia, epidemia, pandemia e Saúde Única"),
     ("03", "Doenças no Brasil", "vírus, bactérias, protozoários e vermes"),
     ("04", "ISTs, drogas e obesidade", "prevenção e efeitos"),
     ("05", "Saúde mental e primeiros socorros", "acolhimento, RCP, hemorragias e queimaduras"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Saúde e qualidade de vida das populações humanas — Biologia",
    "Base: biologia do ensino médio; Ministério da Saúde; PNUD (IDH); diretrizes de ressuscitação (AHA 2020).", 85)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **agente × transmissão × prevenção** das doenças (dengue pelo **Aedes**, esquistossomose pelo **caramujo**, leptospirose pela **urina do "
         "rato** nas enchentes), os conceitos de **endemia, epidemia e pandemia**, os componentes do **IDH** e condutas básicas de **primeiros socorros**, que fazem "
         "parte da rotina do bombeiro."),

    h2("1. Indicadores sociais e qualidade de vida"),
    bl("**Saúde** (OMS): estado de completo bem-estar **físico, mental e social**, e não apenas ausência de doença.",
       "**IDH** (Índice de Desenvolvimento Humano, do PNUD): combina **saúde** (esperança de vida ao nascer), **educação** (anos de estudo) e **renda** (renda per "
       "capita); varia de **0 a 1**.",
       "**Mortalidade infantil**: óbitos de menores de **1 ano** por mil nascidos vivos; é muito sensível às condições de **saneamento**, nutrição e atenção à "
       "saúde.",
       "Outros indicadores: **esperança de vida**, **índice de Gini** (desigualdade de renda), acesso a água tratada e esgoto, escolaridade.",
       "**Aspectos biológicos da pobreza**: desnutrição, doenças de veiculação hídrica e parasitoses ligadas à falta de saneamento."),

    h2("2. Epidemiologia e Saúde Única"),
    tb(["Conceito", "Significado", "Exemplo"], [0.2, 0.45, 0.35], [
        ("**Endemia**", "Doença **constante** em uma região, em níveis esperados", "Esquistossomose em áreas de PE; malária na Amazônia"),
        ("**Epidemia**", "Aumento **acima do esperado** em uma região", "Surto de dengue numa cidade"),
        ("**Pandemia**", "Epidemia que atinge **vários continentes**", "Covid-19 (2020)"),
    ]),
    bl("**Saúde Única** (*One Health*): abordagem que reconhece que a saúde **humana**, a **animal** e a do **ambiente** estão interligadas (zoonoses como raiva, "
       "leptospirose e gripe aviária; resistência a antimicrobianos).",
       "**Profilaxia**: medidas de **prevenção** (vacinação, saneamento, controle de vetores, higiene, uso de preservativos)."),

    h2("3. Principais doenças no Brasil"),
    tb(["Doença", "Agente", "Transmissão", "Prevenção"], [0.18, 0.2, 0.32, 0.3], [
        ("**Dengue, zika, chikungunya**", "Vírus", "Picada do mosquito ***Aedes aegypti***", "Eliminar água parada; vacina da dengue"),
        ("**Febre amarela**", "Vírus", "Mosquitos (Haemagogus, Aedes)", "**Vacina**"),
        ("**Malária**", "Protozoário (*Plasmodium*)", "Mosquito ***Anopheles*** (fêmea)", "Mosquiteiros, repelentes"),
        ("**Doença de Chagas**", "Protozoário (*Trypanosoma cruzi*)", "Fezes do **barbeiro**; alimentos contaminados (açaí, caldo de cana)", "Casas de alvenaria"),
        ("**Leishmanioses**", "Protozoário (*Leishmania*)", "Mosquito-palha (flebotomíneo); cão é reservatório", "Controle do vetor"),
        ("**Esquistossomose**", "Verme (*Schistosoma mansoni*)", "Larvas na **água doce** com o caramujo ***Biomphalaria***, penetrando na pele", "**Saneamento**; evitar banho em lagoas"),
        ("**Leptospirose**", "Bactéria (*Leptospira*)", "**Urina de rato** em água de **enchentes**, pela pele", "Evitar contato; botas e luvas"),
        ("**Tuberculose**", "Bactéria (bacilo de Koch)", "**Ar** (gotículas)", "Vacina **BCG**; tratamento completo"),
        ("**Hanseníase**", "Bactéria (*Mycobacterium leprae*)", "Vias aéreas, contato prolongado", "Diagnóstico e tratamento precoces"),
        ("**Tétano**", "Bactéria (*Clostridium tetani*)", "**Ferimentos** contaminados", "**Vacina**; soro no tratamento"),
        ("**Raiva**", "Vírus", "Mordida ou arranhão de mamífero infectado (cão, morcego)", "Vacinar animais; vacina e soro após exposição"),
    ]),
    trap("Pegadinha: antibiótico não trata vírus",
         "**Antibióticos** agem contra **bactérias**; **não** tratam dengue, gripe ou covid-19 (vírus). O uso indevido favorece a **seleção** de bactérias "
         "**resistentes**."),

    h2("4. ISTs, drogas e obesidade"),
    bl("**ISTs**: **HIV/aids** (vírus; ataca linfócitos T CD4; prevenção com preservativo, PrEP e PEP; tratamento antirretroviral), **sífilis** (bactéria "
       "*Treponema pallidum*; tratada com **penicilina**; risco de sífilis congênita), **HPV** (vírus; câncer do colo do útero; **vacina**), **hepatite B** "
       "(vírus; **vacina**), gonorreia (bactéria), herpes (vírus). O **preservativo** é a principal forma de prevenção.",
       "**Drogas**: **depressoras** do sistema nervoso (álcool, opioides, solventes), **estimulantes** (cocaína, crack, anfetaminas, nicotina) e **perturbadoras** "
       "(LSD, maconha, ecstasy). Causam **dependência** e **tolerância**; o álcool está associado a acidentes de trânsito e violência.",
       "**Obesidade**: **IMC = peso (kg) / altura² (m²)**; **≥ 30** indica obesidade (25 a 29,9: sobrepeso). Fatores: dieta hipercalórica e ultraprocessada, "
       "sedentarismo, genética. Aumenta o risco de diabetes tipo 2, hipertensão e doenças cardiovasculares."),

    h2("5. Saúde mental, primeiros socorros e sustentabilidade"),
    bl("**Saúde mental**: depressão e ansiedade são frequentes; fatores de proteção incluem vínculos sociais, sono, atividade física e acesso a tratamento. "
       "Profissionais de emergência estão expostos a **estresse pós-traumático**. O **CVV** atende pelo número **188**.",
       "**Parada cardiorrespiratória** (adulto): chamar ajuda (192/193), iniciar **compressões torácicas** no centro do peito, **100 a 120 por minuto**, com "
       "**5 a 6 cm** de profundidade, permitindo o retorno do tórax; usar o **DEA** assim que disponível.",
       "**Hemorragia externa**: **compressão direta** sobre o ferimento; torniquete em hemorragias graves de membros quando a compressão não basta.",
       "**Queimaduras**: resfriar com **água corrente** em temperatura ambiente; **não** usar gelo, pasta de dente ou manteiga; não estourar bolhas.",
       "**Engasgo** (obstrução total em adulto consciente): **manobra de Heimlich** (compressões abdominais).",
       "**Desenvolvimento sustentável**: atender às necessidades atuais sem comprometer as gerações futuras; a **Agenda 2030** da ONU tem **17 Objetivos de "
       "Desenvolvimento Sustentável** (ODS)."),

    h2("6. Como o Cebraspe cobra"),
    bl("IDH: **saúde, educação e renda**, de 0 a 1.",
       "Endemia: **constante**; epidemia: **aumento**; pandemia: **mundial**.",
       "Aedes: dengue, zika, chikungunya; Anopheles: **malária**; barbeiro: **Chagas**.",
       "Esquistossomose: **caramujo** e água doce; leptospirose: **urina de rato** em enchentes.",
       "Antibiótico **não** trata vírus; sífilis: **penicilina**.",
       "RCP: **100 a 120**/min, **5 a 6 cm**; queimadura: **água corrente**."),
]

QUIZ = quiz([
    ("C", "O IDH considera indicadores de saúde, educação e renda.", "Três dimensões."),
    ("E", "O IDH varia de 0 a 100, e valores maiores indicam pior desenvolvimento.", "Varia de 0 a 1; maior é melhor."),
    ("C", "A taxa de mortalidade infantil refere-se aos óbitos de menores de 1 ano por mil nascidos vivos.", "Indicador."),
    ("C", "Pandemia é uma epidemia que se espalha por vários continentes.", "Covid-19."),
    ("E", "Endemia é o aumento repentino e inesperado do número de casos em uma região.", "Isso é epidemia."),
    ("C", "A abordagem Saúde Única integra a saúde humana, a animal e a ambiental.", "One Health."),
    ("C", "Dengue, zika e chikungunya são transmitidas pelo mosquito Aedes aegypti.", "Arboviroses."),
    ("E", "A malária é causada por um vírus transmitido pelo Aedes aegypti.", "Protozoário, pelo Anopheles."),
    ("C", "A doença de Chagas pode ser transmitida pela ingestão de alimentos contaminados com o Trypanosoma cruzi.", "Açaí, caldo de cana."),
    ("C", "A esquistossomose está relacionada ao contato com água doce onde vive o caramujo hospedeiro.", "Biomphalaria."),
    ("C", "A leptospirose está associada ao contato com água de enchentes contaminada pela urina de ratos.", "Bactéria."),
    ("E", "A tuberculose é causada por um vírus e prevenida pela vacina antirrábica.", "Bactéria; vacina BCG."),
    ("E", "Antibióticos são eficazes no tratamento da dengue.", "Dengue é virose."),
    ("C", "A sífilis é causada por uma bactéria e pode ser tratada com penicilina.", "Treponema pallidum."),
    ("C", "Existe vacina contra o HPV, associado ao câncer do colo do útero.", "Prevenção."),
    ("E", "A cocaína é classificada como droga depressora do sistema nervoso central.", "É estimulante."),
    ("C", "Uma pessoa de 100 kg e 2 m de altura tem IMC de 25.", "100/4."),
    ("C", "Na RCP de adultos, recomendam-se compressões de 100 a 120 por minuto, com 5 a 6 cm de profundidade.", "Diretrizes AHA."),
    ("E", "Em queimaduras, deve-se aplicar gelo diretamente sobre a pele lesionada.", "Água corrente em temperatura ambiente."),
    ("C", "A Agenda 2030 da ONU estabelece 17 Objetivos de Desenvolvimento Sustentável.", "ODS."),
], 20)

SOURCES = ["BRASIL. Ministério da Saúde: guias de vigilância epidemiológica.", "PNUD. Índice de Desenvolvimento Humano.",
           "AMERICAN HEART ASSOCIATION. Diretrizes de RCP e ACE (2020).", "ONU. Agenda 2030.", SRC_A]
