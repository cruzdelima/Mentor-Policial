# -- coding: utf-8 --
"""Direitos Humanos · Pacto de San José da Costa Rica — RESUMO (revisão)."""
from common import *
from dh_sanjose_aprof import TOPIC

MATERIAL = material(
    "dh-sanjose-01", "DH", TOPIC, "resumo",
    "Convenção Americana (Pacto de San José da Costa Rica)", "Direitos Humanos · Sistema interamericano",
    "direitos_humanos_sanjose", "Direitos_Humanos_Pacto_San_Jose_RESUMO.pdf",
    "Direitos Humanos  ·  Pacto de San José (1969)",
    ["Pacto de San José", "da Costa Rica"], RES_SUB,
    RES_ITEMS("vida, prisão civil, art. 27, Comissão e Corte"),
    "Tópico do edital: Convenção Americana (Pacto de San José da Costa Rica) — Direitos Humanos",
    "Base: Convenção Americana sobre Direitos Humanos (1969), Decreto 678/1992.", 30)

THEORY = [
    exam("O que a banca cobra", "Vida e pena de morte, **prisão civil**, **art. 27** e **Comissão x Corte**."),
    h2("1. Direitos"),
    bl("OEA, **1969**; Brasil: **Decreto 678/1992**; status **supralegal**; Corte reconhecida em **1998**.",
       "Vida: **em geral** desde a concepção; pena de morte: só crimes mais graves, sem extensão, **sem restabelecimento**, nunca a **menor de 18**, "
       "**maior de 70** ou **grávida**.",
       "Prisão por dívida: vedada, salvo **alimentos** (SV 25).",
       "Garantias: juiz sem demora, presunção de inocência, não se autoincriminar, **duplo grau**, ne bis in idem.",
       "Expressão **sem censura prévia** (salvo espetáculos, para proteger a infância); direito de **resposta**."),
    tb(["Art. 27: não suspensos", "Podem ser suspensos"], [0.5, 0.5], [
        ("Personalidade, vida, integridade, escravidão", "Liberdade pessoal, garantias judiciais em geral"),
        ("Legalidade, consciência e religião", "Expressão, reunião, associação"),
        ("Família, nome, criança, nacionalidade", "Propriedade, circulação"),
        ("Direitos políticos e garantias indispensáveis", "—"),
    ]),
    h2("2. Órgãos"),
    tb(["", "Comissão", "Corte"], [0.2, 0.4, 0.4], [
        ("Sede", "Washington", "San José"),
        ("Membros", "**7**, mandato de **4 anos**", "**7**, mandato de **6 anos**"),
        ("Quem aciona", "**Qualquer pessoa**, grupo ou ONG", "Só **Estados-partes** e a **Comissão**"),
        ("Decisão", "Recomendações e medidas cautelares", "Sentença **definitiva e inapelável**"),
    ]),
    nt("Admissibilidade: **esgotamento** dos recursos internos e **6 meses** da decisão definitiva, salvo falta de devido processo, impedimento "
       "ou **demora injustificada**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Decreto **678/1992**; supralegal.",
       "Vida desde a concepção, **em geral**.",
       "Pena de morte não volta.",
       "Prisão civil: só **alimentos**.",
       "Família e nome: **não** se suspendem.",
       "Comissão: 7 membros, **4 anos**.",
       "Corte: 7 juízes, **6 anos**.",
       "Corte: só **Estados e Comissão**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PACTO DE SAN JOSÉ",
    "rootSub": "Convenção Americana de 1969",
    "left": [
        {"label": "Incorporação", "items": ["Decreto 678/1992", "Status supralegal", "Corte desde 1998"]},
        {"label": "Vida", "items": ["Em geral, da concepção", "Sem restabelecer a pena", "Nunca a menor de 18"]},
        {"label": "Liberdade", "items": ["Juiz sem demora", "Prisão civil: alimentos", "Duplo grau"]},
        {"label": "Art. 27", "items": ["Guerra ou emergência", "Família e nome ficam", "Reunião pode cair"]},
    ],
    "right": [
        {"label": "Comissão", "items": ["Sete membros", "Mandato de 4 anos", "Petição de qualquer um"]},
        {"label": "Corte", "items": ["Sete juízes", "Mandato de 6 anos", "Estados e Comissão"]},
        {"label": "Petição", "items": ["Esgotar o interno", "Prazo de 6 meses", "Sem litispendência"]},
        {"label": "Sentença", "items": ["Definitiva", "Inapelável", "Indenização executável"]},
    ],
}

QUIZ = quiz([
    ("C", "A Convenção Americana não admite o restabelecimento da pena de morte nos Estados que a aboliram.", "Art. 4º, 3."),
    ("E", "A Convenção Americana admite a prisão civil do depositário infiel.", "Só admite a do devedor de alimentos (art. 7º, 7)."),
    ("C", "O direito ao nome não pode ser suspenso no estado de emergência.", "Art. 27, 2."),
    ("E", "A liberdade de associação está na lista de direitos que nunca podem ser suspensos.", "Não está no art. 27, 2."),
    ("C", "Qualquer pessoa, ainda que não seja a vítima, pode apresentar petição à Comissão Interamericana.", "Art. 44."),
    ("E", "O indivíduo pode submeter caso diretamente à Corte Interamericana.", "Só Estados-partes e a Comissão (art. 61)."),
    ("C", "Os membros da Comissão Interamericana têm mandato de quatro anos.", "Art. 37."),
    ("E", "A Corte Interamericana tem sede em Washington.", "Tem sede em San José; a Comissão é que fica em Washington."),
    ("C", "A petição à Comissão deve ser apresentada em seis meses da notificação da decisão definitiva interna.", "Art. 46, 1, b."),
    ("E", "As sentenças da Corte Interamericana podem ser revistas pelo STF antes de produzir efeitos no Brasil.", "São definitivas e inapeláveis (art. 67)."),
], 10)

SOURCES = ["Convenção Americana sobre Direitos Humanos, Decreto 678/1992.", SRC_R]
