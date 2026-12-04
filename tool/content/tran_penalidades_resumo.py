# -- coding: utf-8 --
"""Legislação de Trânsito · Penalidades e medidas administrativas — RESUMO (revisão)."""
from common import *
from tran_penalidades_aprof import TOPIC

MATERIAL = material(
    "tran-penalidades-01", "TRAN", TOPIC, "resumo",
    "Penalidades e medidas administrativas", "Legislação de Trânsito · CTB",
    "transito_penalidades", "Transito_Penalidades_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 256 a 279-A",
    ["Penalidades e medidas", "administrativas"], RES_SUB,
    RES_ITEMS("penalidades, pontos, suspensão, cassação e medidas administrativas"),
    "Tópico do edital: Penalidades e medidas administrativas — Legislação de Trânsito",
    "Base: CTB, arts. 256 a 279-A e 328.", 30)

THEORY = [
    exam("O que a banca cobra", "**Penalidade x medida**, a escada de **pontos**, os prazos de **suspensão** e as hipóteses de **cassação**."),
    tb(["Penalidades (autoridade)", "Medidas administrativas (agente)"], [0.5, 0.5], [
        ("Advertência por escrito", "Retenção do veículo"),
        ("Multa", "Remoção do veículo"),
        ("Suspensão do direito de dirigir", "Recolhimento de CNH, Permissão, CRV e CLA"),
        ("Cassação da CNH e da Permissão", "Transbordo do excesso de carga"),
        ("Curso de reciclagem", "Teste de alcoolemia e perícia; recolhimento de animais"),
    ]),
    bl("**Advertência**: obrigatória para infração **leve ou média** se não houver **outra infração em 12 meses**.",
       "**Pontos em 12 meses**: **20** (2 ou mais gravíssimas), **30** (1 gravíssima), **40** (nenhuma); quem exerce **atividade remunerada**: "
       "sempre **40**, com curso preventivo aos **30** (nova opção só após 12 meses).",
       "**Prazos**: por pontos, **6 meses a 1 ano** (reincidência **8 meses a 2 anos**); específica, **2 a 8 meses** (reincidência **8 a 18**).",
       "**Cassação**: dirigir **suspenso**; reincidência em 12 meses em **categoria diferente, entregar/permitir, álcool, racha, exibição e "
       "manobra perigosa**; **condenação** por crime de trânsito. Reabilitação após **2 anos**, com todos os exames.",
       "**Indicação do condutor**: **30 dias**; pessoa jurídica que não indica paga **NIC**.",
       "**Retenção**: sanável no local, libera; senão, condutor habilitado + CLA recolhido + **30 dias**. Coletivo com passageiros e carga "
       "perigosa ou perecível: retenção imediata **dispensável** se houver segurança.",
       "**Remoção**: estada até **6 meses**; leilão após **60 dias**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Remoção **não** é penalidade.",
       "Advertência: **leve ou média**.",
       "**20, 30, 40** pontos.",
       "Remunerado: **40** sempre.",
       "Pontos: **6 meses a 1 ano**.",
       "Específica: **2 a 8 meses**.",
       "Reabilitação: **2 anos**.",
       "Leilão: **60 dias**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PENALIDADES",
    "rootSub": "CTB, arts. 256 a 279-A",
    "left": [
        {"label": "Penalidades", "items": ["Advertência e multa", "Suspensão e cassação", "Reciclagem"]},
        {"label": "Advertência", "items": ["Leve ou média", "Sem infração em 12 meses", "Obrigatória"]},
        {"label": "Pontos", "items": ["20: duas gravíssimas", "30: uma gravíssima", "40: nenhuma"]},
        {"label": "Prazos", "items": ["Pontos: 6 a 12 meses", "Específica: 2 a 8 meses", "Reincidência maior"]},
    ],
    "right": [
        {"label": "Cassação", "items": ["Dirigir suspenso", "Reincidência listada", "Condenação"]},
        {"label": "Medidas", "items": ["Retenção e remoção", "Recolhimentos", "Transbordo e teste"]},
        {"label": "Retenção", "items": ["Sanável: libera", "CLA e 30 dias", "Coletivo: a critério"]},
        {"label": "Remoção", "items": ["Depósito", "Estada: 6 meses", "Leilão: 60 dias"]},
    ],
}

QUIZ = quiz([
    ("C", "A retenção do veículo é medida administrativa.", "Art. 269, I."),
    ("E", "A apreensão do veículo continua prevista no CTB como penalidade.", "Foi revogada pela Lei 13.281/2016."),
    ("C", "O condutor com duas infrações gravíssimas na pontuação tem o direito de dirigir suspenso ao atingir 20 pontos em doze meses.",
     "Art. 261, I, a."),
    ("E", "Na suspensão aplicada por infração que a preveja especificamente, sem prazo próprio, o período é de seis meses a um ano.",
     "É de 2 a 8 meses (art. 261, § 1º, II)."),
    ("C", "A reincidência, em doze meses, na infração de disputar corrida leva à cassação da CNH.", "Art. 263, II."),
    ("E", "A condenação judicial por delito de trânsito acarreta apenas a suspensão do direito de dirigir, nunca a cassação.",
     "Acarreta cassação (art. 263, III)."),
    ("C", "Não identificado o infrator no ato, o principal condutor ou o proprietário tem trinta dias, contados da notificação, para indicá-lo.",
     "Art. 257, § 7º."),
    ("E", "O pagamento das despesas de estada do veículo removido não tem limite de tempo.", "Limitado a 6 meses (art. 271, § 10)."),
    ("C", "O CLA é recolhido quando o licenciamento do veículo estiver vencido.", "Art. 274, II."),
    ("E", "As medidas administrativas substituem as penalidades quando a irregularidade é sanada no local.",
     "Não elidem as penalidades; são complementares (art. 269, § 2º)."),
], 10)

SOURCES = ["CTB, arts. 256 a 279-A e 328.", SRC_R]
