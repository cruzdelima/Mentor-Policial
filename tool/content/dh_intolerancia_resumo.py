# -- coding: utf-8 --
"""Direitos Humanos · Declaração sobre a eliminação da intolerância religiosa (ONU, 1981) — RESUMO (revisão)."""
from common import *
from dh_intolerancia_aprof import TOPIC

MATERIAL = material(
    "dh-intolerancia-01", "DH", TOPIC, "resumo",
    "Declaração sobre a eliminação da intolerância religiosa (ONU, 1981)", "Direitos Humanos · Sistema global",
    "direitos_humanos_intolerancia", "Direitos_Humanos_Intolerancia_Religiosa_RESUMO.pdf",
    "Direitos Humanos  ·  Declaração de 1981",
    ["Intolerância religiosa", "Declaração da ONU de 1981"], RES_SUB,
    RES_ITEMS("liberdade, limites, criança e art. 6º"),
    "Tópico do edital: Declaração sobre a eliminação da intolerância religiosa (ONU, 1981) — Direitos Humanos",
    "Base: Resolução 36/55 da AGNU (1981); CF, art. 5º, VI a VIII.", 20)

THEORY = [
    exam("O que a banca cobra", "O conteúdo da liberdade, os **limites**, a **criança** e as liberdades do **art. 6º**."),
    bl("Resolução **36/55**, **25/11/1981**; **declaração** (soft law), com **8 artigos**.",
       "Protege **religião ou convicção**, inclusive não religiosa: ter, adotar e **manifestar**, individual ou coletivamente, em público ou em "
       "particular (culto, observância, prática e ensino).",
       "Ninguém sofrerá **coação** que limite a liberdade de ter a crença.",
       "Limites à **manifestação**: só **por lei** e se **necessários** à segurança, ordem, saúde, moral públicas ou direitos alheios.",
       "Discriminação vedada a **Estado, instituição, grupo ou particular**; é ofensa à **dignidade humana** e negação da **Carta da ONU**.",
       "Estados: medidas eficazes e **leis** contra a discriminação.",
       "Pais organizam a vida familiar segundo sua religião; criança **não é obrigada** a ensino contrário à vontade dos pais; princípio diretor: "
       "**interesse superior da criança**; a prática não pode prejudicar sua **saúde** ou desenvolvimento.",
       "Art. 6º: culto e locais, beneficência, artigos de ritos, publicações, ensino, **contribuições**, dirigentes, **dias de descanso** e "
       "festas, comunicação nacional e **internacional**.",
       "Brasil: crença **inviolável**; escusa de consciência com **prestação alternativa**; ensino religioso **facultativo**; 21 de janeiro "
       "(Lei 11.635/2007)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Resolução **36/55**, 1981.",
       "Declaração, **não** tratado.",
       "Religião **ou convicção**.",
       "Limite só **por lei**.",
       "Particular também discrimina.",
       "Criança: **interesse superior**.",
       "Ensino religioso: **facultativo**.",
       "21 de janeiro."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DECLARAÇÃO DE 1981",
    "rootSub": "Intolerância religiosa (ONU)",
    "left": [
        {"label": "Natureza", "items": ["Resolução 36/55", "Soft law", "Oito artigos"]},
        {"label": "Liberdade", "items": ["Ter e manifestar", "Público ou privado", "Inclui convicções"]},
        {"label": "Limites", "items": ["Só por lei", "Ordem, saúde, moral", "Direitos alheios"]},
        {"label": "Discriminação", "items": ["Estado e particulares", "Ofende a dignidade", "Leis para combater"]},
    ],
    "right": [
        {"label": "Família", "items": ["Pais organizam", "Educação moral", "Sem ensino forçado"]},
        {"label": "Criança", "items": ["Interesse superior", "Tolerância e paz", "Saúde preservada"]},
        {"label": "Art. 6º", "items": ["Culto e locais", "Publicações e ensino", "Dias de descanso"]},
        {"label": "Brasil", "items": ["Crença inviolável", "Estado laico", "Dia 21 de janeiro"]},
    ],
}

QUIZ = quiz([
    ("C", "A Declaração de 1981 foi proclamada pela Resolução 36/55 da Assembleia Geral da ONU.", "25/11/1981."),
    ("E", "A Declaração de 1981 tem força vinculante de tratado.", "É declaração (soft law)."),
    ("C", "A liberdade de manifestar a religião sujeita-se apenas às limitações prescritas em lei e necessárias à proteção da ordem pública.", "Art. 1º, 3."),
    ("E", "A Declaração não protege quem não tem religião.", "Protege também as convicções."),
    ("C", "Particulares também podem praticar discriminação religiosa vedada pela Declaração.", "Art. 2º, 1."),
    ("E", "A criança deve receber o ensino religioso definido pelo Estado, ainda que contrário à vontade dos pais.", "Art. 5º, 2."),
    ("C", "O interesse superior da criança é princípio diretor da sua educação religiosa.", "Art. 5º, 2."),
    ("E", "A Declaração não inclui o direito de observar dias de descanso religioso.", "Está no art. 6º, h."),
    ("C", "A Declaração protege a comunicação de comunidades religiosas nos planos nacional e internacional.", "Art. 6º, i."),
    ("E", "A Constituição permite a privação de direitos por motivo de crença em qualquer hipótese de recusa de obrigação legal.", "Só se recusar também a prestação alternativa (art. 5º, VIII)."),
], 10)

SOURCES = ["Resolução 36/55 da AGNU (1981); CF, art. 5º, VI a VIII.", SRC_R]
