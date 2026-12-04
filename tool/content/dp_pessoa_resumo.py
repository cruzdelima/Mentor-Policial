# -- coding: utf-8 --
"""Direito Penal · Crimes contra a pessoa — RESUMO (revisão)."""
from common import *
from dp_pessoa_aprof import TOPIC

MATERIAL = material(
    "dp-pessoa-01", "DP", TOPIC, "resumo",
    "Crimes contra a pessoa", "Direito Penal · Parte Especial",
    "direito_penal_pessoa", "Direito_Penal_Crimes_Contra_Pessoa_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 121 a 154-B",
    ["Crimes contra", "a pessoa"], RES_SUB,
    RES_ITEMS("vida, lesão corporal, periclitação, honra e liberdade"),
    "Tópico do edital: Crimes contra a pessoa — Direito Penal",
    "Base: CP, arts. 121 a 154-B (atualizado até 2026).", 25)

THEORY = [
    exam("O que a banca cobra", "**Penas atualizadas** e as **distinções** entre os tipos."),
    tb(["Crime", "Pena e ponto-chave"], [0.32, 0.68], [
        ("Homicídio", "Simples **6 a 20**; qualificado **12 a 30**; culposo **1 a 3**"),
        ("Novas qualificadoras", "Agentes de segurança e justiça (VII), arma restrita, **< 14 anos**, **escola**"),
        ("Feminicídio (121-A)", "**20 a 40**; crime **autônomo**; hediondo"),
        ("Vicaricídio (121-B)", "Mata parente ou dependente **da mulher** para atingi-la: **20 a 40**"),
        ("Infanticídio", "Mãe, **estado puerperal**: **2 a 6** (detenção)"),
        ("Aborto legal", "**Médico**: necessário ou estupro (com consentimento)"),
        ("Lesão grave", "**> 30 dias**, perigo de vida, debilidade, aceleração do parto: **1 a 5**"),
        ("Lesão gravíssima", "Permanente, incurável, perda, deformidade, **aborto**: **2 a 8**"),
        ("Lesão doméstica/mulher", "**2 a 5** (reclusão); ação incondicionada (Súm. **542**)"),
        ("Maus-tratos / abandono", "Reclusão **2 a 5** (Lei 15.163/2025)"),
        ("Honra", "Calúnia: **crime**; difamação: **fato**; injúria: **qualidade**"),
        ("Contra a mulher", "Honra: **dobro**; ameaça: **dobro** e **incondicionada**"),
        ("Perseguição / psicológica", "**6 meses a 2 anos**; IA na 147-B: **+ metade**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Feminicídio: **autônomo**, 20 a 40.",
       "Vicaricídio: atinge a mulher **por meio** de outro.",
       "Privilegiado + qualificadora **objetiva**: possível.",
       "Lesão **aborto**: gravíssima.",
       "Lesão doméstica: **incondicionada**.",
       "Injúria: **sem** exceção da verdade.",
       "Injúria racial: **Lei 7.716**.",
       "Maus-tratos: **2 a 5**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIMES CONTRA A PESSOA",
    "rootSub": "arts. 121 a 154-B",
    "left": [
        {"label": "Homicídio", "items": ["Simples: 6 a 20", "Qualificado: 12 a 30", "Culposo: 1 a 3"]},
        {"label": "Feminicídio", "items": ["Autônomo: 20 a 40", "Razão de gênero", "Hediondo"]},
        {"label": "Vida", "items": ["Infanticídio", "Aborto: 124 a 128", "Vicaricídio"]},
        {"label": "Lesão", "items": ["Grave: 1 a 5", "Gravíssima: 2 a 8", "Doméstica: 2 a 5"]},
    ],
    "right": [
        {"label": "Periclitação", "items": ["Omissão de socorro", "Maus-tratos: 2 a 5", "Abandono: 2 a 5"]},
        {"label": "Honra", "items": ["Calúnia: crime", "Difamação: fato", "Injúria: qualidade"]},
        {"label": "Ação na honra", "items": ["Regra: privada", "Funcionário: 714", "Mulher: dobro"]},
        {"label": "Liberdade", "items": ["Ameaça", "Perseguição", "Violência psicológica"]},
    ],
}

QUIZ = quiz([
    ("C", "O feminicídio é crime autônomo punido com reclusão de vinte a quarenta anos.", "Art. 121-A."),
    ("E", "O homicídio simples é punido com reclusão de doze a trinta anos.", "6 a 20 anos; 12 a 30 é o qualificado."),
    ("C", "A lesão corporal que resulta deformidade permanente é gravíssima.", "Art. 129, § 2º, IV."),
    ("E", "A lesão corporal leve contra a mulher no âmbito doméstico depende de representação.", "É incondicionada (Súmula 542 do STJ)."),
    ("C", "Na calúnia, imputa-se falsamente fato definido como crime.", "Art. 138."),
    ("E", "A injúria racial continua prevista no § 3º do art. 140 do CP.", "Passou para a Lei 7.716/1989 (art. 2º-A)."),
    ("C", "O infanticídio é crime próprio da mãe sob influência do estado puerperal.", "Art. 123."),
    ("E", "O crime de maus-tratos é punido com detenção de dois meses a um ano.", "Reclusão de 2 a 5 anos (Lei 15.163/2025)."),
    ("C", "A pena da ameaça é aplicada em dobro quando cometida contra a mulher por razões da condição do sexo feminino.", "Art. 147, § 1º."),
    ("E", "O homicídio qualificado-privilegiado é hediondo.", "Prevalece que não é hediondo."),
], 10)

SOURCES = ["CP, arts. 121 a 154-B; Súmula 542 do STJ.", SRC_R]
