# -- coding: utf-8 --
"""Direito Constitucional · Constituição do Estado de Pernambuco — RESUMO (revisão)."""
from common import *
from dc_ce_pe_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-ce-pe-01", "DC", TOPIC, "resumo",
    "Constituição do Estado de Pernambuco", "Direito Constitucional · Constituição estadual",
    "constitucional_ce_pe", "Constitucional_Constituicao_de_Pernambuco_RESUMO.pdf",
    "Direito Constitucional  ·  Constituição de Pernambuco",
    ["Constituição de", "Pernambuco"], RES_SUB,
    RES_ITEMS("Poderes, militares do Estado e segurança pública (arts. 100 a 105)"),
    "Tópico do edital: Constituição do Estado de Pernambuco — Direito Constitucional",
    "Base: Constituição do Estado de Pernambuco, com emendas até a EC 71/2026.", 40)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "A **letra** dos arts. 100 a 105 (militares e segurança pública), a nomeação dos Comandantes, as **emendas** à Constituição estadual e "
         "**Fernando de Noronha**."),

    h2("1. Estrutura e Poderes"),
    bl("Promulgada em **5/10/1989** (poder constituinte **decorrente**). Recife é a capital; bandeira da **Revolução de 1817**.",
       "Estado exerce os poderes **não vedados** pela CF (competência remanescente, art. 5º).",
       "**Assembleia Legislativa**: 49 deputados, mandato de 4 anos.",
       "**Emenda** (art. 17): 1/3 da Assembleia, Governador e outros; **2 turnos**, **3/5**; promulgação pela **Mesa da Assembleia**; não emenda "
       "em intervenção federal, estado de defesa ou de sítio.",
       "**Governador**: 4 anos, 30 anos de idade mínima. Faltando Governador e Vice: **Presidente da Assembleia**, depois **Presidente do TJ**.",
       "**Art. 37, XIV**: Governador nomeia e exonera o Chefe da Polícia Civil e os **Comandantes da PM e do CBM**.",
       "**TJPE** julga MS e habeas data contra atos dos Comandantes; não há TJM (efetivo inferior a 20 mil); há **Conselho de Justiça Militar**.",
       "**ADI estadual** (art. 63): Governador, Mesa da Assembleia, Procurador-Geral de Justiça, Prefeitos, partidos e entidades estaduais."),
    key("Fernando de Noronha (art. 96)",
        "**Distrito Estadual**, autonomia administrativa e financeira; **Administrador-Geral** nomeado pelo Governador com **aprovação da "
        "Assembleia**; **Conselho Distrital** de **7** membros eleitos para **4 anos**."),

    h2("2. Militares do Estado (art. 100)"),
    bl("São militares do Estado os membros da **Polícia Militar** e do **Corpo de Bombeiros Militar**.",
       "**Patentes** conferidas pelo **Governador**, asseguradas aos oficiais da ativa, da reserva ou reformados.",
       "CF: hierarquia e disciplina; **sem greve e sem sindicato**; sem filiação partidária na ativa; perda do posto e da patente só por **tribunal**."),

    h2("3. Segurança pública (arts. 101 a 105)"),
    key("Órgãos permanentes (art. 101)",
        "I – Polícia Civil; II – Polícia Militar; III – Corpo de Bombeiros Militar (**EC 4/1994**); IV – Polícia Penal (**EC 53/2020**); "
        "V – **Guardas Municipais** (**EC 70/2026**); VI – **órgãos executivos de trânsito** (**EC 71/2026**)."),
    tb(["Artigo", "Conteúdo"], [0.16, 0.84], [
        ("101", "Dever do Estado, direito e responsabilidade de todos. **§ 2º**: **Governador**, com o **Conselho de Defesa Social**, define a política de defesa social"),
        ("102", "PC, PM e CBM (na **Secretaria de Defesa Social**) e PP (no sistema penal): **estatutos próprios**, carreira, hierarquia e disciplina"),
        ("103", "**Polícia Civil**: polícia judiciária e apuração de infrações penais, **exceto as militares**"),
        ("104", "**Polícia Penal**: segurança dos **estabelecimentos penais**"),
        ("105", "**PM**: **com exclusividade**, polícia ostensiva e preservação da ordem pública. **CBM**: **defesa civil**. Ambos forças auxiliares e reserva do Exército"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Segurança pública: **dever do Estado, direito e responsabilidade de todos**.",
       "Seis órgãos permanentes; **Guardas Municipais** e **trânsito** entraram em **2026**.",
       "Política de defesa social: **Governador** + **Conselho de Defesa Social**.",
       "PC: polícia judiciária, **exceto** infrações militares.",
       "PM: polícia ostensiva **com exclusividade**.",
       "CBM: **defesa civil**.",
       "Comandantes: nomeados e exonerados pelo **Governador**.",
       "Militares do Estado: **PM e CBM**; patentes pelo Governador.",
       "Emenda estadual: **2 turnos, 3/5**, promulga a **Mesa da Assembleia**.",
       "Noronha: **Distrito Estadual**, 7 conselheiros."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONSTITUIÇÃO DE PE",
    "rootSub": "promulgada em 5/10/1989",
    "left": [
        {"label": "Princípios", "items": ["Recife é a capital", "Bandeira de 1817", "Poderes não vedados pela CF"]},
        {"label": "Emendas", "items": ["Dois turnos, três quintos", "Promulga a Mesa da Assembleia", "Não em intervenção ou sítio"]},
        {"label": "Executivo", "items": ["Mandato de quatro anos", "Sucessão: Assembleia, depois TJ", "Nomeia os Comandantes"]},
        {"label": "Judiciário", "items": ["Conselho de Justiça Militar", "Sem Tribunal Militar", "ADI estadual: art. 63"]},
        {"label": "Fernando de Noronha", "items": ["Distrito Estadual", "Administrador-Geral", "Sete conselheiros"]},
    ],
    "right": [
        {"label": "Militares do Estado", "items": ["PM e Corpo de Bombeiros", "Patentes pelo Governador", "Sem greve nem sindicato"]},
        {"label": "Órgãos da segurança", "items": ["PC, PM, CBM, Polícia Penal", "Guardas Municipais: 2026", "Trânsito: 2026"]},
        {"label": "Coordenação", "items": ["Governador", "Conselho de Defesa Social", "Estatutos próprios"]},
        {"label": "Missões", "items": ["PC: polícia judiciária", "PM: ostensiva, com exclusividade", "CBM: defesa civil"]},
        {"label": "Polícia Penal", "items": ["Sistema penal", "Estabelecimentos penais", "Incluída em 2020"]},
    ],
}

QUIZ = quiz([
    ("C", "Segundo a Constituição do Estado de Pernambuco, o Corpo de Bombeiros Militar é órgão permanente do sistema de segurança pública.",
     "Art. 101, III."),
    ("E", "A Constituição de Pernambuco atribui à Polícia Civil e à Polícia Militar, concorrentemente, a polícia ostensiva.",
     "A polícia ostensiva cabe com exclusividade à Polícia Militar (art. 105)."),
    ("C", "Compete ao governador do estado nomear e exonerar o comandante do Corpo de Bombeiros Militar.",
     "Art. 37, XIV."),
    ("E", "As guardas municipais, por não integrarem o art. 144 da Constituição Federal em sua redação original, não figuram entre os órgãos permanentes de segurança pública da Constituição de Pernambuco.",
     "A EC 70/2026 incluiu as Guardas Municipais no art. 101 da Constituição estadual (inciso V)."),
    ("C", "Cabe ao governador do estado, assessorado por um Conselho de Defesa Social, o estabelecimento da Política de defesa social e a coordenação das ações de segurança pública.",
     "Art. 101, § 2º."),
    ("E", "À Polícia Civil de Pernambuco cabe a apuração das infrações penais militares praticadas por policiais militares.",
     "O art. 103 exclui as infrações penais militares."),
    ("C", "São militares do Estado de Pernambuco os membros da Polícia Militar e do Corpo de Bombeiros Militar.",
     "Art. 100."),
    ("E", "A emenda à Constituição de Pernambuco é promulgada pelo governador do estado, após sanção.",
     "É promulgada pela Mesa da Assembleia Legislativa, sem sanção (art. 17, § 2º)."),
    ("C", "Fernando de Noronha é organizado como distrito estadual, dotado de autonomia administrativa e financeira.",
     "Art. 96."),
    ("E", "À Polícia Penal de Pernambuco cabe a execução das atividades de defesa civil.",
     "À Polícia Penal cabe a segurança dos estabelecimentos penais; a defesa civil cabe ao Corpo de Bombeiros Militar."),
], 10)

SOURCES = [
    "Constituição do Estado de Pernambuco, arts. 1º a 5º, 17, 36, 37, 63, 96 e 100 a 105, com as emendas até a EC 71/2026.",
    SRC_R,
]
