# -- coding: utf-8 --
"""Direitos Humanos · Convenção sobre os Direitos da Criança — RESUMO (revisão)."""
from common import *
from dh_crianca_aprof import TOPIC

MATERIAL = material(
    "dh-crianca-01", "DH", TOPIC, "resumo",
    "Convenção sobre os Direitos da Criança (Decreto 99.710/1990)", "Direitos Humanos · Proteção específica",
    "direitos_humanos_crianca", "Direitos_Humanos_Convencao_Crianca_RESUMO.pdf",
    "Direitos Humanos  ·  Convenção de 1989",
    ["Convenção sobre os", "Direitos da Criança"], RES_SUB,
    RES_ITEMS("conceito, princípios, art. 37 e idades"),
    "Tópico do edital: Convenção sobre os Direitos da Criança (Decreto 99.710/1990) — Direitos Humanos",
    "Base: Convenção sobre os Direitos da Criança (1989), Decreto 99.710/1990.", 20)

THEORY = [
    exam("O que a banca cobra", "Conceito de criança, **interesse superior**, **art. 37** e as **idades**."),
    bl("ONU, **20/11/1989**; Brasil, **Decreto 99.710/1990**; **proteção integral**; tratado mais ratificado.",
       "Criança: menor de **18 anos**, salvo maioridade antes (o ECA divide criança, até 12, e adolescente).",
       "Princípios: **não discriminação** (também pela condição dos pais), **interesse superior** (consideração primordial), **vida e "
       "desenvolvimento**, **ser ouvida** conforme idade e maturidade.",
       "Registro **imediato**, nome e nacionalidade; separação dos pais só no **interesse maior**, com revisão judicial.",
       "Adoção internacional **subsidiária**; ensino **primário** obrigatório e gratuito.",
       "Art. 37: sem tortura; sem **pena de morte** nem **perpétua sem livramento** para menores de 18; prisão como **último recurso**, pelo menor "
       "tempo, **separada dos adultos**.",
       "Cada Estado fixa a **idade mínima** de responsabilidade penal (art. 40).",
       "Recrutamento: Convenção, **15 anos**; Protocolo, **18 anos**.",
       "Comitê: **18** membros, **4 anos**; relatórios em **2 anos** e depois a cada **5**.",
       "Prevalece a norma **mais favorável** (art. 41)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Criança: menor de **18**.",
       "**Interesse superior** primordial.",
       "Criança é **ouvida**.",
       "Sem pena de morte nem perpétua.",
       "Prisão: **último recurso**.",
       "Recrutar: não antes de **15**.",
       "Protocolo: **18** anos.",
       "Relatórios: **2**, depois **5** anos."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONVENÇÃO DE 1989",
    "rootSub": "Direitos da Criança (ONU)",
    "left": [
        {"label": "Conceito", "items": ["Menor de 18 anos", "Salvo maioridade antes", "Proteção integral"]},
        {"label": "Princípios", "items": ["Não discriminação", "Interesse superior", "Ser ouvida"]},
        {"label": "Família", "items": ["Registro imediato", "Separação excepcional", "Adoção subsidiária"]},
        {"label": "Proteção", "items": ["Contra violência", "Contra exploração", "Ensino primário"]},
    ],
    "right": [
        {"label": "Art. 37", "items": ["Sem pena de morte", "Sem perpétua", "Último recurso"]},
        {"label": "Justiça juvenil", "items": ["Idade mínima nacional", "Separada dos adultos", "Medidas alternativas"]},
        {"label": "Guerra", "items": ["Convenção: 15 anos", "Protocolo: 18 anos", "Mais velhos primeiro"]},
        {"label": "Comitê", "items": ["Dezoito membros", "Relatório em 2 anos", "Depois a cada 5"]},
    ],
}

QUIZ = quiz([
    ("C", "Pela Convenção, criança é o ser humano com menos de dezoito anos, salvo maioridade alcançada antes.", "Art. 1º."),
    ("E", "O interesse superior da criança só deve ser considerado pelos tribunais, não pelos órgãos legislativos.", "Vale para todas as instituições e órgãos (art. 3º)."),
    ("C", "A criança capaz de formar juízo próprio tem direito de expressar suas opiniões livremente sobre os assuntos que a afetem.", "Art. 12."),
    ("E", "A Convenção admite prisão perpétua sem livramento para menores de dezoito anos, em crimes hediondos.", "É proibida (art. 37, a)."),
    ("C", "A detenção de criança deve ser medida de último recurso e pelo período mais breve possível.", "Art. 37, b."),
    ("E", "A Convenção permite o recrutamento de crianças a partir dos doze anos.", "Veda o recrutamento de menores de 15 (art. 38)."),
    ("C", "O Protocolo Facultativo relativo a conflitos armados elevou para dezoito anos a idade para participação direta nas hostilidades.", "Decreto 5.006/2004."),
    ("E", "A adoção internacional tem preferência sobre o acolhimento no país de origem.", "É subsidiária (art. 21, b)."),
    ("C", "Os Estados apresentam o primeiro relatório ao Comitê em até dois anos da entrada em vigor da Convenção.", "Art. 44."),
    ("E", "A Convenção afasta a aplicação de leis internas mais favoráveis à criança.", "Prevalecem as normas mais favoráveis (art. 41)."),
], 10)

SOURCES = ["Convenção sobre os Direitos da Criança, Decreto 99.710/1990; Decretos 5.006 e 5.007/2004.", SRC_R]
