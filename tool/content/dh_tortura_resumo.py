# -- coding: utf-8 --
"""Direitos Humanos · Convenção contra a Tortura — RESUMO (revisão)."""
from common import *
from dh_tortura_aprof import TOPIC

MATERIAL = material(
    "dh-tortura-01", "DH", TOPIC, "resumo",
    "Convenção contra a Tortura", "Direitos Humanos · Sistemas global e interamericano",
    "direitos_humanos_tortura", "Direitos_Humanos_Convencao_Tortura_RESUMO.pdf",
    "Direitos Humanos  ·  Convenções contra a Tortura",
    ["Convenção", "contra a Tortura"], RES_SUB,
    RES_ITEMS("conceitos ONU x OEA, órgãos e Lei 9.455"),
    "Tópico do edital: Convenção contra a Tortura — Direitos Humanos",
    "Base: Convenções da ONU (1984) e da OEA (1985); Lei 9.455/1997.", 25)

THEORY = [
    exam("O que a banca cobra", "Conceito **ONU x OEA**, proibição **absoluta**, **non-refoulement**, órgãos e **Lei 9.455/1997**."),
    h2("1. Convenções"),
    tb(["", "ONU (1984, Decreto 40/1991)", "OEA (1985, Decreto 98.386/1989)"], [0.2, 0.4, 0.4], [
        ("Sofrimento", "**Agudo**, físico ou mental", "Qualquer; inclui métodos **sem dor** que anulam a personalidade"),
        ("Finalidade", "Informação, confissão, castigo, intimidação, discriminação", "Também **qualquer outro fim**"),
        ("Agente", "**Público** ou com sua aquiescência", "Público ou pessoa por ele instigada"),
        ("Controle", "**Comitê**: 10 peritos, 4 anos", "**Comissão Interamericana**"),
    ]),
    bl("Sanções **legítimas** não são tortura.",
       "Nem **guerra**, nem **emergência**, nem **ordem superior** justificam.",
       "Prova obtida sob tortura: **inválida**, salvo contra o próprio torturador.",
       "**Non-refoulement**: não expulsar, devolver ou extraditar para risco de tortura.",
       "**Extraditar ou julgar**; tortura é crime extraditável.",
       "Protocolo Facultativo: **Subcomitê de Prevenção** e **mecanismos preventivos** nacionais (MNPCT, Lei 12.847/2013)."),
    h2("2. Brasil"),
    bl("CF: ninguém será torturado; crime **inafiançável**, sem **graça ou anistia**; **não** é imprescritível.",
       "Lei 9.455/1997: crime **comum**; agente público tem pena aumentada de **1/6 a 1/3**.",
       "Efeito **automático**: perda do cargo e interdição pelo **dobro** da pena.",
       "Omissão de quem devia evitar ou apurar: **detenção de 1 a 4 anos**.",
       "Aplica-se a fatos no exterior com vítima **brasileira** ou agente sob jurisdição brasileira."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("ONU: sofrimento **agudo**.",
       "OEA: até **sem dor**.",
       "Nada justifica a tortura.",
       "Non-refoulement.",
       "Comitê: **10** peritos.",
       "Protocolo: **visitas**.",
       "Lei 9.455: crime **comum**.",
       "Perda do cargo: **automática**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TORTURA",
    "rootSub": "Convenções e Lei 9.455/1997",
    "left": [
        {"label": "ONU 1984", "items": ["Sofrimento agudo", "Agente público", "Sanção legítima fora"]},
        {"label": "Proibição", "items": ["Sem exceção de guerra", "Sem ordem superior", "Prova inválida"]},
        {"label": "Non-refoulement", "items": ["Não expulsar", "Não extraditar", "Risco substancial"]},
        {"label": "Jurisdição", "items": ["Extraditar ou julgar", "Crime extraditável", "Autor no território"]},
    ],
    "right": [
        {"label": "Órgãos ONU", "items": ["Comitê: 10 peritos", "Subcomitê de Prevenção", "Mecanismo nacional"]},
        {"label": "OEA 1985", "items": ["Conceito mais amplo", "Método sem dor", "Comissão fiscaliza"]},
        {"label": "Constituição", "items": ["Inafiançável", "Sem graça ou anistia", "Prescritível"]},
        {"label": "Lei 9.455", "items": ["Crime comum", "Perda automática", "Interdição em dobro"]},
    ],
}

QUIZ = quiz([
    ("C", "A Convenção da ONU exige que os sofrimentos sejam agudos para configurar tortura.", "Art. 1º."),
    ("E", "A Convenção Interamericana exige dor física para configurar tortura.", "Inclui métodos que anulam a personalidade mesmo sem dor."),
    ("C", "Nenhuma circunstância excepcional, como o estado de guerra, justifica a tortura.", "Art. 2º, 2, da Convenção da ONU."),
    ("E", "A ordem de superior hierárquico exclui a responsabilidade do torturador, segundo a Convenção Interamericana.", "Não exime da responsabilidade penal."),
    ("C", "É vedada a extradição de pessoa para Estado onde haja razões substanciais para crer que será torturada.", "Art. 3º."),
    ("E", "O Comitê contra a Tortura da ONU tem dezoito membros.", "Tem dez peritos."),
    ("C", "Na Lei 9.455/1997, a perda do cargo é efeito automático da condenação.", "Art. 1º, § 5º."),
    ("E", "Na Lei 9.455/1997, a tortura só pode ser praticada por agente público.", "É crime comum; o agente público tem pena aumentada."),
    ("C", "A tortura é insuscetível de graça ou anistia.", "CF, art. 5º, XLIII."),
    ("E", "O Protocolo Facultativo à Convenção da ONU dispensa a criação de mecanismos nacionais.", "Obriga os Estados a mantê-los."),
], 10)

SOURCES = ["Convenções da ONU (1984) e da OEA (1985) contra a tortura; Lei 9.455/1997.", SRC_R]
