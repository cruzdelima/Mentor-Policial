# -- coding: utf-8 --
"""Direito Administrativo · Responsabilidade civil do Estado — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-responsabilidade-01", "DA", "DA-10", "resumo",
    "Responsabilidade civil do Estado", "Direito Administrativo · Responsabilidade civil",
    "administrativo_responsabilidade", "Administrativo_Responsabilidade_Civil_do_Estado_RESUMO.pdf",
    "Direito Administrativo  ·  Responsabilidade civil",
    ["Responsabilidade", "civil do Estado"], RES_SUB,
    RES_ITEMS("risco administrativo, excludentes, omissão e casos policiais"),
    "Tópico do edital: Responsabilidade civil do Estado — Direito Administrativo",
    "Base: Constituição Federal (art. 37, § 6º) e jurisprudência do STF.", 30)

THEORY = [
    exam("O que a banca cobra", "**Art. 37, § 6º**, **risco administrativo**, **excludentes**, **omissão**, **dupla garantia** e casos policiais."),
    h2("1. Regra"),
    bl("**Risco administrativo**: objetiva (conduta + dano + nexo), **com excludentes**. **Risco integral** (sem excludentes): nuclear, ambiental.",
       "Respondem: pessoas de **direito público** e **privadas prestadoras de serviço público**. Estatal que **explora atividade econômica**: não.",
       "Alcança **usuários e não usuários**.",
       "**Dupla garantia** (Tema 940): a vítima processa o **Estado**; o agente responde **em regresso**, por **dolo ou culpa**."),
    h2("2. Excludentes e omissão"),
    bl("Excluem: **culpa exclusiva da vítima**, **força maior/caso fortuito**, **fato exclusivo de terceiro**. Culpa **concorrente** só **reduz**.",
       "**Omissão genérica**: falta do serviço (culpa anônima); **omissão específica** (dever de guarda): objetiva."),
    h2("3. Casos"),
    tb(["Caso", "Resposta"], [0.4, 0.6], [
        ("Policial em serviço", "Estado responde objetivamente"),
        ("Policial de folga com arma da corporação", "Estado responde"),
        ("Morte de preso (Tema 592)", "Responde, salvo morte inevitável"),
        ("Superlotação (Tema 365)", "Dano moral ao preso"),
        ("Crime de foragido (Tema 362)", "Só com nexo direto com a fuga"),
        ("Bala perdida em operação (Tema 1.237)", "Responde; perícia inconclusiva não afasta"),
        ("Erro judiciário / prisão além do tempo", "Indeniza (art. 5º, LXXV)"),
        ("Prescrição contra a Fazenda", "**5 anos**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Regra: **risco administrativo**.",
       "Risco **integral**: nuclear e ambiental.",
       "Prestadora de serviço público: **objetiva**; exploradora de atividade econômica: **não**.",
       "Não usuário também é **terceiro**.",
       "Vítima processa o **Estado** (dupla garantia).",
       "Regresso: **dolo ou culpa**.",
       "Culpa concorrente **reduz**; exclusiva **exclui**.",
       "Preso morto sob custódia: Estado **responde**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "RESPONSABILIDADE CIVIL",
    "rootSub": "art. 37, par. 6º",
    "left": [
        {"label": "Teorias", "items": ["Irresponsabilidade", "Culpa administrativa", "Risco administrativo"]},
        {"label": "Quem responde", "items": ["Direito público", "Prestadoras de serviço", "Não: atividade econômica"]},
        {"label": "Vítima", "items": ["Usuário e não usuário", "Processa o Estado", "Dupla garantia"]},
        {"label": "Regresso", "items": ["Contra o agente", "Dolo ou culpa", "Responsabilidade subjetiva"]},
    ],
    "right": [
        {"label": "Excludentes", "items": ["Culpa exclusiva da vítima", "Força maior", "Fato de terceiro"]},
        {"label": "Omissão", "items": ["Genérica: falta do serviço", "Específica: objetiva", "Dever de guarda"]},
        {"label": "Segurança pública", "items": ["Morte de preso: responde", "Foragido: nexo direto", "Bala perdida: Tema 1.237"]},
        {"label": "Exceções", "items": ["Risco integral: nuclear", "Erro judiciário", "Prescrição: 5 anos"]},
    ],
}

QUIZ = quiz([
    ("C", "A responsabilidade civil do Estado por atos comissivos de seus agentes é, em regra, objetiva.", "Risco administrativo."),
    ("E", "A teoria do risco administrativo não admite excludentes de responsabilidade.", "Admite; quem não admite é o risco integral."),
    ("C", "A culpa concorrente da vítima reduz o valor da indenização devida pelo Estado.", "Atenuante."),
    ("E", "A vítima de dano causado por policial em serviço deve propor a ação diretamente contra o policial.", "Dupla garantia: contra o Estado."),
    ("C", "As concessionárias de serviço público respondem objetivamente perante usuários e não usuários.", "RE 591.874."),
    ("E", "O Estado não responde pela morte de preso sob sua custódia.", "Responde, salvo se provar que a morte era inevitável (Tema 592)."),
    ("C", "O Estado indenizará o condenado por erro judiciário.", "Art. 5º, LXXV."),
    ("E", "As empresas públicas que exploram atividade econômica respondem objetivamente com base no art. 37, § 6º.", "O dispositivo alcança só as prestadoras de serviço público."),
    ("C", "A ação regressiva contra o agente exige dolo ou culpa.", "Art. 37, § 6º, parte final."),
    ("E", "Para a responsabilidade por dano nuclear, exige-se prova de culpa.", "Independe de culpa (art. 21, XXIII, d)."),
], 10)

SOURCES = ["Constituição Federal, arts. 5º, LXXV, 21, XXIII, e 37, § 6º; STF, Temas 362, 365, 592, 940 e 1.237.", SRC_R]
