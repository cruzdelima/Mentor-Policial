# -- coding: utf-8 --
"""Direito Processual Penal Militar · Processos especiais, nulidades e recursos — RESUMO (revisão)."""
from common import *
from dppm_especiais_aprof import TOPIC

MATERIAL = material(
    "dppm-especiais-01", "DPPM", TOPIC, "resumo",
    "Processos especiais, nulidades e recursos", "Direito Processual Penal Militar · Processos especiais e recursos",
    "processual_penal_militar_especiais", "Processual_Penal_Militar_Especiais_Nulidades_Recursos_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 451 a 587",
    ["Processos especiais,", "nulidades e recursos"], RES_SUB,
    RES_ITEMS("deserção, habeas corpus, nulidades, recursos e súmulas"),
    "Tópico do edital: Processos especiais e recursos — Direito Processual Penal Militar",
    "Base: CPPM, arts. 451 a 587.", 25)

THEORY = [
    exam("O que a banca cobra", "**Prazos** recursais, **deserção** e **HC disciplinar**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Termo de deserção", "**Instrução provisória**; 2 testemunhas; sujeita à **prisão**"),
        ("Contagem", "Zero hora do **dia seguinte** à falta"),
        ("Prazo do desertor", "Solto se não julgado em **60 dias** (salvo se causou a demora)"),
        ("Oficial / praça", "Oficial **agregado**; praça sem estabilidade **excluída** (apta: reincluída)"),
        ("Habeas corpus", "Não cabe contra **punição disciplinar** (CF, art. 142, § 2º); STF: só **legalidade**"),
        ("Súmula 694 do STF", "Sem HC contra **exclusão** ou **perda de patente**"),
        ("Correição parcial", "Erro, abuso ou ato **tumultuário** sem recurso; **5 dias**"),
        ("Nulidade (art. 499)", "**Sem prejuízo, não há nulidade**; quem causou não argui"),
        ("RESE", "**3 dias**; cabe contra decreto de **preventiva** e sobre **menagem**"),
        ("Apelação", "**5 dias**; razões em **10**; independe de prisão (Súm. **347** STJ)"),
        ("Embargos", "**5 dias**; não cabem de acórdão **unânime** (salvo declaração)"),
        ("Empate", "Prevalece o **mais favorável** ao réu"),
        ("Revisão", "**A qualquer tempo**; nunca agrava a pena"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Deserção: termo = **instrução provisória**.",
       "Desertor: solto em **60 dias** sem julgamento.",
       "HC disciplinar: só **legalidade**.",
       "Nulidade exige **prejuízo**.",
       "RESE **3**, apelação **5**, embargos **5**.",
       "Apela **solto** (Súmula 347).",
       "Empate: **pró-réu**.",
       "Revisão: **nunca** agrava."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ESPECIAIS E RECURSOS",
    "rootSub": "CPPM, arts. 451 a 587",
    "left": [
        {"label": "Deserção", "items": ["Termo: instrução", "Prisão imediata", "Solto em 60 dias"]},
        {"label": "Desertor", "items": ["Oficial: agregado", "Praça: excluída", "Apta: reincluída"]},
        {"label": "Habeas corpus", "items": ["Disciplina: não cabe", "STF: legalidade", "Súmula 694"]},
        {"label": "Nulidades", "items": ["Sem prejuízo, não", "Quem causou, não", "Presença sana"]},
    ],
    "right": [
        {"label": "RESE", "items": ["Prazo: 3 dias", "Preventiva, menagem", "Razões: 5 dias"]},
        {"label": "Apelação", "items": ["Prazo: 5 dias", "Sem prisão (347)", "Empate: pró-réu"]},
        {"label": "Embargos", "items": ["Prazo: 5 dias", "Nulidade, infringentes", "Unânime: só declaração"]},
        {"label": "Revisão", "items": ["A qualquer tempo", "Prova nova ou falsa", "Nunca agrava"]},
    ],
}

QUIZ = quiz([
    ("C", "O termo de deserção tem caráter de instrução provisória.", "Art. 452."),
    ("E", "O oficial desertor é excluído do serviço ativo assim que lavrado o termo de deserção.", "É agregado (art. 454, § 1º)."),
    ("C", "O desertor não julgado em sessenta dias da apresentação ou captura é posto em liberdade, salvo se deu causa à demora.", "Art. 453."),
    ("E", "Cabe habeas corpus para rever a conveniência e a oportunidade de punição disciplinar militar.",
     "Não cabe (CF, art. 142, § 2º); o STF admite apenas o exame da legalidade."),
    ("C", "Nenhum ato será declarado nulo se da nulidade não resultar prejuízo para a acusação ou para a defesa.", "Art. 499."),
    ("E", "O prazo para interposição do recurso em sentido estrito é de cinco dias.", "É de 3 dias (art. 518)."),
    ("C", "A apelação deve ser interposta no prazo de cinco dias.", "Art. 529."),
    ("E", "O réu condenado só pode apelar se recolhido à prisão.", "O conhecimento da apelação independe da prisão (Súmula 347 do STJ)."),
    ("C", "Na revisão criminal, a pena imposta jamais pode ser agravada.", "Art. 558, parágrafo único."),
    ("E", "Cabem embargos infringentes contra acórdão unânime.", "Só embargos de declaração (art. 539)."),
], 10)

SOURCES = ["CPPM, arts. 451 a 587; CF, art. 142, § 2º; Súmulas 694 do STF e 347 do STJ.", SRC_R]
