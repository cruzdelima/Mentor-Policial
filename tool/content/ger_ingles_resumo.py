# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Língua estrangeira: inglês (interpretação) — RESUMO (revisão)."""
from common import *
from ger_ingles_aprof import TOPIC

TEXT = ("**Texto**\n"
        "Officers seized more than two tons of cocaine hidden in a truck that was carrying soybeans. The driver, who had been stopped at a "
        "routine checkpoint, claimed he did not know about the drugs. Investigators, however, found messages on his phone suggesting that he "
        "had been paid to transport the load. The case is still under investigation.\n"
        "*Texto inédito, escrito para o Taticum.*")

MATERIAL = material(
    "ger-ingles-01", "GER", TOPIC, "resumo",
    "Língua estrangeira: inglês (interpretação)", "Conhecimentos Gerais e Ética · Língua estrangeira",
    "lingua_inglesa", "Lingua_Inglesa_RESUMO.pdf",
    "Língua estrangeira  ·  Inglês",
    ["Inglês:", "interpretação de textos"], RES_SUB,
    RES_ITEMS("falsos cognatos, grupos nominais, verbos, modais e conectivos"),
    "Tópico do edital: Língua estrangeira: inglês ou espanhol (interpretação) — Conhecimentos Gerais e Ética",
    "Base: leitura instrumental em língua inglesa; texto e itens inéditos.", 25)

THEORY = [
    exam("O que a banca cobra", "**Compreensão** do texto, **conectivos**, **referência** e **falsos cognatos**, com itens em português."),
    tb(["Tema", "Regra"], [0.28, 0.72], [
        ("**Leitura**", "Leia os itens primeiro; skimming (ideia geral) e scanning (dado específico); julgue pelo **texto**, não pelo mundo"),
        ("**Falsos cognatos**", "actually (na verdade); eventually (por fim); pretend (fingir); injury (lesão); policy (política); "
         "realize (perceber); attend (comparecer); prejudice (preconceito); sensible (sensato)"),
        ("**Grupo nominal**", "Núcleo **no fim**: *police officers* = **policiais**; *driver's license* = habilitação do motorista"),
        ("**Present perfect**", "has/have + particípio: passado ligado ao presente (since, for)"),
        ("**Voz passiva**", "be + particípio; agente com **by**"),
        ("**Modais**", "must (obrigação, dedução); may/might (possibilidade); should (conselho); can (capacidade)"),
        ("**Contraste**", "however, nevertheless, but, yet, whereas"),
        ("**Concessão**", "although, though, even though, despite"),
        ("**Conclusão**", "therefore, thus, hence, so"),
        ("**Condição**", "if; **unless** = a menos que"),
        ("**Phrasal verbs**", "pull over (encostar); slow down (reduzir); run over (atropelar); carry out (realizar); find out (descobrir)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Itens **antes** do texto.",
       "Actually = **na verdade**.",
       "Injury = **lesão**.",
       "Núcleo **no fim**.",
       "However ≠ **therefore**.",
       "Although = **even though**.",
       "Unless = **a menos que**.",
       "Must: **obrigação ou dedução**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INGLÊS",
    "rootSub": "Interpretação",
    "left": [
        {"label": "Leitura", "items": ["Itens primeiro", "Skimming", "Scanning"]},
        {"label": "Falsos cognatos", "items": ["Actually: na verdade", "Pretend: fingir", "Injury: lesão"]},
        {"label": "Grupo nominal", "items": ["Núcleo no fim", "Genitivo 's", "Ler da direita"]},
        {"label": "Referência", "items": ["It, they", "Who, which", "Whose: cujo"]},
    ],
    "right": [
        {"label": "Verbos", "items": ["Present perfect", "Voz passiva", "Particípios"]},
        {"label": "Modais", "items": ["Must: obrigação", "May: possibilidade", "Should: conselho"]},
        {"label": "Conectivos", "items": ["However: contraste", "Although: concessão", "Therefore: conclusão"]},
        {"label": "Phrasal verbs", "items": ["Pull over", "Slow down", "Run over"]},
    ],
}

QUIZ = quiz([
    ("C", "De acordo com o texto, a droga estava escondida em um caminhão que transportava soja.", "“hidden in a truck that was carrying soybeans”.",
     TEXT),
    ("E", "Segundo o texto, o motorista confessou que sabia da existência da droga.", "Ele alegou (claimed) que não sabia."),
    ("C", "No texto, o conectivo however introduz uma ideia que contrasta com a alegação do motorista.", "Contraste com o que ele afirmou."),
    ("E", "No texto, o pronome who refere-se a officers.", "Refere-se a The driver."),
    ("C", "A forma verbal seized pode ser traduzida por apreenderam.", "To seize = apreender."),
    ("E", "No texto, a expressão is still under investigation indica que o caso já foi encerrado.", "Indica que ainda está sob investigação."),
    ("C", "Na frase had been paid, a forma verbal está na voz passiva.", "Past perfect passivo: tinha sido pago."),
    ("E", "A palavra eventually significa eventualmente.", "Significa por fim, finalmente."),
    ("C", "O conectivo nevertheless poderia substituir however no texto sem prejuízo do sentido.", "Ambos marcam contraste."),
    ("E", "Em police officers, o núcleo do grupo nominal é police.", "O núcleo é officers."),
], 10)

SOURCES = ["Leitura instrumental em língua inglesa; texto e itens inéditos, escritos para o Taticum.", SRC_R]
