# -- coding: utf-8 --
"""Química · Química aplicada: petróleo, polímeros e siderurgia — RESUMO (revisão)."""
from common import *
from qui_aplicada_aprof import TOPIC

MATERIAL = material(
    "qui-aplicada-01", "QUI", TOPIC, "resumo",
    "Química aplicada: petróleo, polímeros e siderurgia", "Química · Química aplicada",
    "quimica_aplicada", "Quimica_Aplicada_Petroleo_Polimeros_Siderurgia_RESUMO.pdf",
    "Química  ·  Química aplicada",
    ["Petróleo, polímeros", "e siderurgia"], RES_SUB,
    RES_ITEMS("frações do petróleo, combustíveis, polímeros e aço"),
    "Tópico do edital: Química aplicada: petróleo, polímeros e siderurgia — Química",
    "Base: química industrial do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Frações**, **craqueamento**, **octanagem**, **monômeros** e **gusa x aço**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Destilação", "Leves no topo (GLP, gasolina); pesados na base (asfalto)"),
        ("Craqueamento", "Quebra cadeias grandes; mais gasolina"),
        ("Octanagem", "Resistência à detonação; isoctano 100"),
        ("GLP", "Propano + butano; mais denso que o ar"),
        ("Gás natural", "Metano; mais leve que o ar"),
        ("Biocombustíveis", "Etanol (fermentação); biodiesel (transesterificação)"),
        ("Adição", "Dupla se abre; sem subproduto"),
        ("Vinílicos", "PE (eteno), PP, PVC, PS (isopor), teflon"),
        ("Acrílico e dienos", "PMMA; borracha (isopreno); vulcanização com S"),
        ("Condensação", "PET, náilon; libera água"),
        ("Alto-forno", "Minério + coque + calcário; CO reduz o Fe2O3"),
        ("Gusa x aço", "≈ 4% de C, quebradiço x < 2% de C, resistente"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Quanto maior a cadeia, **mais embaixo** na torre.",
       "Octanagem não é **teor de octano**.",
       "GLP no **chão**; metano **sobe**.",
       "Isopor = **poliestireno**.",
       "PVC queimando: **HCl**.",
       "Aço: gusa **sem** o excesso de carbono."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "QUÍMICA APLICADA",
    "rootSub": "Indústria",
    "left": [
        {"label": "Petróleo", "items": ["Hidrocarbonetos", "Destilação", "Craqueamento"]},
        {"label": "Frações", "items": ["GLP e gasolina", "Querosene, diesel", "Asfalto"]},
        {"label": "Combustíveis", "items": ["Octanagem", "Gás natural", "Biodiesel"]},
        {"label": "Gases", "items": ["GLP: pesado", "Metano: leve", "Odorizante"]},
    ],
    "right": [
        {"label": "Vinílicos", "items": ["PE e PP", "PVC: HCl", "PS: isopor"]},
        {"label": "Outros", "items": ["Acrílico", "Borracha", "Vulcanização"]},
        {"label": "Condensação", "items": ["PET", "Náilon", "Libera água"]},
        {"label": "Siderurgia", "items": ["Alto-forno", "CO redutor", "Gusa x aço"]},
    ],
}

QUIZ = quiz([
    ("C", "O asfalto é obtido do resíduo da destilação do petróleo.", "Fração mais pesada."),
    ("E", "O craqueamento une moléculas pequenas formando cadeias maiores.", "Quebra cadeias grandes."),
    ("C", "Cadeias ramificadas tendem a ter maior octanagem.", "Isoctano."),
    ("E", "O gás natural é mais denso que o ar.", "Metano é mais leve."),
    ("C", "O PVC é obtido do cloreto de vinila.", "Cloroeteno."),
    ("E", "O teflon é um polímero de condensação obtido do eteno.", "Adição do tetrafluoretileno."),
    ("C", "A borracha natural é um polímero do isopreno.", "Dieno."),
    ("E", "O ferro-gusa é mais maleável que o aço.", "É quebradiço."),
    ("C", "O coque atua como combustível e fonte do agente redutor no alto-forno.", "Gera CO."),
    ("E", "O aço inoxidável é uma liga de ferro com chumbo.", "Ferro com cromo (e níquel)."),
], 10)

SOURCES = ["Feltre, vol. 3.", SRC_R]
