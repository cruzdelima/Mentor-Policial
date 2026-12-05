# -- coding: utf-8 --
"""Legislação Penal Especial · Interceptação telefônica — RESUMO (revisão)."""
from common import *
from lpe_interceptacao_aprof import TOPIC

MATERIAL = material(
    "lpe-interceptacao-01", "LPE", TOPIC, "resumo",
    "Interceptação telefônica e captação ambiental (Lei 9.296/1996)", "Legislação Penal Especial · Interceptação",
    "lpe_interceptacao", "LPE_Interceptacao_Telefonica_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 9.296/1996",
    ["Interceptação", "telefônica"], RES_SUB,
    RES_ITEMS("requisitos, prazo, legitimados e captação ambiental"),
    "Tópico do edital: Interceptação telefônica — Legislação Penal Especial",
    "Base: Lei 9.296/1996; STF; STJ.", 20)

THEORY = [
    exam("O que a banca cobra", "**Requisitos**, **legitimados**, **prazo** e **conceitos**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Conceitos**", "Interceptação: terceiro, ninguém sabe; escuta: um sabe (exige ordem); gravação: interlocutor (lícita)"),
        ("**Ordem**", "Juiz competente da ação principal; segredo de justiça; CPI não pode"),
        ("**Vedações**", "Sem indícios; outro meio de prova; crime punido só com detenção"),
        ("**Quem pede**", "Delegado: investigação; MP: investigação e instrução"),
        ("**Decisão**", "24 h; fundamentada; pedido verbal excepcional"),
        ("**Prazo**", "15 dias, renovável; sucessivas renovações motivadas (Tema 661)"),
        ("**Execução**", "Polícia conduz, ciência ao MP; autos apartados; transcrição parcial basta"),
        ("**Serendipidade**", "Válida se conexo; senão, notícia-crime; PAD: Súm. 591"),
        ("**Captação ambiental**", "Delegado ou MP; outro meio inviável; pena máx. > 4 anos; 15 dias"),
        ("**Crimes**", "Art. 10 e 10-A: reclusão 2 a 4; interlocutor não comete crime; sigilo violado: pena em dobro"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Só com **reclusão**.",
       "Último **recurso**.",
       "Delegado: **só no IP**.",
       "Juiz decide em **24 h**.",
       "Prazo: **15 + 15**, sucessivos.",
       "CPI **não intercepta**.",
       "Gravação por interlocutor: **lícita**.",
       "Ambiental: pena **> 4 anos**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INTERCEPTAÇÃO",
    "rootSub": "Lei 9.296/1996",
    "left": [
        {"label": "Conceitos", "items": ["Interceptação", "Escuta", "Gravação"]},
        {"label": "Requisitos", "items": ["Ordem judicial", "Indícios", "Reclusão"]},
        {"label": "Quem pede", "items": ["Delegado: IP", "MP: IP e processo", "Juiz: 24 h"]},
        {"label": "Prazo", "items": ["15 dias", "Renovável", "Tema 661"]},
    ],
    "right": [
        {"label": "Execução", "items": ["Polícia conduz", "Ciência ao MP", "Autos apartados"]},
        {"label": "Prova", "items": ["Serendipidade", "Súmula 591", "Sem ordem: ilícita"]},
        {"label": "Ambiental", "items": ["Art. 8º-A", "Pena > 4 anos", "Defesa"]},
        {"label": "Crimes", "items": ["Art. 10", "Art. 10-A", "2 a 4 anos"]},
    ],
}

QUIZ = quiz([
    ("C", "A interceptação não cabe para crimes punidos apenas com detenção.", "Art. 2º, III."),
    ("E", "O delegado pode requerer a interceptação no curso do processo penal.", "Só na investigação."),
    ("C", "O prazo da interceptação é de 15 dias, renovável.", "Art. 5º."),
    ("E", "A CPI pode autorizar interceptação telefônica.", "Reserva de jurisdição."),
    ("C", "A gravação de conversa por um dos interlocutores dispensa ordem judicial.", "Tema 237."),
    ("E", "A captação ambiental cabe para qualquer infração penal.", "Pena máxima superior a 4 anos."),
    ("C", "A polícia conduz a interceptação, dando ciência ao MP.", "Art. 6º."),
    ("E", "A interceptação deferida por decisão sem fundamentação é válida.", "Nulidade."),
    ("C", "A interceptação pode ser usada como prova emprestada em processo disciplinar.", "Súmula 591 do STJ."),
    ("E", "O juiz tem 48 horas para decidir sobre o pedido de interceptação.", "24 horas."),
], 10)

SOURCES = ["Lei 9.296/1996; STF; STJ.", SRC_R]
