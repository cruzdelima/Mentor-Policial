# -- coding: utf-8 --
"""Direito Processual Penal · Provas — RESUMO (revisão)."""
from common import *
from dpp_provas_aprof import TOPIC

MATERIAL = material(
    "dpp-provas-01", "DPP", TOPIC, "resumo",
    "Provas", "Direito Processual Penal · Provas",
    "dpp_provas", "DPP_Provas_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 155 a 250",
    ["Provas no", "processo penal"], RES_SUB,
    RES_ITEMS("valoração, ilicitude, custódia, interrogatório e testemunhas"),
    "Tópico do edital: Prova — Direito Processual Penal",
    "Base: CPP, arts. 155 a 239.", 30)

THEORY = [
    exam("O que a banca cobra", "**Art. 155**, **ilícitas e derivadas**, **corpo de delito**, **interrogatório** e **testemunhas**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Valoração**", "Livre convencimento motivado; júri: íntima convicção; estado das pessoas: lei civil"),
        ("**Art. 155**", "Não condena só com o inquérito; ressalva: cautelares, não repetíveis e antecipadas"),
        ("**Ilícitas**", "Desentranhadas e inutilizadas; derivadas também, salvo nexo ausente e fonte independente; uso pro reo admitido"),
        ("**Gravação**", "Por um dos interlocutores: lícita (Tema 237)"),
        ("**Custódia**", "10 etapas, do reconhecimento ao descarte; coleta preferencial por perito oficial"),
        ("**Corpo de delito**", "Indispensável se há vestígios; confissão não supre; testemunhal supre se sumiram"),
        ("**Perícia**", "1 perito oficial ou 2 idôneos; laudo em 10 dias; juiz não adstrito"),
        ("**Interrogatório**", "Com defensor; silêncio sem prejuízo; último ato; videoconferência excepcional"),
        ("**Confissão**", "Divisível e retratável"),
        ("**Testemunhas**", "Parentes podem recusar; sigilo profissional proibido salvo desobrigado e querendo; 8, 5, 3"),
        ("**Reconhecimento**", "Art. 226; irregular ou só fotográfico não condena (STJ)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("IP sozinho **não condena**.",
       "Confissão **não supre** corpo de delito.",
       "Derivada: **ilícita**, salvo fonte independente.",
       "Silêncio **sem prejuízo**.",
       "Confissão: **divisível e retratável**.",
       "Parente: **pode recusar**.",
       "Sigilo profissional: **proibido**.",
       "Ordinário: **8 testemunhas**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROVAS",
    "rootSub": "CPP, arts. 155 a 250",
    "left": [
        {"label": "Valoração", "items": ["Livre convencimento", "Art. 155", "Júri: íntima"]},
        {"label": "Ilícitas", "items": ["Desentranhar", "Derivadas", "Fonte independente"]},
        {"label": "Custódia", "items": ["10 etapas", "Perito oficial", "Não remover"]},
        {"label": "Perícia", "items": ["Corpo de delito", "1 perito oficial", "Juiz não adstrito"]},
    ],
    "right": [
        {"label": "Interrogatório", "items": ["Com defensor", "Silêncio", "Último ato"]},
        {"label": "Confissão", "items": ["Divisível", "Retratável", "Não supre exame"]},
        {"label": "Testemunhas", "items": ["Parentes: recusa", "Sigilo: proibido", "8, 5, 3"]},
        {"label": "Outros", "items": ["Reconhecimento", "Acareação", "Indícios"]},
    ],
}

QUIZ = quiz([
    ("C", "A prova ilícita pode ser utilizada em favor do réu.", "Proporcionalidade pro reo."),
    ("E", "A confissão supre a falta do exame de corpo de delito.", "Art. 158."),
    ("C", "O perito oficial deve ser portador de diploma de curso superior.", "Art. 159."),
    ("E", "O assistente técnico atua desde o início dos exames periciais.", "Após a conclusão dos exames."),
    ("C", "O pai do acusado pode recusar-se a depor.", "Art. 206."),
    ("E", "O padre está obrigado a depor sobre fatos conhecidos na confissão religiosa.", "Proibido, salvo desobrigado e querendo."),
    ("C", "A confissão é retratável.", "Art. 200."),
    ("E", "No procedimento sumaríssimo, cada parte pode arrolar até 8 testemunhas.", "Até 3."),
    ("C", "A coleta de vestígios deve ser realizada preferencialmente por perito oficial.", "Art. 158-C."),
    ("E", "O interrogatório dispensa a presença de defensor quando o réu confessa.", "Defensor sempre."),
], 10)

SOURCES = ["CPP, arts. 155 a 239; STF; STJ.", SRC_R]
