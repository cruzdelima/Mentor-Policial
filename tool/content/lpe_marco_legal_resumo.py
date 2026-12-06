# -- coding: utf-8 --
"""Legislação Penal Especial · Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026) — RESUMO (revisão)."""
from common import *
from lpe_marco_legal_aprof import TOPIC

MATERIAL = material(
    "lpe-marco-legal-01", "LPE", TOPIC, "resumo",
    "Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026)", "Legislação Penal Especial · Crime organizado",
    "legislacao_penal_marco_legal", "Legislacao_Penal_Marco_Legal_Crime_Organizado_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 15.358/2026 (Lei Raul Jungmann)",
    ["Marco Legal do Combate", "ao Crime Organizado"], RES_SUB,
    RES_ITEMS("facção, domínio social estruturado, favorecimento, prazos e execução"),
    "Tópico do edital: Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026) — Legislação Penal Especial",
    "Base: Lei 15.358/2026.", 15)

THEORY = [
    exam("O que a banca cobra", "Os **números** da lei nova."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Facção", "**3 ou mais**; violência para **controle territorial ou social**"),
        ("Domínio social estruturado", "**20 a 40 anos**, sem prejuízo dos outros crimes"),
        ("Aumentos", "**2/3 até o dobro** (liderança, financiamento, menor, funcionário, drone...)"),
        ("Preparatórios", "Punidos: **redução de 1/3 a 1/2**"),
        ("Vedações", "Anistia, graça, indulto, **fiança**, **livramento**; sem auxílio-reclusão"),
        ("Favorecimento", "**12 a 20 anos** e multa"),
        ("Hediondos", "**Sim** (domínio e favorecimento)"),
        ("Inquérito", "**90** (preso) / **270** (solto), prorrogáveis"),
        ("Prazos", "Juiz **15 dias**; MP **5**; sem soltura automática"),
        ("Homicídio (CP, § 2º-D)", "**20 a 40**"),
        ("Drogas / armas", "Drogas **em dobro**; armas **+2/3**"),
        ("Progressão", "**70 / 75 / 80 / 85%**; não retroage"),
        ("Patrimônio", "Bloqueio sem oitiva; **10 dias** para provar origem; perdimento **imprescritível**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Facção: **3** pessoas.",
       "Domínio: **20 a 40**.",
       "Favorecimento: **12 a 20**.",
       "**Hediondos** os dois.",
       "Preparação: **punida**.",
       "Inquérito: **90 / 270**.",
       "Líder: **presídio federal**.",
       "Progressão: **70 a 85%**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 15.358/2026",
    "rootSub": "Lei Raul Jungmann",
    "left": [
        {"label": "Facção", "items": ["3 ou mais pessoas", "Controle territorial", "Milícia e paramilitar"]},
        {"label": "Domínio social", "items": ["20 a 40 anos", "Dez condutas", "2/3 ao dobro"]},
        {"label": "Favorecimento", "items": ["12 a 20 anos", "Armas, local, apoio", "Hediondo"]},
        {"label": "Vedações", "items": ["Anistia, indulto", "Fiança", "Livramento"]},
    ],
    "right": [
        {"label": "Inquérito", "items": ["Preso: 90 dias", "Solto: 270 dias", "Sem soltura automática"]},
        {"label": "Outras leis", "items": ["Homicídio: 20 a 40", "Drogas: dobro", "Armas: + 2/3"]},
        {"label": "Execução", "items": ["70, 75, 80, 85%", "Presídio federal", "Visita gravada"]},
        {"label": "Patrimônio", "items": ["Bloqueio de Pix", "Intervenção: 6 meses", "Perdimento civil"]},
    ],
}

QUIZ = quiz([
    ("C", "A organização criminosa ultraviolenta exige três ou mais pessoas.", "Lei 15.358/2026."),
    ("E", "O domínio social estruturado é punido com reclusão de doze a vinte anos.", "20 a 40 anos; 12 a 20 é o favorecimento."),
    ("C", "Os atos preparatórios do domínio social estruturado são puníveis com redução de pena.", "Art. 2º, § 5º."),
    ("E", "O condenado por domínio social estruturado pode obter livramento condicional.", "É vedado."),
    ("C", "O inquérito com investigado solto deve terminar em duzentos e setenta dias, prorrogáveis.", "Art. 5º."),
    ("E", "O favorecimento ao domínio social estruturado não é crime hediondo.", "É hediondo."),
    ("C", "Na Lei de Drogas, as penas são aplicadas em dobro quando o crime é praticado por integrante de facção.", "Art. 40-A."),
    ("E", "Os percentuais de progressão da Lei 15.358/2026 retroagem a fatos anteriores.", "Não retroagem."),
    ("C", "O investigado tem dez dias para provar a origem lícita dos bens bloqueados.", "Art. 9º."),
    ("E", "A Lei 15.358/2026 permite fiança ao preso por domínio social estruturado se for primário.", "É vedada."),
], 10)

SOURCES = ["Lei 15.358/2026.", SRC_R]
