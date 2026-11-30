# -- coding: utf-8 --
"""Direito Administrativo · Improbidade administrativa — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-improbidade-01", "DA", "DA-11", "resumo",
    "Improbidade administrativa (Lei 8.429/1992)", "Direito Administrativo · Improbidade",
    "administrativo_improbidade", "Administrativo_Improbidade_RESUMO.pdf",
    "Direito Administrativo  ·  Improbidade administrativa",
    ["Improbidade", "administrativa"], RES_SUB,
    RES_ITEMS("dolo, espécies, sanções e prescrição"),
    "Tópico do edital: Improbidade administrativa — Direito Administrativo",
    "Base: Lei 8.429/1992 com a Lei 14.230/2021.", 30)

THEORY = [
    exam("O que a banca cobra", "**Dolo**, **rol taxativo do art. 11**, **tabela de sanções** e **prescrição de 8 anos**."),
    h2("1. Regras gerais"),
    bl("CF, art. 37, § 4º: suspensão dos direitos políticos, perda da função, indisponibilidade de bens, ressarcimento; **sem prejuízo da ação penal**.",
       "**Só dolo** (vontade de alcançar o resultado ilícito). Divergência interpretativa **não** é improbidade.",
       "Sujeito ativo: **agente público** + **terceiro** que induza ou concorra **dolosamente** (nunca sozinho).",
       "Herdeiro responde **até o limite da herança**."),
    h2("2. Sanções"),
    tb(["", "Art. 9º", "Art. 10", "Art. 11"], [0.28, 0.24, 0.24, 0.24], [
        ("Ato", "Enriquecimento ilícito", "Dano ao erário", "Princípios (taxativo)"),
        ("Perda da função", "Sim", "Sim", "Não"),
        ("Direitos políticos", "Até 14 anos", "Até 12 anos", "Não"),
        ("Multa civil", "Valor do acréscimo", "Valor do dano", "24 × remuneração"),
        ("Proibição de contratar", "Até 14 anos", "Até 12 anos", "Até 4 anos"),
    ]),
    h2("3. Processo e prescrição"),
    bl("Ação: **MP** (e a pessoa jurídica lesada, STF). Perda da função e direitos políticos só com **trânsito em julgado**.",
       "Afastamento cautelar: até **90 dias**, prorrogáveis uma vez, sem prejuízo da remuneração.",
       "Indisponibilidade: só para o **ressarcimento**, não a multa; exige perigo de dano.",
       "**ANPC**: ressarcimento integral + homologação judicial.",
       "Prescrição: **8 anos** do fato (ou da cessação da permanência); intercorrente: **4 anos**.",
       "Ressarcimento por ato **doloso**: imprescritível (Tema 897). Fim da culposa retroage a processos sem trânsito (Tema 1.199)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Improbidade só **dolosa**.",
       "Art. 11: rol **taxativo**.",
       "Direitos políticos: **14** (art. 9º) e **12** (art. 10) anos.",
       "Art. 11: multa de até **24** remunerações.",
       "Perda da função só após **trânsito em julgado**.",
       "Prescrição: **8 anos**; intercorrente **4**.",
       "Particular sozinho **não** comete improbidade.",
       "Indisponibilidade **não** cobre multa."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "IMPROBIDADE",
    "rootSub": "Lei 8.429/1992 · Lei 14.230/2021",
    "left": [
        {"label": "Base", "items": ["CF, art. 37, par. 4º", "Natureza civil", "Sem prejuízo da ação penal"]},
        {"label": "Dolo", "items": ["Só há improbidade dolosa", "Resultado ilícito", "Divergência não é ato"]},
        {"label": "Sujeitos", "items": ["Agente público", "Terceiro com dolo", "Entidades subvencionadas"]},
        {"label": "Espécies", "items": ["Enriquecimento ilícito", "Dano ao erário", "Princípios: taxativo"]},
    ],
    "right": [
        {"label": "Sanções", "items": ["Direitos políticos: 14 e 12", "Art. 11: multa 24 vezes", "Proibição de contratar"]},
        {"label": "Processo", "items": ["MP e pessoa lesada", "Trânsito em julgado", "Afastamento: 90 dias"]},
        {"label": "Medidas", "items": ["Indisponibilidade de bens", "Sem incluir multa", "Acordo de não persecução"]},
        {"label": "Prescrição", "items": ["Oito anos", "Intercorrente: quatro", "Ressarcimento doloso: nunca"]},
    ],
}

QUIZ = quiz([
    ("C", "Após a Lei 14.230/2021, somente condutas dolosas configuram ato de improbidade.", "Art. 1º, § 1º."),
    ("E", "O rol de condutas do art. 11 da Lei de Improbidade continua exemplificativo.", "É taxativo."),
    ("C", "No enriquecimento ilícito, a suspensão dos direitos políticos pode chegar a catorze anos.", "Art. 12, I."),
    ("E", "A violação de princípios sujeita o agente à perda da função pública.", "Não há perda da função nem suspensão de direitos políticos para o art. 11."),
    ("C", "A ação de improbidade prescreve em oito anos.", "Art. 23."),
    ("E", "A perda da função pública por improbidade pode ser executada antes do trânsito em julgado.", "Só com o trânsito em julgado (art. 20)."),
    ("C", "O terceiro que concorre dolosamente com agente público para o ato de improbidade sujeita-se às sanções da lei.", "Art. 3º."),
    ("E", "O herdeiro responde pelo dano ao erário além das forças da herança.", "Até o limite da herança (art. 8º)."),
    ("C", "A indisponibilidade de bens não pode recair sobre valores relativos à multa civil.", "Art. 16, § 10."),
    ("E", "A prescrição intercorrente na ação de improbidade é de oito anos.", "É de quatro anos (metade)."),
], 10)

SOURCES = ["Lei 8.429/1992 com a Lei 14.230/2021; STF, Temas 897 e 1.199.", SRC_R]
