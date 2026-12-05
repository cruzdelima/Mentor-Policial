# -- coding: utf-8 --
"""Direito Processual Penal · Busca e apreensão — RESUMO (revisão)."""
from common import *
from dpp_busca_aprof import TOPIC

MATERIAL = material(
    "dpp-busca-01", "DPP", TOPIC, "resumo",
    "Busca e apreensão", "Direito Processual Penal · Provas",
    "dpp_busca_apreensao", "DPP_Busca_Apreensao_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 240 a 250",
    ["Busca e", "apreensão"], RES_SUB,
    RES_ITEMS("domiciliar, pessoal, Tema 280 e consentimento"),
    "Tópico do edital: Busca e apreensão — Direito Processual Penal",
    "Base: CF, art. 5º, XI; CPP, arts. 240 a 250; STF e STJ.", 20)

THEORY = [
    exam("O que a banca cobra", "**Mandado e horário**, **ingresso sem mandado**, **fundada suspeita** e **formalidades**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Domiciliar**", "Fundadas razões; mandado só do juiz; durante o dia (abuso: após 21 h ou antes das 5 h)"),
        ("**Sem mandado**", "Flagrante, desastre, socorro: qualquer hora; consentimento"),
        ("**Tema 280**", "Fundadas razões de flagrante, justificadas a posteriori"),
        ("**Não bastam**", "Denúncia anônima isolada, fuga, nervosismo, local de tráfico"),
        ("**Consentimento**", "Livre; prova pelo Estado; registro audiovisual (HC 598.051)"),
        ("**Pessoal**", "Sem mandado: prisão, fundada suspeita objetiva, curso de busca domiciliar"),
        ("**Proibido**", "Perfilamento racial (HC 208.240); revista vexatória"),
        ("**Mulher**", "Por mulher, se não retardar"),
        ("**Veículo**", "Equipara-se à pessoal; moradia: regra do domicílio"),
        ("**Execução**", "Ler o mandado; arrombar se desobedecer; auto com 2 testemunhas"),
        ("**Advogado**", "Escritório: juiz + mandado específico + OAB; documento do defensor só se corpo de delito"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Mandado: **só juiz**.",
       "Com mandado: **de dia**.",
       "Flagrante: **qualquer hora**.",
       "Tema 280: **fundadas razões**.",
       "Consentimento: **Estado prova**.",
       "Pessoal: **sem mandado**.",
       "Suspeita: **objetiva**.",
       "Mulher revista **mulher**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "BUSCA E APREENSÃO",
    "rootSub": "CPP, arts. 240 a 250",
    "left": [
        {"label": "Domiciliar", "items": ["Fundadas razões", "Mandado do juiz", "Durante o dia"]},
        {"label": "Sem mandado", "items": ["Flagrante", "Desastre", "Socorro"]},
        {"label": "Jurisprudência", "items": ["Tema 280", "HC 598.051", "Anônima não basta"]},
        {"label": "Execução", "items": ["Ler o mandado", "Arrombamento", "Auto e testemunhas"]},
    ],
    "right": [
        {"label": "Pessoal", "items": ["Sem mandado", "Fundada suspeita", "Objetiva"]},
        {"label": "Limites", "items": ["Sem perfil racial", "Sem vexame", "Mulher por mulher"]},
        {"label": "Veículo", "items": ["Como pessoal", "Moradia: casa", "Trailer"]},
        {"label": "Especiais", "items": ["Escritório: OAB", "Defensor", "Outra jurisdição"]},
    ],
}

QUIZ = quiz([
    ("C", "A busca domiciliar depende de ordem judicial, salvo flagrante, desastre, socorro ou consentimento do morador.", "CF, art. 5º, XI."),
    ("E", "O MP pode determinar diretamente a busca domiciliar no curso de sua investigação.", "Reserva de jurisdição."),
    ("C", "A busca pessoal dispensa mandado quando realizada no caso de prisão.", "Art. 244."),
    ("E", "O nervosismo do abordado basta, por si só, como fundada suspeita.", "Exige elementos objetivos."),
    ("C", "O auto circunstanciado da busca deve ser assinado por duas testemunhas presenciais.", "Art. 245, § 7º."),
    ("E", "O consentimento do morador presume-se válido, cabendo à defesa provar o contrário.", "O Estado prova a voluntariedade."),
    ("C", "O quarto de hotel ocupado é protegido pela inviolabilidade de domicílio.", "Aposento de habitação coletiva."),
    ("E", "A busca em mulher só pode ser feita por mulher, ainda que isso cause prejuízo à diligência.", "Salvo retardamento ou prejuízo."),
    ("C", "Na falta de fundadas razões prévias, a apreensão de droga após ingresso forçado em domicílio é prova ilícita.", "Tema 280."),
    ("E", "O trailer usado como moradia está sujeito às mesmas regras da busca pessoal.", "Moradia: regra do domicílio."),
], 10)

SOURCES = ["CF; CPP, arts. 240 a 250; STF (Tema 280; HC 208.240); STJ (HC 598.051; RHC 158.580).", SRC_R]
