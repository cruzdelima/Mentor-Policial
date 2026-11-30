# -- coding: utf-8 --
"""Direito Administrativo · Estatuto dos Servidores Públicos de PE (Lei 6.123/1968) — RESUMO (revisão)."""
from common import *
from da_servidores_pe_aprof import TOPIC

MATERIAL = material(
    "da-servidores-pe-01", "DA", TOPIC, "resumo",
    "Estatuto dos Servidores Públicos de Pernambuco (Lei 6.123/1968)", "Direito Administrativo · Legislação de Pernambuco",
    "administrativo_servidores_pe", "Administrativo_Servidores_PE_RESUMO.pdf",
    "Direito Administrativo  ·  Lei 6.123/1968",
    ["Estatuto dos Servidores", "de Pernambuco"], RES_SUB,
    RES_ITEMS("provimento, prazos, licenças, penas e processo disciplinar"),
    "Tópico do edital: Estatuto dos Servidores Públicos de Pernambuco (Lei 6.123/1968) — Direito Administrativo",
    "Base: Lei estadual 6.123/1968 e alterações posteriores.", 30)

THEORY = [
    exam("O que a banca cobra", "Formas de **provimento**, prazos de **posse e exercício**, **licenças**, **penas**, **competência** e **prescrição**."),
    h2("1. Provimento e vacância"),
    tb(["Instituto", "Regra"], [0.32, 0.68], [
        ("Formas de provimento", "Nomeação, promoção, reintegração, aproveitamento, reversão e **transferência** (= readaptação)"),
        ("Posse", "Completa a investidura; **30 dias**, até **180** por justa causa; **não há** na promoção e na reintegração"),
        ("Exercício", "**30 dias** da posse, prorrogáveis por **30**; sem exercício, **perde o cargo**"),
        ("Estágio probatório", "**3 anos**: idoneidade, assiduidade, disciplina, eficiência; defesa em **10 dias**"),
        ("Promoção", "Alterna merecimento e antiguidade; vedada em **estágio** e em **disponibilidade**"),
        ("Reintegração", "Demitido ou exonerado **ilegalmente**; ocupante sai **sem indenização**"),
        ("Aproveitamento", "Obrigatório; não tomar posse **cassa** a disponibilidade"),
        ("Reversão", "Aposentado volta; prioridade sobre **novas nomeações**"),
        ("Exoneração de ofício", "Comissão, estágio reprovado, abandono com pretensão **prescrita**"),
    ]),
    h2("2. Direitos"),
    bl("Férias: **30 dias**, após o 1º ano; acumulação até **2** períodos por necessidade.",
       "Licença-prêmio: **6 meses** por **decênio**, em parcelas de no mínimo 1 mês.",
       "Saúde: até **24 meses**; família: integral **3 meses**, metade até 1 ano, sem vencimento até 24 meses.",
       "Maternidade **180 dias**; paternidade **15 dias**; interesse particular: efetivo fora do estágio, sem remuneração, até **4 anos**.",
       "Petição: decide em **30**; reconsideração em **30** (não se renova); recurso em **30**; silêncio de **45 dias** = indeferimento.",
       "Decadência para pleitear: **5 anos** (perda do cargo, vencimentos, cassação) e **120 dias** (demais)."),
    h2("3. Regime disciplinar"),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Penas", "Repreensão, **multa**, suspensão, **destituição de função**, demissão, cassação; e advertência verbal"),
        ("Suspensão", "Até **30 dias**; conversível em **multa** de 50% por dia"),
        ("Abandono", "Mais de **30 dias consecutivos**; inassiduidade: **60 faltas em 12 meses**"),
        ("A bem do serviço público", "Impede novo concurso estadual"),
        ("Competência", "Governador: privativa para demissão e cassação; diretor: até suspensão de **8 dias**"),
        ("Prescrição", "**1** ano (repreensão), **2** (suspensão), **5** (demais)"),
        ("Suspensão preventiva", "Até **30 dias**, prorrogável até **90**"),
        ("Sindicância", "**2** servidores, **20 dias úteis**; até suspensão de 15 dias"),
        ("Inquérito", "**3** servidores, **60 dias úteis** + igual prazo; defesa em **10 dias úteis**"),
    ]),
    nt("Acumulação ilegal: com **boa-fé**, o servidor opta; com **má-fé**, perde **todos** os cargos."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Transferência = **readaptação**.",
       "Sem posse: promoção e reintegração.",
       "Posse **30**, exercício **30 + 30**.",
       "Estágio: **3 anos**.",
       "Licença-prêmio: **6 meses/decênio**.",
       "Seis penas, com **multa**.",
       "Demissão: só o **Governador**.",
       "Prescrição: **1, 2 e 5** anos."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 6.123/1968",
    "rootSub": "Estatuto dos Servidores de PE",
    "left": [
        {"label": "Provimento", "items": ["Seis formas", "Transferência readapta", "Concurso e classificação"]},
        {"label": "Posse e exercício", "items": ["Posse em 30 dias", "Exercício 30 mais 30", "Sem exercício: perde"]},
        {"label": "Estágio", "items": ["Três anos", "Quatro requisitos", "Defesa em 10 dias"]},
        {"label": "Licenças", "items": ["Prêmio: 6 meses", "Maternidade: 180 dias", "Interesse particular"]},
    ],
    "right": [
        {"label": "Penas", "items": ["Repreensão e multa", "Suspensão até 30 dias", "Demissão e cassação"]},
        {"label": "Competência", "items": ["Governador demite", "Secretários: demais", "Diretor: até 8 dias"]},
        {"label": "Prescrição", "items": ["Repreensão: 1 ano", "Suspensão: 2 anos", "Demissão: 5 anos"]},
        {"label": "Processo", "items": ["Sindicância: 2 membros", "Inquérito: 3 membros", "Revisão a qualquer tempo"]},
    ],
}

QUIZ = quiz([
    ("C", "Pelo Estatuto de PE, não há posse nos casos de promoção e de reintegração.", "Art. 22, parágrafo único."),
    ("E", "O estágio probatório previsto no Estatuto é de dois anos de efetivo exercício.", "É de três anos (art. 43)."),
    ("C", "Na Lei 6.123/1968, a transferência é a forma de provimento destinada à readaptação do servidor.", "Art. 76."),
    ("E", "A licença-prêmio é de seis meses a cada cinco anos de serviço efetivo.", "A cada decênio (art. 112)."),
    ("C", "A pena de suspensão pode ser convertida em multa de cinquenta por cento por dia de vencimento, permanecendo o servidor em serviço.", "Art. 202, parágrafo único."),
    ("E", "Os diretores de repartição podem aplicar a pena de demissão.", "Só repreensão e suspensão até oito dias; demissão é privativa do Governador (art. 208)."),
    ("C", "As faltas sujeitas à pena de repreensão prescrevem em um ano.", "Art. 209, I."),
    ("E", "Considera-se tacitamente deferido o requerimento não decidido em quarenta e cinco dias.", "É considerado tacitamente indeferido (art. 186)."),
    ("C", "O inquérito administrativo é conduzido por comissão de três servidores designada pela autoridade competente.", "Art. 219."),
    ("E", "O servidor indiciado em inquérito pode ser exonerado a pedido a qualquer tempo, independentemente do resultado.", "Só se reconhecida a sua inocência (art. 239)."),
], 10)

SOURCES = ["Lei estadual 6.123/1968 (PE) e alterações posteriores; LC estadual 91/2007.", SRC_R]
