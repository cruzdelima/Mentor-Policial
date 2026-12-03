# -- coding: utf-8 --
"""Direitos Humanos · Uso da força — RESUMO (revisão)."""
from common import *
from dh_uso_forca_aprof import TOPIC

MATERIAL = material(
    "dh-uso-forca-01", "DH", TOPIC, "resumo",
    "Uso da força: Lei 13.060/2014 e princípios da ONU", "Direitos Humanos · Atividade policial",
    "direitos_humanos_uso_forca", "Direitos_Humanos_Uso_da_Forca_RESUMO.pdf",
    "Direitos Humanos  ·  Uso da força",
    ["Uso da força", "na atividade policial"], RES_SUB,
    RES_ITEMS("princípios, vedações, socorro e Princípio 9"),
    "Tópico do edital: Uso da força: Lei 13.060/14 e princípios da ONU — Direitos Humanos",
    "Base: Código de Conduta (1979), PBUFAF (1990), Lei 13.060/2014 e Decreto 12.341/2024.", 20)

THEORY = [
    exam("O que a banca cobra", "Princípios, as **duas vedações** da Lei 13.060, o **socorro** e o **Princípio 9** da ONU."),
    tb(["Norma", "Pontos-chave"], [0.26, 0.74], [
        ("**Código de Conduta** (ONU, 1979)", "8 artigos; força só quando **estritamente necessária**; tortura nunca; saúde dos presos; combater "
         "corrupção"),
        ("**PBUFAF** (Havana, 1990)", "26 princípios; meios **não violentos** primeiro; arma de fogo só contra **ameaça iminente** de morte ou "
         "ferimento grave e se meios menores forem **insuficientes**; **identificar-se e advertir**"),
        ("**Lei 13.060/2014**", "**Legalidade, necessidade, razoabilidade e proporcionalidade**; prioridade aos instrumentos de **menor potencial "
         "ofensivo**; **2** por agente; **socorro** e aviso à **família**"),
        ("**Decreto 12.341/2024**", "Sete princípios: os quatro da lei + **precaução, responsabilização e não discriminação**; força **gradual**; "
         "arma de fogo como **último recurso**; relatório se houver lesão ou morte; comitê nacional"),
    ]),
    key("Vedações ao uso de arma de fogo",
        "**I** – contra **pessoa em fuga desarmada** ou que não represente **risco imediato** de morte ou lesão; **II** – contra **veículo que fura "
        "bloqueio** policial, **salvo** se o ato representar risco de morte ou lesão."),
    bl("Superior responde se sabia do uso ilícito e não agiu; quem **recusa ordem ilegal** não é punido; ordem **manifestamente ilegal** não "
       "exime o agente."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("1979: Código de Conduta.",
       "1990: Princípios de **Havana**.",
       "Força: **estritamente necessária**.",
       "Arma: **último recurso**.",
       "Fuga desarmada: **não atira**.",
       "Bloqueio: só com **risco**.",
       "**2** instrumentos por agente.",
       "Socorro e aviso à **família**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "USO DA FORÇA",
    "rootSub": "ONU, Lei 13.060 e Decreto 12.341",
    "left": [
        {"label": "Código 1979", "items": ["Oito artigos", "Estritamente necessária", "Tortura nunca"]},
        {"label": "Havana 1990", "items": ["Meios não violentos", "Ameaça iminente", "Identificar e advertir"]},
        {"label": "Princípios", "items": ["Legalidade e necessidade", "Proporcionalidade", "Razoabilidade"]},
        {"label": "Decreto 2024", "items": ["Precaução", "Responsabilização", "Não discriminação"]},
    ],
    "right": [
        {"label": "Vedações", "items": ["Fuga desarmada", "Furar bloqueio", "Salvo risco de morte"]},
        {"label": "Instrumentos", "items": ["Menor potencial", "Dois por agente", "Treino anual"]},
        {"label": "Após o uso", "items": ["Socorro médico", "Aviso à família", "Relatório detalhado"]},
        {"label": "Ordens", "items": ["Recusar a ilegal", "Superior responde", "Sem defesa se ilegal"]},
    ],
}

QUIZ = quiz([
    ("C", "O Código de Conduta da ONU para os Encarregados da Aplicação da Lei é de 1979.", "Resolução 34/169."),
    ("E", "Os Princípios Básicos sobre o Uso da Força e Armas de Fogo permitem o uso de arma de fogo para dispersar qualquer reunião ilegal.", "Em reuniões não violentas, evita-se a força (Princípio 13)."),
    ("C", "O agente deve identificar-se e advertir claramente antes de usar arma de fogo, salvo se isso o puser em risco.", "Princípio 10."),
    ("E", "A Lei 13.060/2014 permite atirar em pessoa desarmada em fuga, se houver mandado de prisão.", "É vedado se ela não representa risco imediato."),
    ("C", "É legítimo o uso de arma de fogo contra veículo que fura bloqueio quando o ato representar risco de morte ou lesão.", "Art. 2º, parágrafo único, II."),
    ("E", "O poder público deve fornecer a cada agente pelo menos três instrumentos de menor potencial ofensivo.", "São dois (art. 5º)."),
    ("C", "Se do uso da força resultar lesão, deve ser assegurado o socorro médico imediato aos feridos.", "Art. 6º."),
    ("E", "O Decreto 12.341/2024 tem apenas os quatro princípios da Lei 13.060/2014.", "Acrescenta precaução, responsabilização e não discriminação."),
    ("C", "O agente que se recusa a cumprir ordem ilegal de usar a força não deve sofrer punição.", "Princípio 25."),
    ("E", "A ordem superior é sempre excludente de responsabilidade no uso da força letal.", "Não, se manifestamente ilegal (Princípio 26)."),
], 10)

SOURCES = ["Código de Conduta (ONU, 1979); PBUFAF (1990); Lei 13.060/2014; Decreto 12.341/2024.", SRC_R]
