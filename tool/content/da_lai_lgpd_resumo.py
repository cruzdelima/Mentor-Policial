# -- coding: utf-8 --
"""Direito Administrativo · Lei de Acesso à Informação e LGPD — RESUMO (revisão)."""
from common import *
from da_lai_lgpd_aprof import TOPIC

MATERIAL = material(
    "da-lai-lgpd-01", "DA", TOPIC, "resumo",
    "Lei de Acesso à Informação e LGPD", "Direito Administrativo · Informação e dados pessoais",
    "administrativo_lai_lgpd", "Administrativo_LAI_e_LGPD_RESUMO.pdf",
    "Direito Administrativo  ·  LAI e LGPD",
    ["Acesso à informação", "e LGPD"], RES_SUB,
    RES_ITEMS("prazos, sigilo, conceitos da LGPD e segurança pública"),
    "Tópico do edital: Lei de acesso à informação e LGPD — Direito Administrativo",
    "Base: Lei 12.527/2011 e Lei 13.709/2018.", 30)

THEORY = [
    exam("O que a banca cobra", "**Prazos** da LAI, **graus de sigilo**, **conceitos** da LGPD e a **exceção da segurança pública**."),
    h2("1. LAI (Lei 12.527/2011)"),
    tb(["Regra", "Conteúdo"], [0.34, 0.66], [
        ("Princípio", "Publicidade **regra**, sigilo **exceção**"),
        ("Pedido", "Qualquer interessado; **sem motivos**"),
        ("Resposta", "Imediata ou até **20 + 10** dias"),
        ("Recurso", "**10 dias** à autoridade superior; decide em **5**"),
        ("Custo", "**Gratuito** (salvo reprodução)"),
        ("Sigilo", "Ultrassecreta **25**; secreta **15**; reservada **5** anos"),
        ("Dados pessoais", "Restritos por até **100 anos**"),
        ("Militar que nega informação", "Transgressão **média ou grave**"),
    ]),
    nt("Violação de direitos humanos por agentes públicos **não** pode ser mantida em sigilo."),
    h2("2. LGPD (Lei 13.709/2018)"),
    bl("Direito fundamental (**EC 115/2022**); competência privativa da **União**.",
       "**Controlador** decide; **operador** executa; **encarregado** faz a ponte com titulares e **ANPD** (autarquia especial).",
       "**Sensíveis**: raça, religião, opinião política, sindicato, saúde, vida sexual, **genético e biométrico**.",
       "Bases legais: consentimento, obrigação legal, **políticas públicas**, contrato, proteção da vida, legítimo interesse e outras.",
       "Princípios: finalidade, adequação, **necessidade** (mínimo), segurança, prevenção, não discriminação.",
       "**Não se aplica**: segurança pública, defesa, segurança do Estado, **investigação e repressão penal** (lei específica); fins particulares; "
       "jornalísticos, artísticos e acadêmicos.",
       "Multas da ANPD: até **2% do faturamento**, limite **R$ 50 milhões**; **não** se aplicam a órgãos públicos."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("LAI: pedido **sem motivo**.",
       "Resposta: **20 + 10** dias.",
       "Recurso: **10** dias; decisão em **5**.",
       "Sigilo: **25 / 15 / 5** anos.",
       "Informação pessoal: **100 anos**.",
       "Controlador **decide**; operador **executa**.",
       "Biometria = dado **sensível**.",
       "Investigação penal: **fora** da LGPD."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INFORMAÇÃO E DADOS",
    "rootSub": "LAI · LGPD",
    "left": [
        {"label": "LAI: regra", "items": ["Publicidade é regra", "Transparência ativa", "Transparência passiva"]},
        {"label": "Pedido", "items": ["Sem exigir motivos", "Vinte mais dez dias", "Recurso em dez dias"]},
        {"label": "Sigilo", "items": ["Ultrassecreta: 25 anos", "Secreta: 15 anos", "Reservada: 5 anos"]},
        {"label": "Limites", "items": ["Dados pessoais: 100 anos", "Direitos humanos: sem sigilo", "Militar: transgressão"]},
    ],
    "right": [
        {"label": "LGPD: agentes", "items": ["Controlador decide", "Operador executa", "Encarregado e ANPD"]},
        {"label": "Dados", "items": ["Pessoal e sensível", "Biometria é sensível", "Anonimizado fica fora"]},
        {"label": "Bases legais", "items": ["Consentimento", "Obrigação legal", "Políticas públicas"]},
        {"label": "Fora da LGPD", "items": ["Segurança pública", "Investigação penal", "Fins jornalísticos"]},
    ],
}

QUIZ = quiz([
    ("C", "Pela LAI, é vedado exigir do requerente os motivos do pedido de acesso à informação.", "Art. 10, § 3º."),
    ("E", "O prazo para resposta a pedido de acesso à informação é de trinta dias, improrrogável.", "Até 20 dias, prorrogáveis por mais 10."),
    ("C", "A informação classificada como reservada tem prazo máximo de restrição de cinco anos.", "Art. 24."),
    ("E", "As informações pessoais têm acesso restrito por até cinquenta anos.", "Até cem anos."),
    ("C", "O controlador é quem toma as decisões sobre o tratamento de dados pessoais.", "Art. 5º, VI."),
    ("E", "O dado biométrico não é considerado dado sensível pela LGPD.", "É sensível (art. 5º, II)."),
    ("C", "A LGPD não se aplica ao tratamento de dados realizado para fins exclusivos de investigação e repressão de infrações penais.", "Art. 4º, III."),
    ("E", "O consentimento é a única hipótese que autoriza o tratamento de dados pela Administração Pública.", "A Administração pode tratar dados para executar políticas públicas e cumprir obrigações legais."),
    ("C", "Recusar-se a fornecer informação requerida configura, para o militar, transgressão média ou grave.", "Art. 32, § 1º, I."),
    ("E", "As multas da LGPD aplicam-se aos órgãos públicos.", "Não se aplicam (art. 52, § 3º)."),
], 10)

SOURCES = ["Lei 12.527/2011; Lei 13.709/2018; Constituição Federal, art. 5º, LXXIX.", SRC_R]
