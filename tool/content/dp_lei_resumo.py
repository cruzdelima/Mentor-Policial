# -- coding: utf-8 --
"""Direito Penal · Aplicação da lei penal no tempo e no espaço — RESUMO (revisão)."""
from common import *
from dp_lei_aprof import TOPIC

MATERIAL = material(
    "dp-lei-01", "DP", TOPIC, "resumo",
    "Aplicação da lei penal no tempo e no espaço", "Direito Penal · Lei penal",
    "direito_penal_lei", "Direito_Penal_Lei_Penal_Tempo_Espaco_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 1º a 12",
    ["Lei penal no tempo", "e no espaço"], RES_SUB,
    RES_ITEMS("retroatividade, LUTA, extraterritorialidade e conflito aparente"),
    "Tópico do edital: Aplicação da lei penal no tempo e no espaço — Direito Penal",
    "Base: CP, arts. 1º a 12.", 20)

THEORY = [
    exam("O que a banca cobra", "**Retroatividade**, **LUTA** e as hipóteses do **art. 7º**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("*Abolitio criminis*", "Cessa execução e efeitos **penais**; efeitos **civis** ficam"),
        ("Lei benéfica", "**Retroage**, até após o trânsito; aplica o **juiz da execução** (Súm. 611 STF)"),
        ("Lei mais grave", "Não retroage; mas vale no **continuado/permanente** (Súm. 711 STF)"),
        ("Combinação de leis", "**Vedada** (Súm. 501 STJ)"),
        ("Temporária/excepcional", "**Ultra-ativas**"),
        ("Tempo (art. 4º)", "**Atividade**"),
        ("Lugar (art. 6º)", "**Ubiquidade**"),
        ("Território", "Navio/avião **público** onde estiver; **privado** em alto-mar"),
        ("Incondicionada", "Presidente, patrimônio público, adm. pública, genocídio"),
        ("Condicionada", "Tratado, brasileiro, navio/avião privado: condições **cumulativas**"),
        ("Estrangeiro x brasileiro", "+ requisição do **Ministro da Justiça**"),
        ("Prazo penal", "**Inclui** o dia do começo"),
        ("Conflito aparente", "Especialidade, subsidiariedade, consunção, alternatividade"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Lei boa **volta**; lei ruim **não**.",
       "*Abolitio*: civil **fica**.",
       "Súm. **711**: continuado e permanente.",
       "Temporária: **ultra-ativa**.",
       "**LUTA**.",
       "Incondicionada: pune **mesmo absolvido** fora.",
       "Prazo penal **inclui** o 1º dia.",
       "Falso no estelionato: **absorvido**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI PENAL",
    "rootSub": "tempo e espaço",
    "left": [
        {"label": "No tempo", "items": ["Benéfica retroage", "Grave não retroage", "Juiz da execução"]},
        {"label": "Abolitio", "items": ["Cessa a execução", "Efeito penal some", "Civil permanece"]},
        {"label": "Súmulas", "items": ["711: permanente", "611: execução", "501: sem combinação"]},
        {"label": "Temporárias", "items": ["Prazo ou situação", "Ultra-ativas", "Autorrevogáveis"]},
    ],
    "right": [
        {"label": "LUTA", "items": ["Lugar: ubiquidade", "Tempo: atividade", "Crime a distância"]},
        {"label": "Território", "items": ["Público: onde estiver", "Privado: alto-mar", "Estrangeiro no porto"]},
        {"label": "Extraterritorial", "items": ["Incondicionada", "Condicionada", "Ministro da Justiça"]},
        {"label": "Conflito", "items": ["Especialidade", "Subsidiariedade", "Consunção"]},
    ],
}

QUIZ = quiz([
    ("C", "A lei penal benéfica retroage mesmo após o trânsito em julgado da sentença condenatória.", "Art. 2º, parágrafo único."),
    ("E", "A *abolitio criminis* afasta a obrigação civil de reparar o dano.", "Os efeitos civis permanecem."),
    ("C", "O Código Penal adota a teoria da ubiquidade quanto ao lugar do crime.", "Art. 6º."),
    ("E", "Quanto ao tempo do crime, o CP considera o momento do resultado.", "Teoria da atividade (art. 4º)."),
    ("C", "As leis temporárias aplicam-se aos fatos praticados durante sua vigência, mesmo após o término do prazo.", "Art. 3º."),
    ("E", "A lei mais grave nunca se aplica ao crime permanente iniciado sob a lei anterior.", "Aplica-se se vigente antes da cessação da permanência (Súmula 711 do STF)."),
    ("C", "O crime contra a administração pública praticado por quem está a seu serviço, no estrangeiro, sujeita-se à extraterritorialidade incondicionada.", "Art. 7º, I, *c*."),
    ("E", "No prazo penal, exclui-se o dia do começo.", "Inclui-se (art. 10)."),
    ("C", "A embarcação privada brasileira em alto-mar é considerada extensão do território nacional.", "Art. 5º, § 1º."),
    ("E", "O STJ admite a combinação das partes benéficas de leis sucessivas.", "Súmula 501 do STJ."),
], 10)

SOURCES = ["CP, arts. 1º a 12; Súmulas 611 e 711 do STF; Súmulas 17 e 501 do STJ.", SRC_R]
