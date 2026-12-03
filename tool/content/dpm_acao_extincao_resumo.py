# -- coding: utf-8 --
"""Direito Penal Militar · Ação penal e extinção da punibilidade — RESUMO (revisão)."""
from common import *
from dpm_acao_extincao_aprof import TOPIC

MATERIAL = material(
    "dpm-acao-extincao-01", "DPM", TOPIC, "resumo",
    "Ação penal e extinção da punibilidade no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_acao_extincao", "Penal_Militar_Acao_Extincao_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 121 a 135",
    ["Ação penal e extinção", "da punibilidade"], RES_SUB,
    RES_ITEMS("ação, causas extintivas, prescrição e reabilitação"),
    "Tópico do edital: Ação penal e extinção da punibilidade — Direito Penal Militar",
    "Base: CPM, arts. 121 a 135 (Lei 14.688/2023).", 20)

THEORY = [
    exam("O que a banca cobra", "Ação **pública**, as causas extintivas e a **tabela** de prescrição com as regras especiais."),
    bl("Ação **pública** por denúncia do **MP**; privada apenas **subsidiária**; **requisição** nos crimes dos arts. **136 a 141**.",
       "**Lei 9.099/1995**: não se aplica na Justiça Militar (art. 90-A).",
       "Extinção: **morte**, **anistia, graça ou indulto**, **abolitio**, **prescrição**, ressarcimento no **peculato culposo**, **perdão judicial**."),
    tb(["Pena máxima", "Prescreve em"], [0.5, 0.5], [
        ("Morte", "**30 anos**"), ("> 12 anos", "**20 anos**"), ("> 8 até 12", "**16 anos**"), ("> 4 até 8", "**12 anos**"),
        ("> 2 até 4", "**8 anos**"), ("1 a 2 anos", "**4 anos**"), ("< 1 ano", "**3 anos**"),
    ]),
    bl("Termo inicial: consumação; tentativa, fim da atividade; **permanente**, fim da permanência; **falsidade**, quando conhecido.",
       "Concurso e continuado: prescrição **isolada** de cada crime.",
       "Interrompem: **instauração do processo**, sentença ou acórdão condenatório, início ou continuação da pena, **reincidência**.",
       "Executória: pena imposta; **+ 1/3** para criminoso habitual ou por tendência.",
       "**Metade**: menor de 21 ou maior de 70. **Acessórias**: imprescritíveis.",
       "**Insubmissão**: corre a partir dos **30 anos**. **Deserção**: extingue só aos **45** (praça) ou **60** (oficial).",
       "**Reabilitação**: após **5 anos**; nova tentativa em **2 anos**; cancela antecedentes."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Ação **pública**.",
       "Sem Lei 9.099.",
       "Morte prescreve em **30**.",
       "Menor de 1 ano: **3**.",
       "21 ou 70: **metade**.",
       "Insubmissão: **30 anos**.",
       "Deserção: **45 ou 60**.",
       "Reabilitação: **5 anos**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "AÇÃO E EXTINÇÃO",
    "rootSub": "CPM, arts. 121 a 135",
    "left": [
        {"label": "Ação penal", "items": ["Pública, pelo MP", "Privada subsidiária", "Requisição: 136 a 141"]},
        {"label": "Extinção", "items": ["Morte e anistia", "Abolitio e prescrição", "Perdão judicial"]},
        {"label": "Tabela", "items": ["Morte: 30 anos", "Acima de 12: 20 anos", "Menos de 1: 3 anos"]},
        {"label": "Termo inicial", "items": ["Consumação", "Fim da permanência", "Falsidade conhecida"]},
    ],
    "right": [
        {"label": "Interrupção", "items": ["Instauração", "Sentença condenatória", "Reincidência"]},
        {"label": "Especiais", "items": ["21 ou 70: metade", "Insubmissão: 30 anos", "Deserção: 45 ou 60"]},
        {"label": "Acessórias", "items": ["Imprescritíveis", "Executória + 1/3", "Habitual ou tendência"]},
        {"label": "Reabilitação", "items": ["Após 5 anos", "Renova em 2", "Cancela antecedentes"]},
    ],
}

QUIZ = quiz([
    ("C", "No CPM, a ação penal é promovida por denúncia do Ministério Público.", "Art. 121."),
    ("E", "A suspensão condicional do processo da Lei 9.099/1995 aplica-se na Justiça Militar.", "Art. 90-A da Lei 9.099."),
    ("C", "Crime com pena máxima superior a doze anos prescreve em vinte anos no CPM.", "Art. 125."),
    ("E", "No CPM, a pena de morte é imprescritível.", "Prescreve em 30 anos (art. 125)."),
    ("C", "A reincidência interrompe a prescrição.", "Art. 125, § 5º."),
    ("E", "Os prazos de prescrição dobram para o agente maior de setenta anos.", "São reduzidos à metade (art. 129)."),
    ("C", "Na insubmissão, a prescrição começa a correr quando o insubmisso completa trinta anos.", "Art. 131."),
    ("E", "No crime de deserção, a punibilidade extingue-se normalmente com o decurso do prazo prescricional, qualquer que seja a idade do desertor.", "Só aos 45 anos (praça) ou 60 (oficial) (art. 132)."),
    ("C", "A reabilitação cancela os antecedentes criminais mediante averbação.", "Art. 135."),
    ("E", "A prescrição no CPM só pode ser reconhecida se alegada pela defesa.", "Deve ser declarada de ofício (art. 133)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 121 a 135; Lei 9.099/1995, art. 90-A.", SRC_R]
