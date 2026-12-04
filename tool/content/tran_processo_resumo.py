# -- coding: utf-8 --
"""Legislação de Trânsito · Processo administrativo de trânsito — RESUMO (revisão)."""
from common import *
from tran_processo_aprof import TOPIC

MATERIAL = material(
    "tran-processo-01", "TRAN", TOPIC, "resumo",
    "Processo administrativo de trânsito", "Legislação de Trânsito · CTB",
    "transito_processo", "Transito_Processo_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 280 a 290",
    ["Processo administrativo", "de trânsito"], RES_SUB,
    RES_ITEMS("autuação, notificações, descontos e recursos"),
    "Tópico do edital: Processo administrativo de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 280 a 290; Súmulas 127, 312 e 434 do STJ.", 25)

THEORY = [
    exam("O que a banca cobra", "**Prazos**, **efeito suspensivo**, **descontos** e **quem julga** cada instância."),
    tb(["Fase", "Regra"], [0.3, 0.7], [
        ("**Auto**", "Tipificação, local/data/hora, placa, prontuário e assinatura **sempre que possível**; servidor civil ou **PM designado**"),
        ("**Notificação da autuação**", "Expedir em **30 dias** (senão, arquivamento); defesa prévia com prazo **mínimo de 30 dias**"),
        ("**Notificação da penalidade**", "Em **180 dias** (sem defesa) ou **360** (com defesa); devolvida por endereço desatualizado = válida"),
        ("**Pagamento**", "**80%** até o vencimento; **60%** no sistema eletrônico com renúncia; sem restrição antes do fim da instância"),
        ("**JARI**", "Recurso à autoridade que impôs a penalidade; **efeito suspensivo**; **sem depósito**; pode ser entregue no **domicílio**"),
        ("**2ª instância**", "**30 dias**; União: **colegiado especial**; Estados/Municípios: **CETRAN**; DF: **CONTRANDIFE**"),
        ("**Fim da instância**", "Julgamento final; perda do prazo; **pagamento** com reconhecimento"),
    ]),
    bl("Súmulas do STJ: **312** (duas notificações); **127** (sem notificação, não se condiciona o licenciamento à multa); **434** (pagar não "
       "impede discutir na Justiça)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Autuação: **30 dias**.",
       "Defesa: **mínimo 30**.",
       "Penalidade: **180 ou 360**.",
       "Desconto: **20% ou 40%**.",
       "Recurso **sem depósito**.",
       "JARI: **efeito suspensivo**.",
       "PRF: **colegiado especial**.",
       "DETRAN: **CETRAN**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROCESSO",
    "rootSub": "CTB, arts. 280 a 290",
    "left": [
        {"label": "Auto", "items": ["Assinatura se possível", "Prova por equipamento", "PM designado lavra"]},
        {"label": "Autuação", "items": ["Expedir em 30 dias", "Defesa prévia", "Indicar condutor"]},
        {"label": "Penalidade", "items": ["180 dias sem defesa", "360 com defesa", "Decadência"]},
        {"label": "Pagamento", "items": ["80% no prazo", "60% no SNE", "Sem restrição antes"]},
    ],
    "right": [
        {"label": "JARI", "items": ["Efeito suspensivo", "Sem depósito", "Até 24 meses"]},
        {"label": "2ª instância", "items": ["Prazo de 30 dias", "Recorre quem perdeu", "Autoridade também"]},
        {"label": "Quem julga", "items": ["União: colegiado", "Estado: CETRAN", "DF: CONTRANDIFE"]},
        {"label": "Súmulas STJ", "items": ["312: duas notificações", "127: notificação", "434: pagar e discutir"]},
    ],
}

QUIZ = quiz([
    ("C", "A notificação da autuação deve ser expedida em até trinta dias, sob pena de arquivamento do auto.", "Art. 281, II."),
    ("E", "O agente de trânsito que lavra o auto de infração deve ser obrigatoriamente servidor estatutário.",
     "Pode ser celetista ou policial militar designado (art. 280, § 4º)."),
    ("C", "Aderindo ao sistema de notificação eletrônica e renunciando à defesa e ao recurso, o infrator pode pagar a multa com 40% de "
     "desconto.", "Art. 284, § 1º."),
    ("E", "O recurso à JARI não tem efeito suspensivo, de modo que a penalidade pode ser executada de imediato.", "Tem efeito suspensivo (art. 285)."),
    ("C", "O recurso de 2ª instância contra penalidade aplicada pelo DETRAN é julgado pelo CETRAN.", "Art. 289, II."),
    ("E", "Na 2ª instância, só o infrator pode recorrer.", "A autoridade também recorre se a JARI der provimento (art. 288)."),
    ("C", "A notificação de penalidade devolvida por recusa do destinatário é considerada válida.", "Art. 282, § 1º."),
    ("E", "O prazo para recorrer da penalidade é de, no máximo, quinze dias.", "Não inferior a 30 dias (art. 282, § 4º)."),
    ("C", "Pela Súmula 312 do STJ, o processo de imposição de multa exige a notificação da autuação e a da penalidade.", "Súmula 312."),
    ("E", "O não pagamento da multa durante o recurso administrativo gera juros de mora desde o vencimento original.",
     "Não incide cobrança moratória antes de encerrada a instância (art. 284, § 3º)."),
], 10)

SOURCES = ["CTB, arts. 280 a 290; Súmulas 127, 312 e 434 do STJ.", SRC_R]
