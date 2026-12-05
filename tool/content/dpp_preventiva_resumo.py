# -- coding: utf-8 --
"""Direito Processual Penal · Prisão preventiva e temporária — RESUMO (revisão)."""
from common import *
from dpp_preventiva_aprof import TOPIC

MATERIAL = material(
    "dpp-preventiva-01", "DPP", TOPIC, "resumo",
    "Prisão preventiva e prisão temporária", "Direito Processual Penal · Prisões",
    "dpp_preventiva_temporaria", "DPP_Preventiva_Temporaria_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 311 a 318-B; Lei 7.960/1989",
    ["Prisão preventiva", "e temporária"], RES_SUB,
    RES_ITEMS("requisitos, hipóteses, revisão e temporária"),
    "Tópico do edital: Prisão preventiva e temporária — Direito Processual Penal",
    "Base: CPP, arts. 311 a 318-B; Lei 7.960/1989.", 25)

THEORY = [
    exam("O que a banca cobra", "**Legitimidade**, **requisitos**, **art. 313** e **prazos da temporária**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Preventiva**", "Qualquer fase; juiz a pedido (MP, querelante, assistente, delegado); nunca de ofício; ultima ratio"),
        ("**Requisitos**", "Prova do crime + indício de autoria + perigo da liberdade (ordem pública, econômica, instrução, aplicação da lei)"),
        ("**Lei 15.272**", "Periculosidade: modus operandi, orcrim, drogas e armas, reiteração; gravidade abstrata não basta"),
        ("**Art. 313**", "Doloso com máx. > 4; reincidente doloso; violência doméstica (protetivas); dúvida de identidade; V: grupos da Lei 15.358"),
        ("**Limites**", "Excludente de ilicitude afasta (314); fundamentação concreta (315); não antecipa pena"),
        ("**Revisão**", "90 dias, de ofício; sem soltura automática (STF)"),
        ("**Domiciliar**", "80 anos; doença grave; cuida de menor de 6; gestante; mulher com filho até 12; 318-A: sem violência e não contra o filho"),
        ("**Temporária**", "Só no IP; representação ou requerimento; decisão em 24 h"),
        ("**Prazos**", "5 + 5; hediondos e equiparados 30 + 30; soltura imediata ao fim"),
        ("**STF**", "Requisitos cumulativos; falta de residência sozinha não basta"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Preventiva: **nunca de ofício**.",
       "Doloso com máx. **> 4 anos**.",
       "Gravidade abstrata **não basta**.",
       "Revisão: **90 dias**.",
       "Domiciliar: **80 anos**.",
       "Temporária: **só no IP**.",
       "Temporária: **5 + 5**.",
       "Hediondos: **30 + 30**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PREVENTIVA E TEMPORÁRIA",
    "rootSub": "Prisões cautelares",
    "left": [
        {"label": "Quem pede", "items": ["MP e delegado", "Querelante", "Não de ofício"]},
        {"label": "Requisitos", "items": ["Prova do crime", "Indício de autoria", "Perigo da liberdade"]},
        {"label": "Art. 313", "items": ["Doloso > 4 anos", "Reincidente", "Violência doméstica"]},
        {"label": "Limites", "items": ["Excludente", "Fundamentação", "Gravidade abstrata"]},
    ],
    "right": [
        {"label": "Revisão", "items": ["90 dias", "De ofício", "Sem soltura automática"]},
        {"label": "Domiciliar", "items": ["80 anos", "Gestante", "Filho até 12"]},
        {"label": "Temporária", "items": ["Só no inquérito", "5 + 5", "30 + 30"]},
        {"label": "STF", "items": ["Cumulativos", "Fatos contemporâneos", "Não p/ interrogar"]},
    ],
}

QUIZ = quiz([
    ("C", "A autoridade policial pode representar pela prisão preventiva.", "Art. 311."),
    ("E", "A prisão temporária pode ser decretada no curso da ação penal.", "Só no inquérito."),
    ("C", "O agente que praticou o fato em legítima defesa não pode ter a preventiva decretada.", "Art. 314."),
    ("E", "A temporária tem prazo de 10 dias, prorrogável por igual período.", "5 + 5."),
    ("C", "A preventiva deve basear-se em fatos novos ou contemporâneos que a justifiquem.", "Art. 312, § 2º."),
    ("E", "O reincidente em crime culposo está sujeito à preventiva com base no art. 313, II.", "Reincidência em crime doloso."),
    ("C", "Nos crimes hediondos, a temporária pode durar 30 dias, prorrogáveis por mais 30.", "Lei 8.072/1990."),
    ("E", "A falta de revisão da preventiva após 90 dias gera a soltura automática do preso.", "STF: não automática."),
    ("C", "O juiz decide sobre a temporária em 24 horas.", "Lei 7.960/1989, art. 2º, § 2º."),
    ("E", "A preventiva pode ser decretada como forma de antecipação do cumprimento da pena.", "Vedado (art. 313, § 2º)."),
], 10)

SOURCES = ["CPP, arts. 311 a 318-B; Lei 7.960/1989; Lei 8.072/1990; STF.", SRC_R]
