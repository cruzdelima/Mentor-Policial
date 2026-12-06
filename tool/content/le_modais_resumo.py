# -- coding: utf-8 --
"""Língua Estrangeira · Verbos modais, voz passiva e question tags (inglês) — RESUMO (revisão)."""
from common import *
from le_modais_aprof import TOPIC

MATERIAL = material(
    "le-modais-01", "LE", TOPIC, "resumo",
    "Verbos modais, voz passiva e question tags (inglês)", "Língua Estrangeira · Inglês",
    "lingua_estrangeira_modais", "Lingua_Estrangeira_Modais_Voz_Passiva_RESUMO.pdf",
    "Língua Estrangeira  ·  Inglês",
    ["Modais, voz passiva", "e question tags"], RES_SUB,
    RES_ITEMS("sentidos dos modais, voz passiva e question tags"),
    "Tópico do edital: Verbos modais, voz passiva e question tags (inglês) — Língua Estrangeira",
    "Base: Murphy; Swan.", 15)

THEORY = [
    exam("O que a banca cobra", "**Sentido do modal**, **mustn't x don't have to**, **passiva** e **tags**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Modais", "Sem -s; sem *do*; + forma base"),
        ("can / could", "Habilidade, permissão; pedido educado"),
        ("may / might", "Permissão formal; possibilidade (menor em *might*)"),
        ("must", "Obrigação ou **dedução**"),
        ("mustn't", "**Proibição**"),
        ("don't have to", "**Não precisa**"),
        ("should", "Conselho"),
        ("must have done", "Dedução sobre o passado"),
        ("should have done", "Devia ter feito (e **não fez**)"),
        ("Passiva", "*be* (tempo da ativa) + particípio; agente com *by*"),
        ("Causativo", "*have something done*: mandar fazer"),
        ("Tags", "Afirmativa → negativa; *I'm → aren't I*; *Let's → shall we*"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("*Must to*: **errado**.",
       "*Mustn't* proíbe; *don't have to* dispensa.",
       "*Might*: possibilidade **menor**.",
       "*Has been stolen*: passiva no present perfect.",
       "*Had my car repaired*: **outro** consertou.",
       "*Never* pede tag **afirmativa**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "MODAIS E PASSIVA",
    "rootSub": "Inglês",
    "left": [
        {"label": "Regras", "items": ["Sem -s", "Sem do", "Forma base"]},
        {"label": "Possibilidade", "items": ["can", "may", "might"]},
        {"label": "Obrigação", "items": ["must", "have to", "mustn't: proíbe"]},
        {"label": "Conselho", "items": ["should", "ought to", "had better"]},
    ],
    "right": [
        {"label": "Passado", "items": ["must have", "should have", "might have"]},
        {"label": "Passiva", "items": ["be + particípio", "by + agente", "must be done"]},
        {"label": "Causativo", "items": ["have it done", "get it done", "outro faz"]},
        {"label": "Tags", "items": ["Polaridade inversa", "aren't I?", "shall we?"]},
    ],
}

QUIZ = quiz([
    ("C", "Os modais não recebem -s na terceira pessoa do singular.", "She can."),
    ("E", "“You don't have to smoke here” expressa proibição.", "Expressa que não é necessário."),
    ("C", "“He must be at home” pode expressar uma dedução.", "Conclusão."),
    ("E", "“Should have done” indica que a ação foi realizada.", "Indica que não foi."),
    ("C", "A passiva de “They will open an inquiry” é “An inquiry will be opened”.", "Will be + particípio."),
    ("E", "A passiva de “They arrest many people” é “Many people were arrested”.", "Simple present: are arrested."),
    ("C", "“I had my hair cut” indica que outra pessoa cortou o cabelo.", "Causativo."),
    ("E", "A tag correta para “You are a police officer” é “are you?”.", "aren't you?"),
    ("C", "A tag correta para “Nobody called” é “did they?”.", "Nobody = sentido negativo."),
    ("E", "A tag correta para um imperativo, como “Close the door”, é “do you?”.", "will you?"),
], 10)

SOURCES = ["Murphy, English Grammar in Use; Swan, Practical English Usage.", SRC_R]
