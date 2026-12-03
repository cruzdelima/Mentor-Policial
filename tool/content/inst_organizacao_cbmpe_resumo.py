# -- coding: utf-8 --
"""Legislação Institucional · Organização Básica do CBMPE (Lei 15.187/2013) — RESUMO (revisão)."""
from common import *
from inst_organizacao_cbmpe_aprof import TOPIC

MATERIAL = material(
    "inst-organizacao-cbmpe-01", "INST", TOPIC, "resumo",
    "Organização Básica do CBMPE (Lei 15.187/2013)", "Legislação Institucional · CBMPE",
    "institucional_organizacao_cbmpe", "Institucional_Organizacao_CBMPE_RESUMO.pdf",
    "Legislação Institucional  ·  Lei 15.187/2013",
    ["Organização Básica", "do CBMPE"], RES_SUB,
    RES_ITEMS("órgãos, subordinação, Comandante Geral e substituições"),
    "Tópico do edital: Organização Básica do CBMPE (Lei 15.187/2013) — Legislação Institucional",
    "Base: Lei estadual 15.187/2013 (PE).", 25)

THEORY = [
    exam("O que a banca cobra", "Qual órgão faz o quê, a quem se subordina, regras do **Comandante Geral** e **substituições**."),
    h2("1. Base e direção"),
    bl("CBMPE: permanente, força auxiliar e reserva do Exército, hierarquia e disciplina; integra a **Secretaria de Defesa Social**.",
       "Estrutura: **direção** (comando e administração), **apoio** (atividades-meio), **execução** (atividades-fim).",
       "Comando Geral: **Comandante Geral**, **Subcomandante Geral** e **CPE**.",
       "Comandante Geral: nomeado pelo **Governador**; QOC, ativa, último posto; se não for o mais antigo, tem precedência sobre os coronéis.",
       "Subcomandante: nomeado pelo Governador **por indicação do Comandante**; substituto imediato.",
       "CPE: presidido pelo Comandante; membros: Subcomandante e diretores; secretaria: **GCG**; convocados **não decidem**."),
    tb(["Órgão", "Área ou função"], [0.3, 0.7], [
        ("DGP / DLog / DF / DPlaG", "Pessoal e ensino / logística e frota / finanças / planejamento, convênios e tributos"),
        ("DIM + COM", "Recife e RMR; à DIM ligam-se também **CCO** e **CRD**"),
        ("DIEsp + COEsp", "Todo o Estado, **atividades técnicas** (CAT)"),
        ("Dinter/1 + COInter/1", "Zona da Mata e Agreste: 1º, 2º, 6º e 7º GB"),
        ("Dinter/2 + COInter/2", "Sertão: 3º, 4º e 5º GB"),
    ]),
    h2("2. Apoio e execução"),
    bl("Apoio ao **Comando Geral**: GCG, AJ, CCS, CTIC, **CPO** (oficiais) e **CI** (inteligência).",
       "Apoio ao **Subcomando**: GSG, Ajudância Geral, **CJD** (disciplina e IPM), **CPP** (praças) e CCI (controladoria).",
       "Apoio ao pessoal: CEMet II, CPPA, CEFD, CAS. Logística: CMan, CInt, CEAO.",
       "Execução: UOp (GB, com Seções e Destacamentos), CAT, **CCO** (pedidos de socorro) e **CRD** (desastres e defesa civil)."),
    h2("3. Atribuições e substituições"),
    bl("Subcomandante assume **interinamente**: impedimento **acima de 30 dias**, afastamento do país, impedimento definitivo.",
       "Diretores: relatório **anual** ao Subcomandante; comandantes de execução: relatório **mensal** ao escalão superior.",
       "Efetivo: lei proposta pelo Governador, após aprovação do **Estado-Maior do Exército**; QOD aprovados por **decreto**.",
       "Substituições: Comandante pelo **Subcomandante**; Subcomandante pelo oficial de **maior grau**; comandantes de UOp e de ensino pelo "
       "**subcomandante da OME**; empate, o **mais antigo**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("CBMPE integra a **SDS**.",
       "Comandante: **QOC**, último posto.",
       "Subcomandante: indicado pelo Comandante.",
       "CPE: secretaria do **GCG**.",
       "CPO no Comando; CPP no Subcomando.",
       "DIM: RMR, com CCO e CRD.",
       "Interino: mais de **30 dias**.",
       "Efetivo passa pelo **EME**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 15.187/2013",
    "rootSub": "Organização Básica do CBMPE",
    "left": [
        {"label": "Natureza", "items": ["Força auxiliar do Exército", "Integra a SDS", "Hierarquia e disciplina"]},
        {"label": "Comando Geral", "items": ["Comandante: QOC", "Subcomandante indicado", "CPE colegiado"]},
        {"label": "Diretorias", "items": ["DGP, DLog, DF, DPlaG", "DIM e DIEsp", "Dinter 1 e 2"]},
        {"label": "Comandos", "items": ["COM: Recife e RMR", "COEsp: atividades técnicas", "COInter 1 e 2"]},
    ],
    "right": [
        {"label": "Apoio ao Comando", "items": ["GCG e Assessoria Jurídica", "CPO: oficiais", "Centro de Inteligência"]},
        {"label": "Apoio ao Subcomando", "items": ["Ajudância Geral", "CJD: disciplina", "CPP: praças"]},
        {"label": "Execução", "items": ["Grupamentos e Seções", "CCO e CRD", "Cinco CAT"]},
        {"label": "Substituições", "items": ["Subcomandante substitui", "Maior grau e antiguidade", "Mesmo quadro"]},
    ],
}

QUIZ = quiz([
    ("C", "O CBMPE é corporação integrante da Secretaria de Defesa Social.", "Art. 3º."),
    ("E", "O Subcomandante Geral é escolhido livremente pelo Governador, sem participação do Comandante Geral.", "É nomeado por indicação do Comandante Geral (art. 11)."),
    ("C", "O Conselho de Políticas e Estratégias é órgão colegiado presidido pelo Comandante Geral.", "Art. 13."),
    ("E", "A Comissão de Promoção de Oficiais é órgão de apoio ao Subcomando Geral.", "É órgão de apoio ao Comando Geral (art. 42, V)."),
    ("C", "O Centro de Controle Operacional recebe e encaminha as solicitações de socorro.", "Art. 85."),
    ("E", "Os Centros de Atividades Técnicas são subordinados ao Comando Operacional Metropolitano.", "Subordinam-se ao COEsp (art. 35)."),
    ("C", "Os 3º, 4º e 5º Grupamentos de Bombeiros subordinam-se ao Comando Operacional do Interior/2.", "Art. 39."),
    ("E", "O Subcomandante Geral assume interinamente o Comando Geral em qualquer impedimento do Comandante, por menor que seja.", "Nos impedimentos eventuais responde pelo expediente; a interinidade exige mais de 30 dias, afastamento do país ou impedimento definitivo (art. 93)."),
    ("C", "Os comandantes de Unidades Operacionais são substituídos temporariamente pelo subcomandante da OME.", "Art. 102, V."),
    ("E", "Os Quadros de Organização e Distribuição são aprovados por lei estadual.", "São aprovados por decreto do Executivo (art. 100)."),
], 10)

SOURCES = ["Lei estadual 15.187/2013 (PE).", SRC_R]
