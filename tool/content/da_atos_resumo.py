# -- coding: utf-8 --
"""Direito Administrativo · Atos administrativos — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-atos-01", "DA", "DA-07", "resumo",
    "Atos administrativos", "Direito Administrativo · Atos administrativos",
    "administrativo_atos", "Administrativo_Atos_Administrativos_RESUMO.pdf",
    "Direito Administrativo  ·  Atos administrativos",
    ["Atos", "administrativos"], RES_SUB,
    RES_ITEMS("elementos, atributos, espécies, extinção e convalidação"),
    "Tópico do edital: Atos administrativos — Direito Administrativo",
    "Base: Lei 4.717/1965, Lei 9.784/1999 e Súmula 473 do STF.", 40)

THEORY = [
    exam("O que a banca cobra", "**Elementos**, **atributos**, **licença × autorização**, **anulação × revogação** e **convalidação**."),
    h2("1. Elementos: COM-FI-FOR-M-OB"),
    tb(["Elemento", "Resumo"], [0.22, 0.78], [
        ("Competência", "Definida em lei; irrenunciável; delegável/avocável. Vício: excesso de poder"),
        ("Finalidade", "Interesse público. Vício: **desvio de finalidade**"),
        ("Forma", "Exteriorização (escrita) + **motivação**"),
        ("Motivo", "Fato + direito. Motivos determinantes"),
        ("Objeto", "Efeito jurídico imediato"),
    ]),
    p("**Vinculados sempre**: competência, finalidade, forma. **Mérito**: motivo e objeto."),
    h2("2. Atributos: PATI"),
    bl("**Presunção** de legitimidade e veracidade: todos os atos; **relativa**.",
       "**Autoexecutoriedade**: só com previsão legal ou urgência.",
       "**Tipicidade**: figura prevista em lei.",
       "**Imperatividade**: impõe obrigações; **ausente** nos negociais e enunciativos."),
    h2("3. Classificação e espécies"),
    bl("**Complexo**: vontades de órgãos diferentes formam **um** ato. **Composto**: ato principal + ato **acessório** (visto, homologação).",
       "**Perfeito** (ciclo concluído), **válido** (conforme a lei), **eficaz** (apto a produzir efeitos).",
       "Espécies: **normativos**, **ordinatórios** (portarias, circulares), **negociais** (licença, autorização, permissão), **enunciativos** (certidões, "
       "pareceres), **punitivos**.",
       "**Licença**: vinculada, definitiva. **Autorização**: discricionária, precária, interesse do particular. **Permissão de uso**: discricionária, precária, "
       "interesse também público."),
    h2("4. Extinção e convalidação"),
    tb(["Forma", "Resumo"], [0.22, 0.78], [
        ("Anulação", "**Ilegalidade**; Administração ou Judiciário; **ex tunc**; 5 anos para ato favorável, salvo má-fé"),
        ("Revogação", "**Mérito**; **só a Administração**; **ex nunc**; respeita direitos adquiridos"),
        ("Cassação", "Beneficiário **descumpriu** condições"),
        ("Caducidade", "**Lei nova** incompatível"),
        ("Convalidação", "Vício de **competência** (não exclusiva) ou **forma** (não essencial); efeitos **ex tunc**; sem prejuízo a terceiros"),
    ]),
    nt("Irrevogáveis: vinculados, consumados, geradores de direito adquirido, enunciativos, atos de procedimento precluso."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Mérito = **motivo e objeto**.",
       "Presunção de legitimidade = **relativa**, em **todos** os atos.",
       "Licença **vinculada**; autorização **discricionária**.",
       "Anular = **ilegal**, ex tunc; revogar = **mérito**, ex nunc.",
       "Judiciário **não revoga** atos de outro Poder.",
       "Convalida: **competência** e **forma**.",
       "Finalidade, motivo e objeto: **não** convalidam.",
       "Caducidade = **lei nova**; cassação = **descumprimento**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ATOS ADMINISTRATIVOS",
    "rootSub": "elementos · atributos · extinção",
    "left": [
        {"label": "Elementos", "items": ["Competência, finalidade, forma", "Motivo e objeto", "Mérito: motivo e objeto"]},
        {"label": "Atributos", "items": ["Presunção: todos", "Autoexecutoriedade: lei", "Imperatividade: não nos negociais"]},
        {"label": "Classificação", "items": ["Complexo e composto", "Perfeito, válido, eficaz", "Vinculado e discricionário"]},
        {"label": "Espécies", "items": ["Normativos e ordinatórios", "Negociais e enunciativos", "Punitivos"]},
    ],
    "right": [
        {"label": "Licença e autorização", "items": ["Licença: vinculada", "Autorização: precária", "Permissão de uso"]},
        {"label": "Anulação", "items": ["Ilegalidade", "Administração ou Judiciário", "Efeitos retroativos"]},
        {"label": "Revogação", "items": ["Conveniência e oportunidade", "Só a Administração", "Sem retroagir"]},
        {"label": "Convalidação", "items": ["Competência não exclusiva", "Forma não essencial", "Sem prejuízo a terceiros"]},
    ],
}

QUIZ = quiz([
    ("C", "Competência, finalidade e forma são elementos vinculados do ato administrativo.", "O mérito reside no motivo e no objeto."),
    ("E", "A presunção de legitimidade dos atos administrativos é absoluta.", "É relativa."),
    ("C", "A licença é ato administrativo vinculado.", "Preenchidos os requisitos, há direito."),
    ("E", "A autorização é ato vinculado e definitivo.", "É discricionária e precária."),
    ("C", "A revogação produz efeitos ex nunc.", "Não retroage."),
    ("E", "O Poder Judiciário pode revogar atos administrativos do Poder Executivo por inconveniência.", "O Judiciário só anula atos ilegais de outros Poderes."),
    ("C", "O vício de forma pode ser convalidado, desde que a forma não seja essencial à validade do ato.", "Vício sanável."),
    ("E", "O vício no objeto do ato é sempre sanável por convalidação.", "Objeto ilícito não se convalida (admite-se, às vezes, conversão)."),
    ("C", "A caducidade decorre da superveniência de norma jurídica que torna inadmissível a situação antes permitida.", "Lei nova incompatível."),
    ("E", "A imperatividade está presente em todos os atos administrativos, inclusive nos atos enunciativos.", "Não está nos enunciativos nem nos negociais."),
], 10)

SOURCES = ["Lei 4.717/1965, art. 2º; Lei 9.784/1999, arts. 50 a 55; STF, Súmula 473.", SRC_R]
