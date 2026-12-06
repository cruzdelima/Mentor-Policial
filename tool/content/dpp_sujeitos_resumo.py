# -- coding: utf-8 --
"""Direito Processual Penal · Sujeitos do processo e comunicação dos atos — RESUMO (revisão)."""
from common import *
from dpp_sujeitos_aprof import TOPIC

MATERIAL = material(
    "dpp-sujeitos-01", "DPP", TOPIC, "resumo",
    "Sujeitos do processo e comunicação dos atos", "Direito Processual Penal · Sujeitos e comunicação dos atos",
    "dpp_sujeitos", "DPP_Sujeitos_Comunicacao_Atos_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 251 a 372",
    ["Sujeitos do processo e", "comunicação dos atos"], RES_SUB,
    RES_ITEMS("juiz, MP, defensor, assistente, citação e intimações"),
    "Tópico do edital: Sujeitos do processo e comunicação dos atos — Direito Processual Penal",
    "Base: CPP, arts. 251 a 372; súmulas.", 20)

THEORY = [
    exam("O que a banca cobra", "**Impedimento x suspeição**, **assistente**, **art. 366** e **Súmula 710**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Impedimento (252)", "Fatos do **processo**: atuou como MP, delegado, perito, **testemunha**; parente até 3º grau"),
        ("Suspeição (254)", "Vínculo com as **partes**: amigo íntimo, inimigo, credor, conselheiro"),
        ("Súmula 234 STJ", "MP da investigação **pode** denunciar"),
        ("Defesa técnica", "Obrigatória (art. 261); falta = nulidade absoluta; deficiência = só com prejuízo"),
        ("Abandono", "Só com justo motivo; **infração disciplinar** (Lei 14.752/2023)"),
        ("Assistente", "Ação **pública**; ofendido ou CADI; até o trânsito; corréu **não**"),
        ("Admissão", "Decisão **irrecorrível** (art. 273)"),
        ("Apelação supletiva", "Não habilitado: **15 dias** após o fim do prazo do MP"),
        ("Citação", "Pessoal (regra); preso: **pessoal**; militar: via **chefe**; edital: **15 dias**"),
        ("Hora certa", "Réu que **se oculta**; revel: defensor dativo"),
        ("Art. 366", "Edital + sem comparecer + sem advogado: suspende processo **e** prescrição"),
        ("Prazos", "Da **intimação** (Súmula 710); contínuos; exclui o dia do começo"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Juiz-testemunha: **impedido**.",
       "Amigo íntimo: **suspeito**.",
       "MP investigou? **Pode** denunciar.",
       "Sem defensor: **nulidade absoluta**.",
       "Assistente: só **ação pública**.",
       "Preso: citação **pessoal**.",
       "Edital sem resposta: **tudo suspenso**.",
       "Prazo: da **intimação**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SUJEITOS E ATOS",
    "rootSub": "CPP, arts. 251 a 372",
    "left": [
        {"label": "Juiz", "items": ["Impedimento: 252", "Suspeição: 254", "Até o 3º grau"]},
        {"label": "MP", "items": ["Ação pública", "Fiscal da lei", "Súmula 234 STJ"]},
        {"label": "Defesa", "items": ["Sempre obrigatória", "Súmula 523 STF", "Sem procuração"]},
        {"label": "Assistente", "items": ["Ofendido ou CADI", "Até o trânsito", "Sem recurso"]},
    ],
    "right": [
        {"label": "Citação", "items": ["Mandado: regra", "Preso: pessoal", "Militar: chefe"]},
        {"label": "Hora certa", "items": ["Réu se oculta", "Defensor dativo", "Constitucional"]},
        {"label": "Edital", "items": ["Prazo de 15 dias", "Art. 366", "Súmula 415 STJ"]},
        {"label": "Intimação", "items": ["MP: pessoal", "Advogado: diário", "Súmula 710 STF"]},
    ],
}

QUIZ = quiz([
    ("C", "Está impedido o juiz que tiver funcionado no processo como autoridade policial.", "Art. 252, I."),
    ("E", "O juiz credor de uma das partes está impedido de atuar no processo.", "É hipótese de suspeição (art. 254, V)."),
    ("C", "A participação do membro do MP na investigação não o torna impedido para oferecer a denúncia.", "Súmula 234 do STJ."),
    ("E", "O assistente de acusação pode intervir na ação penal privada.", "Só na pública (art. 268)."),
    ("C", "O réu preso será citado pessoalmente.", "Art. 360."),
    ("E", "A citação com hora certa é cabível quando o réu não é encontrado em local sabido.", "Cabe quando ele se oculta; não encontrado, edital (arts. 361 e 362)."),
    ("C", "Citado por edital, o réu que não comparece nem constitui advogado tem o processo e a prescrição suspensos.", "Art. 366."),
    ("E", "A intimação do Ministério Público é feita por publicação no diário oficial.", "É pessoal (art. 370, § 4º)."),
    ("C", "No processo penal, os prazos contam-se da data da intimação, e não da juntada do mandado.", "Súmula 710 do STF."),
    ("E", "Cabe recurso em sentido estrito da decisão que não admite o assistente de acusação.", "Não cabe recurso (art. 273)."),
], 10)

SOURCES = ["CPP, arts. 251 a 372; súmulas do STF e do STJ.", SRC_R]
