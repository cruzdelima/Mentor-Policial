# -- coding: utf-8 --
"""Direito Penal Militar · Súmulas e jurisprudência dos tribunais superiores — RESUMO (revisão)."""
from common import *
from dpm_jurisprudencia_aprof import TOPIC

MATERIAL = material(
    "dpm-jurisprudencia-01", "DPM", TOPIC, "resumo",
    "Súmulas e jurisprudência no Direito Penal Militar", "Direito Penal Militar · Jurisprudência",
    "penal_militar_jurisprudencia", "Penal_Militar_Jurisprudencia_RESUMO.pdf",
    "Direito Penal Militar  ·  Súmulas do STF e do STJ",
    ["Súmulas e jurisprudência", "dos tribunais superiores"], RES_SUB,
    RES_ITEMS("competência, súmulas e julgados do STF"),
    "Tópico do edital: Súmulas e jurisprudência dos tribunais superiores — Direito Penal Militar",
    "Base: CF, arts. 124 e 125; súmulas do STF e do STJ.", 20)

THEORY = [
    exam("O que a banca cobra", "**Competência**: quem julga cada situação."),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("CF, art. 125, § 4º", "JME julga **militares estaduais** e **atos disciplinares**; **júri** se a vítima de crime doloso contra a vida é **civil**"),
        ("CF, art. 125, § 5º", "Juiz de direito **sozinho**: crimes contra **civis** e atos disciplinares; **Conselho**: os demais"),
        ("Súmula 6 STJ", "Trânsito com **viatura**: comum, salvo **autor e vítima PMs** em atividade"),
        ("Súmula 53 STJ", "**Civil** contra instituição militar estadual: **comum estadual**"),
        ("Súmula 75 STJ", "PM facilita **fuga** de estabelecimento penal: **comum**"),
        ("Súmula 78 STJ", "Crime em **outro Estado**: Justiça Militar da **corporação**"),
        ("Súmula 90 STJ", "Crime militar e comum simultâneos: processos **separados**"),
        ("Superadas", "**47** (arma da corporação) e **172** (abuso de autoridade)"),
        ("SV 36", "Civil e **CIR ou CHA** da Marinha: **Justiça Federal** comum"),
        ("Súmula 694 STF", "**Sem HC** contra exclusão ou perda de patente"),
        ("Lei 13.491/2017", "Crimes **por extensão**; competência com **aplicação imediata**"),
        ("STF", "Sem **insignificância** para drogas; **art. 90-A** válido; desacato a militar **compatível**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("JME **não julga civil**.",
       "Vida de civil: **júri**.",
       "Viatura: **comum**, salvo PMs.",
       "Fuga de preso: **comum**.",
       "Outro Estado: **corporação**.",
       "Simultâneos: **separados**.",
       "Perda de patente: **sem HC**.",
       "Justiça Militar: **sem Lei 9.099**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SÚMULAS E JULGADOS",
    "rootSub": "STF e STJ no Penal Militar",
    "left": [
        {"label": "CF, art. 125", "items": ["Militar estadual", "Júri: vítima civil", "Juiz singular"]},
        {"label": "STJ comum", "items": ["6: viatura", "53: civil", "75: fuga de preso"]},
        {"label": "STJ militar", "items": ["78: outro Estado", "90: separados", "Corporação julga"]},
        {"label": "Superadas", "items": ["47: arma", "172: abuso", "Lei 13.491"]},
    ],
    "right": [
        {"label": "STF", "items": ["SV 36: CIR e CHA", "694: sem HC", "HC: só legalidade"]},
        {"label": "Lei 13.491", "items": ["Por extensão", "Aplicação imediata", "Pena da lei comum"]},
        {"label": "Penal", "items": ["Sem insignificância", "Sem Lei 9.099", "Desacato válido"]},
        {"label": "Controle", "items": ["ADPF 291", "ADI 6.595", "Art. 235 subsiste"]},
    ],
}

QUIZ = quiz([
    ("C", "A Justiça Militar estadual julga as ações judiciais contra atos disciplinares militares.", "CF, art. 125, § 4º."),
    ("E", "O Conselho de Justiça julga os crimes militares praticados contra civis.", "O juiz de direito julga singularmente (art. 125, § 5º)."),
    ("C", "O civil que pratica crime contra instituição militar estadual é julgado pela Justiça comum.", "Súmula 53 do STJ."),
    ("E", "O crime militar praticado por PM em outro Estado é julgado pela Justiça Militar do local do fato.", "Pela Justiça Militar da corporação (Súmula 78)."),
    ("C", "O acidente de trânsito entre viatura e civil é julgado pela Justiça comum estadual.", "Súmula 6 do STJ."),
    ("E", "A Súmula 47 do STJ continua plenamente aplicável.", "Foi superada pela Lei 9.299/1996."),
    ("C", "Não cabe habeas corpus contra a pena de exclusão de militar.", "Súmula 694 do STF."),
    ("E", "A suspensão condicional do processo é aplicável na Justiça Militar.", "Lei 9.099/1995, art. 90-A."),
    ("C", "O STF não admite a insignificância na posse de droga em local militar.", "HC 103.684."),
    ("E", "A regra de competência da Lei 13.491/2017 não alcança fatos anteriores.", "Tem aplicação imediata (STJ)."),
], 10)

SOURCES = ["CF, arts. 124 e 125; súmulas do STF e do STJ; Lei 13.491/2017.", SRC_R]
