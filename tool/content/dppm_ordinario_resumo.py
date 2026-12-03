# -- coding: utf-8 --
"""Direito Processual Penal Militar · Processo ordinário — RESUMO (revisão)."""
from common import *
from dppm_ordinario_aprof import TOPIC

MATERIAL = material(
    "dppm-ordinario-01", "DPPM", TOPIC, "resumo",
    "Processo ordinário", "Direito Processual Penal Militar · Processos em espécie",
    "processual_penal_militar_ordinario", "Processual_Penal_Militar_Processo_Ordinario_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 384 a 450",
    ["Processo ordinário", "no CPPM"], RES_SUB,
    RES_ITEMS("prazos da instrução, testemunhas, julgamento, votação e sentença"),
    "Tópico do edital: Processo ordinário no CPPM — Direito Processual Penal Militar",
    "Base: CPPM, arts. 384 a 450.", 20)

THEORY = [
    exam("O que a banca cobra", "Os **números** do rito e o art. **437**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Preferência (art. 384)", "Réus **presos**"),
        ("Instrução (art. 390)", "**50** dias (preso) e **90** (solto), do recebimento da denúncia"),
        ("Início (art. 396)", "**Recebimento** da denúncia"),
        ("Conselho (art. 399)", "Juiz sorteia ou convoca e manda **citar**"),
        ("Interrogatório", "**Último ato** (STF, HC 127.900)"),
        ("Exceções (art. 407)", "**48 h**"),
        ("Testemunhas", "Acusação **6**; defesa **3** por acusado; notificação **3 dias** antes"),
        ("Alegações (art. 428)", "**8 dias** sucessivos; **12** com mais de 5 acusados"),
        ("Sustentação (art. 433)", "**3 h** + **3 h**; réplica e tréplica **1 h**; assistente: **metade**"),
        ("Votação (art. 435)", "Togado, militares do **mais moderno** ao mais antigo, presidente"),
        ("Art. 437", "Definição mais grave (se proposta pelo MP); **condena** mesmo com pedido de absolvição"),
        ("Sentença", "Redigida pelo **togado**, ainda que vencido; lida em até **8 dias**"),
        ("Lei 9.099/1995", "**Não** se aplica (art. 90-A)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Instrução: **50** preso, **90** solto.",
       "Defesa: **3** testemunhas por acusado.",
       "Alegações: **8 dias**.",
       "Sustentação: **3 h**; réplica: **1 h**.",
       "Vota primeiro o **togado**.",
       "Militares: do **mais moderno** ao mais antigo.",
       "Conselho **pode condenar** contra o MP.",
       "Sem **Lei 9.099**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROCESSO ORDINÁRIO",
    "rootSub": "CPPM, arts. 384 a 450",
    "left": [
        {"label": "Instrução", "items": ["Réu preso primeiro", "Preso: 50 dias", "Solto: 90 dias"]},
        {"label": "Início", "items": ["Recebe a denúncia", "Sorteia o Conselho", "Cita o acusado"]},
        {"label": "Conselhos", "items": ["Especial: oficiais", "Permanente: praças", "4 militares + togado"]},
        {"label": "Prova", "items": ["Acusação: 6", "Defesa: 3 por réu", "Interrogatório: fim"]},
    ],
    "right": [
        {"label": "Alegações", "items": ["8 dias sucessivos", "Mais de 5 réus: 12", "Depois: julgamento"]},
        {"label": "Sessão", "items": ["3 h para cada parte", "Réplica: 1 hora", "Assistente: metade"]},
        {"label": "Votação", "items": ["Togado primeiro", "Mais moderno a seguir", "Presidente por último"]},
        {"label": "Sentença", "items": ["Condena contra o MP", "Togado redige", "Leitura em 8 dias"]},
    ],
}

QUIZ = quiz([
    ("C", "A instrução criminal com réu solto deve terminar em noventa dias, contados do recebimento da denúncia.", "Art. 390."),
    ("E", "As alegações escritas têm prazo de quinze dias para cada parte.", "Oito dias, sucessivos (art. 428)."),
    ("C", "Na sustentação oral, a réplica e a tréplica têm uma hora cada.", "Art. 433, § 2º."),
    ("E", "Na votação do Conselho de Justiça, os juízes militares votam do mais antigo para o mais moderno.", "Votam por ordem inversa de hierarquia (art. 435)."),
    ("C", "O Conselho de Justiça pode condenar o acusado ainda que o Ministério Público tenha opinado pela absolvição.", "Art. 437, *b*."),
    ("E", "A sentença é redigida pelo juiz militar mais antigo do Conselho.", "É redigida pelo juiz togado, ainda que vencido (art. 438)."),
    ("C", "Os processos de réus presos têm preferência sobre os demais.", "Art. 384."),
    ("E", "Aplica-se a transação penal da Lei 9.099/1995 aos crimes militares punidos com detenção de até dois anos.", "Não se aplica (Lei 9.099/1995, art. 90-A)."),
    ("C", "As exceções podem ser opostas em quarenta e oito horas após o interrogatório.", "Art. 407."),
    ("E", "A defesa pode arrolar até seis testemunhas por acusado no processo ordinário.", "Até três por acusado (art. 417, § 2º)."),
], 10)

SOURCES = ["CPPM, arts. 384 a 450; Lei 9.099/1995, art. 90-A.", SRC_R]
