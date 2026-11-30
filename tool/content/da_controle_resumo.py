# -- coding: utf-8 --
"""Direito Administrativo · Controle da Administração Pública — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-controle-01", "DA", "DA-09", "resumo",
    "Controle da Administração Pública", "Direito Administrativo · Controle",
    "administrativo_controle", "Administrativo_Controle_da_Administracao_RESUMO.pdf",
    "Direito Administrativo  ·  Controle da Administração",
    ["Controle da", "Administração"], RES_SUB,
    RES_ITEMS("classificação, recursos, CPI, Tribunal de Contas e Judiciário"),
    "Tópico do edital: Controle da Administração — Direito Administrativo",
    "Base: Constituição Federal (arts. 49, 58, 70 a 75), Lei 9.784/1999 e STF.", 35)

THEORY = [
    exam("O que a banca cobra", "**Classificação**, **recurso administrativo**, **CPI**, **art. 71 (TCU)** e limites do **Judiciário**."),
    h2("1. Classificação"),
    bl("**Interno** (mesmo Poder) × **externo** (outro Poder) × **popular**.",
       "**Prévio**, **concomitante**, **posterior**.",
       "**Legalidade** (todos) × **mérito** (a própria Administração).",
       "**Tutela**: direta sobre indireta, finalística, **sem hierarquia**."),
    h2("2. Recurso administrativo (Lei 9.784/1999)"),
    tb(["Regra", "Número"], [0.5, 0.5], [
        ("Prazo para recorrer", "**10 dias**"),
        ("Reconsideração pela autoridade", "**5 dias**"),
        ("Decisão", "**30 dias**, prorrogáveis"),
        ("Instâncias", "Até **3**"),
        ("Caução", "**Não** (SV 21)"),
        ("Efeito suspensivo", "Em regra, **não**"),
    ]),
    h2("3. Legislativo e Tribunal de Contas"),
    bl("Congresso **susta** atos normativos do **Executivo** que exorbitem (art. 49, V).",
       "**CPI**: 1/3, fato determinado, prazo certo; quebra sigilos; **sem** interceptação, busca domiciliar ou prisão.",
       "**TCU**: **aprecia** contas do Presidente (parecer em 60 dias; Congresso **julga**); **julga** contas dos administradores; **registra** "
       "admissões e aposentadorias; aplica multa; **susta atos** (contratos: Congresso, depois TCU em 90 dias).",
       "Débito ou multa do TCU = **título executivo**.",
       "SV 3: sem contraditório na **concessão inicial** de aposentadoria; TCU tem **5 anos** para registrar."),
    h2("4. Judiciário"),
    bl("Inafastabilidade: sem esgotar a via administrativa, em regra.",
       "**Anula** (legalidade, motivos, proporcionalidade); **não revoga** atos de outro Poder.",
       "MS: **120 dias**; ação popular: **cidadão**; ACP; improbidade."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Externo = **um Poder sobre outro**.",
       "Recurso: **10 dias**, sem caução, até **3 instâncias**.",
       "TCU **aprecia** as contas do Presidente; Congresso **julga**.",
       "TCU **susta ato**; **contrato**, o Congresso.",
       "CPI **não** intercepta nem prende.",
       "Judiciário **não revoga**.",
       "MS: **120 dias**.",
       "Qualquer cidadão denuncia ao TCU."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONTROLE",
    "rootSub": "da Administração Pública",
    "left": [
        {"label": "Classificação", "items": ["Interno e externo", "Prévio e posterior", "Legalidade e mérito"]},
        {"label": "Administrativo", "items": ["Autotutela", "Hierarquia", "Tutela: sem hierarquia"]},
        {"label": "Recurso", "items": ["Dez dias", "Até três instâncias", "Sem caução"]},
        {"label": "Legislativo", "items": ["Susta atos normativos", "CPI: fato determinado", "CPI sem interceptação"]},
    ],
    "right": [
        {"label": "TCU: contas", "items": ["Presidente: parecer", "Congresso julga", "Administradores: TCU julga"]},
        {"label": "TCU: atos", "items": ["Registro de aposentadoria", "Susta atos", "Contratos: Congresso"]},
        {"label": "Judiciário", "items": ["Anula, não revoga", "Legalidade e proporcionalidade", "Inafastabilidade"]},
        {"label": "Ações", "items": ["Mandado de segurança", "Ação popular", "Ação civil pública"]},
    ],
}

QUIZ = quiz([
    ("C", "O controle exercido pelo Tribunal de Contas sobre os atos do Executivo é controle externo.", "Auxilia o Legislativo."),
    ("E", "O prazo para interposição de recurso administrativo, segundo a Lei 9.784/1999, é de quinze dias.", "É de dez dias."),
    ("C", "O recurso administrativo independe de caução.", "Lei 9.784/1999 e SV 21."),
    ("E", "O TCU julga as contas anuais do presidente da República.", "Aprecia mediante parecer; o Congresso julga."),
    ("C", "Compete ao TCU sustar a execução de ato impugnado, se não atendida sua determinação.", "Art. 71, X."),
    ("E", "As CPIs podem decretar a prisão preventiva de investigados.", "Reserva de jurisdição."),
    ("C", "O Judiciário pode anular ato discricionário desproporcional.", "Controle de legalidade em sentido amplo."),
    ("E", "O controle de mérito dos atos administrativos é exercido, em regra, pelo Poder Judiciário.", "É da própria Administração."),
    ("C", "As decisões do Tribunal de Contas que imputem débito têm eficácia de título executivo.", "Art. 71, § 3º."),
    ("E", "Entre a União e suas autarquias há controle hierárquico.", "Há tutela, sem hierarquia."),
], 10)

SOURCES = ["Constituição Federal, arts. 49, 58 e 70 a 75; Lei 9.784/1999, arts. 56 a 65; STF, SV 3 e SV 21.", SRC_R]
