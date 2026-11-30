# -- coding: utf-8 --
"""Direito Administrativo · Intervenção do Estado na propriedade — RESUMO (revisão)."""
from common import *
from da_intervencao_aprof import TOPIC

MATERIAL = material(
    "da-intervencao-01", "DA", TOPIC, "resumo",
    "Intervenção do Estado na propriedade", "Direito Administrativo · Intervenção na propriedade",
    "administrativo_intervencao", "Administrativo_Intervencao_na_Propriedade_RESUMO.pdf",
    "Direito Administrativo  ·  Intervenção na propriedade",
    ["Intervenção na", "propriedade"], RES_SUB,
    RES_ITEMS("modalidades restritivas e desapropriação"),
    "Tópico do edital: Intervenção do Estado na propriedade — Direito Administrativo",
    "Base: Constituição Federal e Decreto-Lei 3.365/1941.", 30)

THEORY = [
    exam("O que a banca cobra", "Quadro das **modalidades**, **requisição**, **tombamento** e **desapropriação** (espécies e prazos)."),
    h2("1. Restritivas"),
    tb(["Modalidade", "Resumo"], [0.24, 0.76], [
        ("Limitação", "**Geral**, abstrata; em regra **sem** indenização"),
        ("Servidão", "Imóvel **específico**; **direito real**; indeniza se houver dano"),
        ("Requisição", "**Iminente perigo público**; bens e serviços; indenização **ulterior**, se dano; autoexecutória"),
        ("Ocupação temporária", "Uso transitório de imóvel vizinho a obra pública"),
        ("Tombamento", "Patrimônio cultural; provisório ou definitivo; **não** tira a propriedade; em regra sem indenização; qualquer ente"),
    ]),
    h2("2. Desapropriação"),
    tb(["Espécie", "Indenização"], [0.4, 0.6], [
        ("Comum (utilidade pública / interesse social)", "**Prévia, justa e em dinheiro**"),
        ("Urbana sancionatória (Município, art. 182)", "Títulos da dívida pública, **10 anos**"),
        ("Reforma agrária (União, art. 184)", "TDA, **20 anos**; benfeitorias úteis e necessárias em dinheiro"),
        ("Confisco (art. 243)", "**Nenhuma** (psicotrópicos ilegais, trabalho escravo)"),
    ]),
    bl("Legislar: **União** (art. 22, II).",
       "Caducidade: **5 anos** (utilidade pública); **2 anos** (interesse social).",
       "Contestação: só **vício processual** e **preço**.",
       "Imissão provisória: **urgência + depósito**; requerer em **120 dias**.",
       "Bens públicos: ente **maior** desapropria do **menor**, com autorização legislativa.",
       "Indireta: apossamento sem processo → só indenização.",
       "Tredestinação **lícita** (outra finalidade pública) × **ilícita** (gera retrocessão)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Limitação: **geral**; servidão: **específica** e direito real.",
       "Requisição: **perigo iminente**, indenização **depois**.",
       "Tombamento **não** desapropria.",
       "Regra: **prévia, justa e em dinheiro**.",
       "Reforma agrária: **União**, TDA **20 anos**.",
       "Urbana: **Município**, títulos **10 anos**.",
       "Psicotrópicos e trabalho escravo: **sem** indenização.",
       "Caducidade: **5** e **2** anos."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INTERVENÇÃO NA PROPRIEDADE",
    "rootSub": "restritiva e supressiva",
    "left": [
        {"label": "Limitação", "items": ["Geral e abstrata", "Sem indenização", "Recuo, gabarito"]},
        {"label": "Servidão", "items": ["Imóvel específico", "Direito real", "Indeniza se houver dano"]},
        {"label": "Requisição", "items": ["Iminente perigo público", "Indenização ulterior", "Autoexecutória"]},
        {"label": "Tombamento", "items": ["Patrimônio cultural", "Provisório ou definitivo", "Qualquer ente"]},
    ],
    "right": [
        {"label": "Desapropriação comum", "items": ["Utilidade pública", "Interesse social", "Prévia, justa, em dinheiro"]},
        {"label": "Sancionatórias", "items": ["Urbana: Município, 10 anos", "Rural: União, 20 anos", "Confisco: sem indenização"]},
        {"label": "Procedimento", "items": ["Caducidade: 5 e 2 anos", "Imissão: urgência e depósito", "Contestação: preço"]},
        {"label": "Especiais", "items": ["Desapropriação indireta", "Tredestinação", "Retrocessão"]},
    ],
}

QUIZ = quiz([
    ("C", "A requisição administrativa pressupõe iminente perigo público e gera indenização ulterior, se houver dano.", "Art. 5º, XXV."),
    ("E", "A limitação administrativa incide sobre imóvel determinado e constitui direito real.", "Essa é a servidão."),
    ("C", "O tombamento não transfere a propriedade do bem.", "Impõe restrições."),
    ("E", "A desapropriação para reforma agrária é de competência dos municípios.", "É da União (art. 184)."),
    ("C", "A expropriação de terras com culturas ilegais de psicotrópicos ocorre sem indenização.", "Art. 243."),
    ("E", "A declaração de utilidade pública caduca em dois anos.", "Em cinco anos; dois anos é o prazo do interesse social."),
    ("C", "Na ação de desapropriação, a contestação limita-se a vício do processo e ao preço.", "DL 3.365/1941, art. 20."),
    ("E", "Os estados podem desapropriar bens da União mediante autorização legislativa.", "Só o ente maior desapropria bens do menor."),
    ("C", "Compete privativamente à União legislar sobre desapropriação.", "Art. 22, II."),
    ("E", "A desapropriação urbanística sancionatória é indenizada em dinheiro e de forma prévia.", "Em títulos da dívida pública, resgatáveis em até dez anos."),
], 10)

SOURCES = ["Constituição Federal, arts. 5º, 22, 182, 184, 185 e 243; Decreto-Lei 3.365/1941; Lei 4.132/1962; Decreto-Lei 25/1937.", SRC_R]
