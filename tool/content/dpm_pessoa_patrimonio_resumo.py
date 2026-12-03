# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra a pessoa e o patrimônio no CPM — RESUMO (revisão)."""
from common import *
from dpm_pessoa_patrimonio_aprof import TOPIC

MATERIAL = material(
    "dpm-pessoa-patrimonio-01", "DPM", TOPIC, "resumo",
    "Crimes contra a pessoa e o patrimônio no CPM", "Direito Penal Militar · Parte Especial",
    "penal_militar_pessoa_patrimonio", "Penal_Militar_Pessoa_Patrimonio_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 205 a 267 e 290",
    ["Crimes contra a pessoa", "e o patrimônio no CPM"], RES_SUB,
    RES_ITEMS("vida, lesão, honra, furto, roubo e drogas"),
    "Tópico do edital: Crimes contra a pessoa e o patrimônio no CPM — Direito Penal Militar",
    "Base: CPM, arts. 205 a 267 e 290.", 20)

THEORY = [
    exam("O que a banca cobra", "As **diferenças** em relação ao CP comum e as novidades da **Lei 14.688/2023**."),
    tb(["Crime", "Regra"], [0.3, 0.7], [
        ("Homicídio (205)", "Simples **6 a 20**; qualificado **12 a 30**, inclusive contra **agente de segurança** ou parente, em razão da função"),
        ("Homicídio culposo (206)", "**1 a 4**; admite **perdão judicial**"),
        ("Lesão (209)", "Leve **3 meses a 1 ano**; seguida de morte **4 a 12**; **levíssima** pode ser **infração disciplinar**"),
        ("Maus-tratos (213)", "**+ 1/3** se vítima **menor de 14**, **maior de 60** ou com **deficiência**"),
        ("Honra (214 a 218)", "Difamação: exceção da verdade só sobre **função**; **+ 1/3** contra **superior**"),
        ("Ameaça (223)", "Até 6 meses; **+ 1/3** se ligada ao **serviço militar**"),
        ("Furto (240)", "Até 6; primário e **até 1/10 do salário mínimo**: pode virar **disciplinar**; noturno **2 a 8**; qualificado **3 a 10**"),
        ("Furto de uso (241)", "**Crime** no CPM; **+ metade** se veículo, embarcação, aeronave ou arma"),
        ("Roubo (242)", "**4 a 15**; latrocínio **15 a 30**"),
        ("Estelionato (251)", "**2 a 7**; agravado contra a **administração militar**"),
        ("Receptação (254)", "Até 5; de **armamento militar** **3 a 10**"),
        ("Drogas (290)", "**Ainda que para uso próprio**; até 5; tráfico **5 a 15**; **+ metade** em serviço; **sem insignificância**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Homicídio qualificado: **12 a 30**.",
       "Culposo: **perdão judicial**.",
       "Lesão levíssima: **disciplinar**.",
       "Furto pequeno: **1/10 do mínimo**.",
       "Furto de uso: **crime**.",
       "Latrocínio: **15 a 30**.",
       "Droga: **uso próprio** é crime.",
       "Droga: **sem insignificância**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PESSOA E PATRIMÔNIO",
    "rootSub": "CPM, arts. 205 a 267 e 290",
    "left": [
        {"label": "Vida", "items": ["Simples 6 a 20", "Qualificado 12 a 30", "Culposo: perdão"]},
        {"label": "Lesão", "items": ["Levíssima: disciplinar", "Seguida de morte", "Maus-tratos"]},
        {"label": "Honra", "items": ["Calúnia e difamação", "Injúria racial", "Mais 1/3: superior"]},
        {"label": "Liberdade", "items": ["Constrangimento", "Ameaça: serviço", "Sequestro"]},
    ],
    "right": [
        {"label": "Furto", "items": ["Pequeno valor", "Noturno 2 a 8", "Qualificado 3 a 10"]},
        {"label": "Furto de uso", "items": ["Crime no CPM", "Veículo: mais metade", "Restituição imediata"]},
        {"label": "Violência", "items": ["Roubo 4 a 15", "Latrocínio 15 a 30", "Extorsão"]},
        {"label": "Drogas", "items": ["Uso próprio", "Tráfico 5 a 15", "Sem insignificância"]},
    ],
}

QUIZ = quiz([
    ("C", "O homicídio qualificado no CPM é punido com reclusão de doze a trinta anos.", "Art. 205, § 2º."),
    ("E", "O CPM não admite perdão judicial no homicídio culposo.", "Admite (art. 206, com a Lei 14.688/2023)."),
    ("C", "As lesões levíssimas podem ser consideradas infração disciplinar pelo juiz.", "Art. 209, § 6º."),
    ("E", "O furto de uso é fato atípico no CPM.", "É crime (art. 241)."),
    ("C", "No furto atenuado, pequeno valor é o que não excede um décimo do salário mínimo.", "Art. 240, § 1º."),
    ("E", "No CPM, a ameaça relacionada ao serviço militar tem a pena diminuída.", "Aumentada de 1/3 (art. 223, parágrafo único)."),
    ("C", "O latrocínio no CPM é punido com reclusão de quinze a trinta anos.", "Art. 242, § 3º."),
    ("E", "A receptação de armamento militar tem a mesma pena da receptação simples.", "Reclusão de 3 a 10 anos (art. 254, § 2º)."),
    ("C", "O art. 290 do CPM pune o porte de entorpecente ainda que para uso próprio.", "Texto do caput."),
    ("E", "O tráfico de drogas no CPM é punido com reclusão até cinco anos.", "Reclusão de 5 a 15 anos (art. 290, § 5º)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 205 a 267 e 290.", SRC_R]
