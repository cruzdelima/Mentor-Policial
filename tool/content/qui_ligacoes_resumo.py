# -- coding: utf-8 --
"""Química · Ligações químicas e geometria molecular — RESUMO (revisão)."""
from common import *
from qui_ligacoes_aprof import TOPIC

MATERIAL = material(
    "qui-ligacoes-01", "QUI", TOPIC, "resumo",
    "Ligações químicas e geometria molecular", "Química · Estrutura da matéria",
    "quimica_ligacoes", "Quimica_Ligacoes_Geometria_Molecular_RESUMO.pdf",
    "Química  ·  Estrutura da matéria",
    ["Ligações químicas e", "geometria molecular"], RES_SUB,
    RES_ITEMS("tipos de ligação, Nox, geometria, polaridade e forças intermoleculares"),
    "Tópico do edital: Ligações químicas e geometria molecular — Química",
    "Base: química geral do ensino médio.", 16)

THEORY = [
    exam("O que a banca cobra", "**Tipo de ligação**, **geometria**, **polaridade** e **ligação de hidrogênio**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Iônica", "Metal + ametal; transferência; conduz fundido ou em solução"),
        ("Covalente", "Ametais; compartilhamento; simples, dupla, tripla"),
        ("Metálica", "Mar de elétrons; ligas (aço, bronze, latão)"),
        ("Nox", "Simples 0; H +1; O −2; soma 0 ou carga do íon"),
        ("Linear", "CO2 (apolar), HCl (polar)"),
        ("Angular", "H2O: polar"),
        ("Piramidal", "NH3: polar"),
        ("Tetraédrica", "CH4: apolar"),
        ("Polaridade", "Vetores não se anulam → polar"),
        ("London", "Apolares; mais fraca"),
        ("Ligação de H", "H–F, H–O, H–N; mais forte"),
        ("Ebulição", "Forças mais intensas → maior"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("NaCl: **iônico**; HCl: **covalente**.",
       "Sólido iônico **não** conduz.",
       "Água **angular**; CO2 **linear**.",
       "Ligação polar ≠ molécula polar.",
       "Semelhante dissolve **semelhante**.",
       "Ferver água rompe ligações **de hidrogênio**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LIGAÇÕES",
    "rootSub": "Estrutura da matéria",
    "left": [
        {"label": "Octeto", "items": ["8 na valência", "Metais perdem", "Ametais ganham"]},
        {"label": "Iônica", "items": ["Metal + ametal", "Cristais", "Conduz em solução"]},
        {"label": "Covalente", "items": ["Compartilha", "Dupla e tripla", "Dativa"]},
        {"label": "Metálica", "items": ["Mar de elétrons", "Condutora", "Ligas"]},
    ],
    "right": [
        {"label": "Nox", "items": ["Simples: 0", "H: +1; O: -2", "Soma: 0"]},
        {"label": "Geometria", "items": ["H2O angular", "NH3 piramidal", "CH4 tetraédrica"]},
        {"label": "Polaridade", "items": ["CO2 apolar", "H2O polar", "Semelhante dissolve"]},
        {"label": "Forças", "items": ["London", "Dipolo-dipolo", "Ligação de H"]},
    ],
}

QUIZ = quiz([
    ("C", "O cloreto de sódio é um composto iônico.", "Na + Cl."),
    ("E", "O HCl gasoso é formado por ligação iônica.", "Covalente polar."),
    ("C", "O Nox do oxigênio na maioria dos compostos é −2.", "Exceto peróxidos."),
    ("E", "No NH4⁺, o Nox do nitrogênio é +3.", "É −3."),
    ("C", "A molécula de CCl4 é apolar.", "Tetraédrica simétrica."),
    ("E", "A molécula de água é linear.", "Angular."),
    ("C", "Ligações de hidrogênio ocorrem quando o H está ligado a F, O ou N.", "Muito eletronegativos."),
    ("E", "Substâncias apolares dissolvem-se facilmente em água.", "Semelhante dissolve semelhante."),
    ("C", "O bronze é uma liga de cobre e estanho.", "Cu + Sn."),
    ("E", "Compostos moleculares costumam ter temperaturas de fusão mais altas que os iônicos.", "Mais baixas, em geral."),
], 10)

SOURCES = ["Feltre; Usberco e Salvador.", SRC_R]
