# -- coding: utf-8 --
"""Direito Processual Penal Militar · Ação penal militar, sujeitos do processo e denúncia — RESUMO (revisão)."""
from common import *
from dppm_acao_aprof import TOPIC

MATERIAL = material(
    "dppm-acao-01", "DPPM", TOPIC, "resumo",
    "Ação penal militar, sujeitos do processo e denúncia", "Direito Processual Penal Militar · Ação penal",
    "processual_penal_militar_acao", "Processual_Penal_Militar_Acao_Penal_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 29 a 81",
    ["Ação penal militar,", "sujeitos e denúncia"], RES_SUB,
    RES_ITEMS("ação pública, juiz, MP, assistente, defensor e denúncia"),
    "Tópico do edital: Ação penal militar — Direito Processual Penal Militar",
    "Base: CPPM, arts. 29 a 81.", 25)

THEORY = [
    exam("O que a banca cobra", "Os **princípios** da ação, os **limites do assistente** e os **números** da denúncia."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Ação (art. 29)", "**Pública**, por **denúncia** do MP; não há ação privada nem condicionada"),
        ("Obrigatoriedade (art. 30)", "Prova do fato em tese criminoso + **indícios de autoria**: denúncia obrigatória"),
        ("Requisição (art. 31)", "CPM, arts. **136 a 141** (segurança externa), agente militar"),
        ("Indisponibilidade (art. 32)", "MP **não desiste** da ação nem do recurso; pode **opinar** pela absolvição"),
        ("Processo (art. 35)", "Inicia com o **recebimento** da denúncia; efetiva-se com a **citação**"),
        ("Juiz impedido (art. 37)", "Atos **inexistentes**"),
        ("Assistente (arts. 60 a 68)", "Ofendido, representante ou sucessor; **não arrola** testemunhas; só recorre do **indeferimento**"),
        ("Defensor (art. 71)", "Ninguém é processado **sem defensor**, nem o foragido"),
        ("Denúncia (art. 77)", "Até **6 testemunhas**; rol dispensável se houver prova documental"),
        ("Rejeição (art. 78)", "Sem requisitos (corrige em **3 dias**), fato atípico, punibilidade extinta, incompetência"),
        ("Prazo (art. 79)", "Preso **5**, solto **15** dias; dobro, ou triplo se **solto**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Ação militar: **sempre pública**.",
       "MP: **não desiste**, mas pode pedir absolvição.",
       "Conselho pode **condenar** mesmo assim.",
       "Assistente: **sem testemunhas**, sem recurso (salvo do indeferimento).",
       "Denúncia: **6 testemunhas**.",
       "Prazo: **5** preso, **15** solto.",
       "Triplo: só com acusado **solto**.",
       "Juiz impedido: ato **inexistente**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "AÇÃO PENAL MILITAR",
    "rootSub": "CPPM, arts. 29 a 81",
    "left": [
        {"label": "Ação", "items": ["Pública, pelo MP", "Obrigatória", "Indisponível"]},
        {"label": "Requisição", "items": ["CPM, arts. 136 a 141", "Segurança externa", "Agente militar"]},
        {"label": "Processo", "items": ["Começa: recebimento", "Efetiva: citação", "Fim: irrecorrível"]},
        {"label": "Juiz", "items": ["Impedido: inexistente", "Suspeito: recusável", "Provocada: não vale"]},
    ],
    "right": [
        {"label": "Assistente", "items": ["Ofendido ou sucessor", "Não arrola testemunha", "Recorre só se negado"]},
        {"label": "Defesa", "items": ["Sempre com defensor", "Foragido também", "Abandono: novo"]},
        {"label": "Denúncia", "items": ["Até 6 testemunhas", "Corrige em 3 dias", "Rejeição: RESE"]},
        {"label": "Prazos", "items": ["Preso: 5 dias", "Solto: 15 dias", "Triplo: só solto"]},
    ],
}

QUIZ = quiz([
    ("C", "O Ministério Público pode opinar pela absolvição do acusado no processo penal militar.", "Art. 54, parágrafo único."),
    ("E", "Admite-se ação penal privada exclusiva nos crimes militares contra a honra.", "A ação penal militar é pública (art. 29)."),
    ("C", "O processo penal militar inicia-se com o recebimento da denúncia.", "Art. 35."),
    ("E", "O assistente de acusação pode recorrer de qualquer decisão desfavorável à acusação.", "Só do despacho que indefere a assistência (art. 65, § 1º)."),
    ("C", "A denúncia pode arrolar até seis testemunhas.", "Art. 77, *h*."),
    ("E", "Com o acusado solto, o prazo para oferecimento da denúncia é de cinco dias.", "Quinze dias; cinco é o prazo com o acusado preso (art. 79)."),
    ("C", "O rol de testemunhas da denúncia pode ser dispensado se houver prova documental suficiente.", "Art. 77, parágrafo único."),
    ("E", "Oferecida a denúncia, o MP pode desistir da ação penal militar.", "É vedado (art. 32)."),
    ("C", "O acusado foragido não pode ser julgado sem defensor.", "Art. 71."),
    ("E", "Os atos praticados por juiz impedido são apenas anuláveis.", "São inexistentes (art. 37, parágrafo único)."),
], 10)

SOURCES = ["CPPM, arts. 29 a 81.", SRC_R]
