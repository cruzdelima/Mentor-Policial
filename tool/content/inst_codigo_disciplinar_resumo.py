# -- coding: utf-8 --
"""Legislação Institucional · Código Disciplinar dos Militares de PE e Decreto 50.014/2020 — RESUMO (revisão)."""
from common import *
from inst_codigo_disciplinar_aprof import TOPIC

MATERIAL = material(
    "inst-codigo-disciplinar-01", "INST", TOPIC, "resumo",
    "Código Disciplinar dos Militares de PE (Lei 11.817/2000)",
    "Legislação Institucional · Militares de Pernambuco",
    "institucional_codigo_disciplinar", "Institucional_Codigo_Disciplinar_PE_RESUMO.pdf",
    "Legislação Institucional  ·  Lei 11.817/2000",
    ["Código Disciplinar", "dos Militares de PE"], RES_SUB,
    RES_ITEMS("penas, comportamento, recursos e o Decreto 50.014"),
    "Tópico do edital: Código Disciplinar dos Militares de PE (Lei 11.817/2000) e Decreto 50.014/2020",
    "Base: Lei estadual 11.817/2000 e Decreto estadual 50.014/2020.", 30)

THEORY = [
    exam("O que a banca cobra", "Sujeição, competência, **penas**, **comportamento**, **recursos** e o **Decreto 50.014**."),
    h2("1. Regras gerais e transgressão"),
    bl("Sujeitos: ativa, **reserva remunerada** e **reformados**; competência ligada ao **cargo ou função**.",
       "Transgressão: viola ética, valores ou deveres e **não é crime nem contravenção**; momento da **ação ou omissão**.",
       "Tentativa: pena mínima ou alternativa; impossível (meio ineficaz ou objeto impróprio) não se pune.",
       "Justificação (sem pena): ação meritória, excludentes, caso fortuito ou força maior, ordem sem esclarecimento ou sem meios.",
       "Classificação: **leve, média, grave**.",
       "Prazos da apuração: ratificar comunicação verbal em **2 dias úteis**; notificar e defender em **5 + 5 dias úteis**; decidir em **5**."),
    h2("2. Penas e comportamento"),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("Penas", "Repreensão, detenção, prisão, licenciamento e exclusão **a bem da disciplina**"),
        ("Limite", "Detenção e prisão: até **30 dias**"),
        ("Medidas administrativas", "Matrícula, afastamento, movimentação, folga, dias faltados"),
        ("Substituir (leve)", "Sem reincidência específica e comportamento ao menos **bom**"),
        ("Somar (média ou grave)", "Reincidente específico e comportamento ao menos **insuficiente**"),
        ("Anulação", "A qualquer tempo (autoridades maiores) ou em **60 dias**"),
        ("Ingresso da praça", "Comportamento **bom**"),
        ("Excepcional / ótimo", "**6 anos** sem pena / **4 anos** com até uma detenção"),
        ("Bom / insuficiente / mau", "2 anos / 2 anos / 1 ano, conforme o número de penas"),
        ("Conversão", "**Duas detenções = uma prisão**"),
    ]),
    h2("3. Recursos e Decreto 50.014/2020"),
    bl("**Reconsideração**: à própria autoridade, **2 dias úteis**. **Queixa**: ao superior dela, **5 dias úteis**, depois da reconsideração.",
       "**Representação**: autoridade em favor de subordinado. **Revisão**: à Comissão Recursal, **5 dias úteis**.",
       "Todos com **efeito suspensivo**; tramitação em até **15 dias**.",
       "Cancelamento: **6 anos** (prisão) ou **4 anos** (detenção). Dispensa total: até **8 dias** por vez e **16** por ano.",
       "Decreto 50.014: detenção e prisão **sem privação de liberdade**, mas com **todos os efeitos secundários** (comportamento, registro, "
       "prazo recursal); rol **exemplificativo**; sanção cumprida com a **publicação** após os recursos.",
       "Em 2022, o STF julgou inconstitucional a Lei 13.967/2019 (ADI 6.595); na prova, vale o texto do Decreto."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Ativa, reserva e reformados.",
       "Competência: **cargo**, não grau.",
       "Cinco penas; máximo de **30 dias**.",
       "Praça entra no **bom**.",
       "Excepcional: **6 anos** sem pena.",
       "Duas detenções = **uma prisão**.",
       "Reconsideração **2**; queixa **5**.",
       "Decreto: sem privar a liberdade."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 11.817/2000",
    "rootSub": "Código Disciplinar dos Militares de PE",
    "left": [
        {"label": "Sujeição", "items": ["Ativa e reserva", "Reformados", "Juiz militar: lei própria"]},
        {"label": "Competência", "items": ["Cargo ou função", "Governador e SDS", "Comandantes de OME"]},
        {"label": "Transgressão", "items": ["Não é crime", "Leve, média, grave", "Justificação sem pena"]},
        {"label": "Penas", "items": ["Repreensão a exclusão", "Máximo de 30 dias", "Medidas administrativas"]},
    ],
    "right": [
        {"label": "Comportamento", "items": ["Ingresso no bom", "Excepcional: 6 anos", "Duas detenções, uma prisão"]},
        {"label": "Recursos", "items": ["Reconsideração: 2 dias", "Queixa: 5 dias", "Efeito suspensivo"]},
        {"label": "Cancelamento", "items": ["Prisão: 6 anos", "Detenção: 4 anos", "Excepcional pelo Comandante"]},
        {"label": "Decreto 50.014", "items": ["Sem privar a liberdade", "Efeitos secundários", "Rol exemplificativo"]},
    ],
}

QUIZ = quiz([
    ("C", "Os militares da reserva remunerada e os reformados também estão sujeitos ao Código Disciplinar.", "Art. 8º."),
    ("E", "A transgressão disciplinar pode coincidir com a tipificação de crime militar.", "Transgressão é conduta que não constitua crime ou contravenção (art. 13)."),
    ("C", "O exercício regular de direito é causa de justificação da transgressão.", "Art. 23, II."),
    ("E", "A repreensão não figura entre as penas disciplinares do Código.", "É a primeira pena do art. 28."),
    ("C", "Duas detenções equivalem a uma prisão para efeito de classificação do comportamento.", "Art. 49."),
    ("E", "A praça incluída na corporação ingressa no comportamento insuficiente.", "Ingressa no bom (art. 45, § 2º)."),
    ("C", "O pedido de reconsideração de ato deve ser interposto em dois dias úteis.", "Art. 52."),
    ("E", "Os recursos disciplinares não têm efeito suspensivo.", "Suspendem o início do cumprimento até a decisão final (art. 51)."),
    ("C", "Pelo Decreto 50.014/2020, as penas de detenção e prisão produzem efeitos secundários, como o registro nos assentamentos, mas não privam a liberdade.", "Arts. 2º e 3º."),
    ("E", "Pelo Decreto 50.014/2020, a sanção aplicada impede o militar de cumprir atos de serviço.", "Não impede (art. 8º)."),
], 10)

SOURCES = ["Lei estadual 11.817/2000 (PE) e Decreto estadual 50.014/2020 (PE); STF, ADI 6.595.", SRC_R]
