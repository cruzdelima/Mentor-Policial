# -- coding: utf-8 --
"""Direitos Humanos · Teoria geral dos direitos humanos — RESUMO (revisão)."""
from common import *
from dh_teoria_aprof import TOPIC

MATERIAL = material(
    "dh-teoria-01", "DH", TOPIC, "resumo",
    "Teoria geral dos direitos humanos", "Direitos Humanos · Teoria geral",
    "direitos_humanos_teoria_geral", "Direitos_Humanos_Teoria_Geral_RESUMO.pdf",
    "Direitos Humanos  ·  Teoria geral",
    ["Teoria geral dos", "direitos humanos"], RES_SUB,
    RES_ITEMS("características, dimensões e hierarquia dos tratados"),
    "Tópico do edital: Teoria geral dos direitos humanos — Direitos Humanos",
    "Base: CF, art. 5º, §§ 2º a 4º; RE 466.343; SV 25.", 20)

THEORY = [
    exam("O que a banca cobra", "**Características**, **dimensões** e **hierarquia dos tratados**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Fundamento**", "Dignidade da pessoa humana (CF, art. 1º, III)"),
        ("**Características**", "Universais, inerentes, indivisíveis, interdependentes, históricos, inalienáveis, imprescritíveis, irrenunciáveis, "
         "relativos; vedação ao retrocesso"),
        ("**1ª dimensão**", "Liberdade; civis e políticos; abstenção"),
        ("**2ª dimensão**", "Igualdade; sociais; prestações (México 1917, Weimar 1919)"),
        ("**3ª dimensão**", "Fraternidade; paz, meio ambiente, desenvolvimento"),
        ("**Jellinek**", "Passivo, negativo, positivo, ativo"),
        ("**Viena (1993)**", "Universalidade, indivisibilidade, interdependência; Alto Comissariado"),
        ("**Hierarquia**", "§ 3º (3/5, dois turnos): emenda; demais DH: supralegal; outros tratados: lei"),
        ("**SV 25**", "Ilícita a prisão do depositário infiel"),
        ("**IDC**", "PGR suscita no STJ; grave violação; vai à Justiça Federal"),
        ("**Eficácia horizontal**", "Vincula particulares"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Não são **absolutos**.",
       "Dimensões **se somam**.",
       "1ª: **liberdade**.",
       "2ª: **igualdade**.",
       "3ª: **fraternidade**.",
       "§ 3º: **emenda**.",
       "Sem rito: **supralegal**.",
       "IDC: **PGR no STJ**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TEORIA GERAL",
    "rootSub": "Direitos humanos",
    "left": [
        {"label": "Fundamento", "items": ["Dignidade", "Art. 1º, III", "Universalismo"]},
        {"label": "Características", "items": ["Universais", "Indivisíveis", "Relativos"]},
        {"label": "Dimensões", "items": ["Liberdade", "Igualdade", "Fraternidade"]},
        {"label": "Jellinek", "items": ["Negativo", "Positivo", "Ativo"]},
    ],
    "right": [
        {"label": "Marcos", "items": ["1789", "DUDH 1948", "Viena 1993"]},
        {"label": "Tratados", "items": ["Emenda (3/5)", "Supralegal", "SV 25"]},
        {"label": "IDC", "items": ["PGR", "STJ", "Justiça Federal"]},
        {"label": "Eficácia", "items": ["Imediata", "Horizontal", "Convencionalidade"]},
    ],
}

QUIZ = quiz([
    ("C", "Os direitos humanos são relativos, podendo ser ponderados em caso de colisão.", "Limitabilidade."),
    ("E", "As dimensões de direitos humanos se sucedem, de modo que a nova substitui a anterior.", "Somam-se."),
    ("C", "Os direitos de segunda dimensão relacionam-se ao valor igualdade.", "Sociais."),
    ("E", "O direito à paz é classicamente associado à primeira dimensão.", "3ª (ou 5ª, para Bonavides)."),
    ("C", "Tratado de direitos humanos aprovado pelo rito do art. 5º, § 3º, da CF equivale a emenda constitucional.", "EC 45/2004."),
    ("E", "Os tratados de direitos humanos não aprovados pelo rito especial têm status de lei ordinária.", "Supralegal."),
    ("C", "É ilícita a prisão civil de depositário infiel, qualquer que seja a modalidade do depósito.", "SV 25."),
    ("E", "O incidente de deslocamento de competência é decidido pelo STF.", "Pelo STJ."),
    ("C", "A Declaração de Viena de 1993 afirmou que os direitos humanos são universais, indivisíveis e interdependentes.", "Viena."),
    ("E", "Na teoria de Jellinek, o status negativo corresponde ao direito de exigir prestações do Estado.", "É o positivo."),
], 10)

SOURCES = ["CF; RE 466.343; SV 25; Declaração de Viena (1993).", SRC_R]
