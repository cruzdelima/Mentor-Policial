# -- coding: utf-8 --
"""Língua Estrangeira · Vocabulário, sinônimos, antônimos e falsos cognatos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-02"

MATERIAL = material(
    "le-vocabulario-02", "LE", TOPIC, "aprofundado",
    "Vocabulário, sinônimos, antônimos e falsos cognatos", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_vocabulario_aprofundado", "Lingua_Estrangeira_Vocabulario_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Vocabulário e", "falsos cognatos"],
    ["Falsos cognatos do inglês e do espanhol, prefixos e sufixos, sinônimos e antônimos, phrasal verbs e vocabulário",
     "da área de segurança pública, com 20 questões no estilo Cebraspe."],
    [("01", "Falsos cognatos do inglês", "actually, pretend, push, policy"),
     ("02", "Formação de palavras", "prefixos e sufixos que mudam o sentido"),
     ("03", "Sinônimos e antônimos", "pares mais frequentes"),
     ("04", "Phrasal verbs", "verbo + partícula com sentido novo"),
     ("05", "Espanhol", "heterossemânticos, sinônimos e antônimos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Vocabulário, sinônimos, antônimos e falsos cognatos — Língua Estrangeira (inglês ou espanhol)",
    "Base: dicionários Cambridge e da Real Academia Española; MURPHY, English Grammar in Use.", 75)

THEORY = [
    exam("Como estudar este material",
         "As questões de vocabulário pedem o **sentido de uma palavra no contexto** ou um **sinônimo** que a substitua sem mudar o sentido. Os **falsos "
         "cognatos** são a principal armadilha. Monte um caderno com as listas abaixo e revise-as em voz alta; nos **phrasal verbs**, decore o verbo **com** a "
         "partícula, como uma palavra só."),

    h2("1. Falsos cognatos do inglês"),
    tb(["Inglês", "Significa", "Não significa"], [0.24, 0.38, 0.38], [
        ("*actually*", "na verdade, de fato", "atualmente (*currently, nowadays*)"),
        ("*pretend*", "fingir", "pretender (*intend*)"),
        ("*push*", "empurrar", "puxar (*pull*)"),
        ("*parents* / *relatives*", "pais / parentes", "—"),
        ("*policy* / *politics*", "política, diretriz (de um órgão) / política partidária", "polícia (*police*)"),
        ("*eventually*", "finalmente, por fim", "eventualmente (*occasionally*)"),
        ("*sensible* / *sensitive*", "sensato / sensível", "—"),
        ("*injury*", "ferimento, lesão", "injúria (*insult*)"),
        ("*prejudice*", "preconceito", "prejuízo (*loss, damage*)"),
        ("*attend*", "frequentar, comparecer a", "atender (*answer, serve*)"),
        ("*realize*", "perceber, dar-se conta", "realizar (*carry out, accomplish*)"),
        ("*library* / *college*", "biblioteca / faculdade", "livraria (*bookstore*) / colégio (*school*)"),
        ("*data* / *argument*", "dados / discussão, argumento", "data (*date*)"),
        ("*resume* / *exquisite*", "retomar / requintado", "resumir (*summarize*) / esquisito (*weird*)"),
    ]),

    h2("2. Formação de palavras"),
    tb(["Afixo", "Sentido", "Exemplos"], [0.2, 0.35, 0.45], [
        ("*un-, in-, im-, il-, ir-, dis-*", "negação, oposição", "*unlawful, illegal, irregular, dishonest, impossible*"),
        ("*mis-*", "erradamente", "*misuse, misunderstand*"),
        ("*re-*", "de novo", "*reopen, rebuild*"),
        ("*over- / under-*", "excesso / falta", "*overload, underestimate*"),
        ("*-er, -or, -ist*", "agente (quem faz)", "*driver, officer, investigator, terrorist*"),
        ("*-ful / -less*", "cheio de / sem", "*careful / careless; harmful / harmless*"),
        ("*-ness, -ment, -tion*", "formam substantivos", "*darkness, enforcement, investigation*"),
        ("*-ly*", "forma advérbios", "*quickly, safely*"),
    ]),

    h2("3. Sinônimos e antônimos"),
    tb(["Palavra", "Sinônimo", "Antônimo"], [0.3, 0.35, 0.35], [
        ("*increase* (aumentar)", "*rise, grow, raise*", "*decrease, decline, drop*"),
        ("*arrest* (prender)", "*detain, apprehend*", "*release* (soltar)"),
        ("*guilty* (culpado)", "*culpable*", "*innocent*"),
        ("*allow* (permitir)", "*permit, let*", "*forbid, ban, prohibit*"),
        ("*dangerous* (perigoso)", "*risky, hazardous*", "*safe*"),
        ("*begin* (começar)", "*start, commence*", "*end, finish*"),
        ("*often* (frequentemente)", "*frequently*", "*rarely, seldom*"),
        ("*although* (embora)", "*though, even though*", "—"),
    ]),

    h2("4. Phrasal verbs"),
    tb(["Phrasal verb", "Sentido", "Phrasal verb", "Sentido"], [0.22, 0.28, 0.22, 0.28], [
        ("*look for*", "procurar", "*look after*", "cuidar de"),
        ("*look into*", "investigar", "*look up*", "consultar (no dicionário)"),
        ("*find out*", "descobrir", "*carry out*", "realizar, executar"),
        ("*give up*", "desistir", "*turn down*", "recusar"),
        ("*break into*", "arrombar, invadir", "*run away*", "fugir"),
        ("*set up*", "montar, instalar", "*call off*", "cancelar"),
        ("*put off*", "adiar", "*take off*", "decolar; tirar (roupa)"),
        ("*get away*", "escapar", "*hand over*", "entregar"),
    ]),
    trap("Pegadinha: a partícula muda tudo",
         "*Look for* (procurar), *look after* (cuidar), *look into* (investigar) e *look up* (consultar) têm o mesmo verbo e sentidos diferentes. Não traduza "
         "palavra por palavra."),

    h2("5. Espanhol"),
    h3("5.1 Heterossemânticos (falsos amigos) mais cobrados"),
    tb(["Espanhol", "Significa", "Espanhol", "Significa"], [0.2, 0.3, 0.2, 0.3], [
        ("*exquisito*", "delicioso, requintado", "*embarazada*", "grávida"),
        ("*oficina*", "escritório", "*taller*", "oficina (mecânica)"),
        ("*largo*", "comprido", "*ancho*", "largo"),
        ("*polvo*", "pó", "*pulpo*", "polvo"),
        ("*rato*", "momento, instante", "*ratón*", "rato"),
        ("*apellido*", "sobrenome", "*apodo*", "apelido"),
        ("*borracha*", "bêbada", "*goma*", "borracha"),
        ("*cena*", "jantar", "*escena*", "cena"),
        ("*pelo*", "cabelo", "*vaso*", "copo"),
        ("*pronto*", "logo, em breve", "*zurdo*", "canhoto"),
    ]),
    h3("5.2 Sinônimos e antônimos"),
    bl("*Detener* = *arrestar* (prender) ≠ *liberar*, *soltar*.",
       "*Aumentar* = *crecer*, *subir* ≠ *disminuir*, *bajar*.",
       "*Empezar* = *comenzar* ≠ *terminar*, *acabar*.",
       "*Peligroso* ≠ *seguro*; *culpable* ≠ *inocente*; *permitir* ≠ *prohibir*.",
       "*Sin embargo* = *no obstante* (contudo); *aunque* (embora); *además* (além disso)."),

    h2("6. Como o Cebraspe cobra"),
    bl("*Actually* = na verdade; *pretend* = fingir; *push* = empurrar.",
       "*Policy* = diretriz; *police* = polícia.",
       "*-less* = sem; *-ful* = cheio de.",
       "*Look into* = investigar; *carry out* = realizar.",
       "*Embarazada* = grávida; *oficina* = escritório; *apellido* = sobrenome."),
]

QUIZ = quiz([
    ("C", "Em inglês, “actually” significa “na verdade”.", "Falso cognato de “atualmente”."),
    ("E", "Em inglês, “pretend” significa “pretender”.", "Significa “fingir”; pretender = intend."),
    ("C", "Na frase “Push the door”, o verbo indica a ação de empurrar a porta.", "Pull = puxar."),
    ("E", "Em inglês, “parents” corresponde a “parentes”.", "Parents = pais; parentes = relatives."),
    ("C", "Em inglês, “policy” pode significar diretriz ou política adotada por uma instituição.", "Ex.: zero tolerance policy."),
    ("E", "Em inglês, “prejudice” significa “prejuízo”.", "Significa “preconceito”."),
    ("C", "Em inglês, “attend a meeting” significa “comparecer a uma reunião”.", "Attend = frequentar, comparecer."),
    ("C", "Em espanhol, “embarazada” significa “grávida”.", "Heterossemântico."),
    ("E", "Em espanhol, “oficina” significa “oficina mecânica”.", "Significa “escritório”; oficina mecânica = taller."),
    ("C", "Em espanhol, “apellido” corresponde, em português, a “sobrenome”.", "Apelido = apodo."),
    ("E", "Em inglês, “eventually” significa “eventualmente, de vez em quando”.", "Significa “finalmente, por fim”."),
    ("C", "Em inglês, o sufixo “-less” indica ausência, como em “careless” (descuidado).", "Sem cuidado."),
    ("C", "Em inglês, “illegal” e “unlawful” são sinônimos.", "Ilegal."),
    ("E", "Em inglês, “release” é sinônimo de “arrest”.", "É antônimo: soltar."),
    ("C", "Em inglês, o phrasal verb “look into” pode significar “investigar”.", "The police will look into the case."),
    ("E", "Em inglês, “give up” significa “entregar-se a alguém”.", "Significa “desistir”; entregar = hand over."),
    ("C", "Em inglês, “carry out an investigation” significa “realizar uma investigação”.", "Carry out = executar."),
    ("E", "Em espanhol, “largo” significa “largo, amplo”.", "Significa “comprido”; largo = ancho."),
    ("C", "Em espanhol, “detener” pode ser usado como sinônimo de “arrestar”.", "Prender."),
    ("E", "Em espanhol, “exquisito” significa “estranho, esquisito”.", "Significa “delicioso, requintado”."),
], 20)

SOURCES = ["Cambridge Dictionary; Diccionario de la lengua española (RAE).", "MURPHY, R. English Grammar in Use. Cambridge.", SRC_A]
