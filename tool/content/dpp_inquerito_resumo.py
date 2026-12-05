# -- coding: utf-8 --
"""Direito Processual Penal · Inquérito policial — RESUMO (revisão)."""
from common import *
from dpp_inquerito_aprof import TOPIC

MATERIAL = material(
    "dpp-inquerito-01", "DPP", TOPIC, "resumo",
    "Inquérito policial", "Direito Processual Penal · Investigação",
    "dpp_inquerito", "DPP_Inquerito_Policial_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 4º a 23",
    ["Inquérito", "policial"], RES_SUB,
    RES_ITEMS("características, instauração, prazos e arquivamento"),
    "Tópico do edital: Inquérito policial — Direito Processual Penal",
    "Base: CPP, arts. 4º a 23 e 28; Lei 12.830/2013; Lei 15.358/2026.", 30)

THEORY = [
    exam("O que a banca cobra", "**Características**, **instauração**, **prazos** e **arquivamento**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Características**", "Administrativo, inquisitivo, escrito, sigiloso (SV 14), dispensável, indisponível (delegado não arquiva)"),
        ("**Instauração**", "Incondicionada: ofício, requisição, requerimento (recurso ao chefe de polícia), flagrante; condicionada: representação; "
         "privada: requerimento"),
        ("**Anônima**", "Exige diligências preliminares"),
        ("**Indiciamento**", "Privativo do delegado, fundamentado (Lei 12.830/2013)"),
        ("**Prazos**", "CPP 10 preso (+15 pelo juiz das garantias) e 30 solto; federal 15 + 15; drogas 30 e 90 (dobráveis); Lei 15.358: 90 e 270 "
         "(+ igual período)"),
        ("**Arquivamento**", "MP decide, comunica e submete à revisão; vítima: 30 dias; delegado nunca"),
        ("**Desarquivar**", "Notícia de novas provas (art. 18); denúncia só com provas novas (Súm. 524)"),
        ("**Coisa julgada**", "Atipicidade e extinção da punibilidade: material"),
        ("**Valor**", "Não condena sozinho; ressalva: cautelares, não repetíveis, antecipadas (art. 155)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Delegado **não arquiva**.",
       "IP é **dispensável**.",
       "SV 14: **documentado**.",
       "Indiciar: **só o delegado**.",
       "CPP: **10 e 30**.",
       "Federal: **15 + 15**.",
       "Antifacção: **90 e 270**.",
       "Súmula 524: **provas novas**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INQUÉRITO",
    "rootSub": "CPP, arts. 4º a 23",
    "left": [
        {"label": "Natureza", "items": ["Administrativo", "Inquisitivo", "Dispensável"]},
        {"label": "Sigilo", "items": ["Art. 20", "SV 14", "Documentado"]},
        {"label": "Instauração", "items": ["Ofício", "Representação", "Requerimento"]},
        {"label": "Diligências", "items": ["Local do crime", "Corpo de delito", "Reprodução simulada"]},
    ],
    "right": [
        {"label": "Indiciamento", "items": ["Delegado", "Fundamentado", "Lei 12.830"]},
        {"label": "Prazos", "items": ["CPP: 10 e 30", "Federal: 15 + 15", "Antifacção: 90 e 270"]},
        {"label": "Arquivamento", "items": ["MP decide", "Vítima: 30 dias", "Delegado não"]},
        {"label": "Valor", "items": ["Art. 155", "Não condena só", "Cautelares valem"]},
    ],
}

QUIZ = quiz([
    ("C", "O inquérito policial é procedimento administrativo e dispensável.", "Características."),
    ("E", "O delegado pode arquivar o inquérito quando constatar a atipicidade do fato.", "Art. 17."),
    ("C", "Nos crimes de ação privada, o inquérito depende de requerimento de quem tenha qualidade para intentar a queixa.", "Art. 5º, § 5º."),
    ("E", "O MP pode requisitar ao delegado o indiciamento de determinado investigado.", "Ato privativo do delegado."),
    ("C", "No CPP, o prazo do inquérito com indiciado solto é de 30 dias.", "Art. 10."),
    ("E", "Na Lei de Drogas, os prazos do inquérito são de 10 e 30 dias.", "São 30 e 90, duplicáveis."),
    ("C", "Pela Súmula 524 do STF, arquivado o inquérito por despacho do juiz a requerimento do promotor, a ação penal só pode ser iniciada com novas "
     "provas.", "Desarquivamento."),
    ("E", "O advogado tem acesso irrestrito às diligências ainda em andamento no inquérito.", "SV 14: só ao já documentado."),
    ("C", "A Lei 15.358/2026 fixou em 270 dias o prazo do inquérito com indiciado solto, nos crimes que prevê.", "Prorrogável."),
    ("E", "A condenação pode basear-se exclusivamente em depoimentos colhidos no inquérito.", "Art. 155."),
], 10)

SOURCES = ["CPP; Lei 12.830/2013; Lei 15.358/2026; SV 14; Súmula 524 do STF.", SRC_R]
