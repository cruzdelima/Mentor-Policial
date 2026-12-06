# -- coding: utf-8 --
"""Língua Estrangeira · Divergências entre português e espanhol (espanhol) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-07"

MATERIAL = material(
    "le-divergencias-02", "LE", TOPIC, "aprofundado",
    "Divergências entre português e espanhol (espanhol)", "Língua Estrangeira · Espanhol",
    "lingua_estrangeira_divergencias_aprofundado", "Lingua_Estrangeira_Divergencias_Portugues_Espanhol_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Espanhol",
    ["Divergências entre", "português e espanhol"],
    ["Heterossemânticos (falsos amigos), heterogenéricos, heterotônicos, artigo neutro, apócope, muy e mucho, colocação",
     "pronominal, gustar, haber e hacer, eufonia e numerais, com 20 questões no estilo Cebraspe."],
    [("01", "Heterossemânticos", "palavras iguais ou parecidas, sentidos diferentes"),
     ("02", "Heterogenéricos", "gênero diferente: el viaje, la leche"),
     ("03", "Heterotônicos", "sílaba tônica diferente: policía, nivel"),
     ("04", "Divergências gramaticais", "lo, apócope, muy/mucho, pronomes, gustar"),
     ("05", "Haber, hacer e numerais", "hay, hace dos años, treinta y uno"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Divergências entre português e espanhol — Língua Estrangeira (espanhol)",
    "Base: REAL ACADEMIA ESPAÑOLA, Nueva gramática e Diccionario de la lengua española.", 80)

THEORY = [
    exam("Como estudar este material",
         "A proximidade entre as línguas é a maior armadilha: o candidato **acha que entendeu** e erra. Priorize os **heterossemânticos** (falsos amigos), "
         "depois o **gênero** e as construções que funcionam diferente do português: **gustar**, **hay**, **hace + tempo**, **muy/mucho** e a **colocação "
         "pronominal**."),

    h2("1. Heterossemânticos (falsos amigos)"),
    tb(["Espanhol", "Significa", "Espanhol", "Significa"], [0.2, 0.3, 0.2, 0.3], [
        ("*acordarse*", "lembrar-se", "*despertar*", "acordar"),
        ("*apellido*", "sobrenome", "*apodo*", "apelido"),
        ("*balcón*", "sacada, varanda", "*mostrador*", "balcão"),
        ("*borrar*", "apagar", "*goma*", "borracha"),
        ("*brincar*", "pular", "*jugar*", "brincar"),
        ("*cachorro*", "filhote", "*perro*", "cachorro"),
        ("*cola*", "fila; rabo; cola", "*fila*", "fileira"),
        ("*embarazada*", "grávida", "*exquisito*", "delicioso"),
        ("*escritorio*", "escrivaninha", "*oficina*", "escritório"),
        ("*exprimir*", "espremer", "*expresar*", "exprimir, expressar"),
        ("*rato*", "momento", "*ratón*", "rato"),
        ("*salsa*", "molho", "*perejil*", "salsinha"),
        ("*sitio*", "lugar, local", "*vaso*", "copo"),
        ("*todavía*", "ainda", "*luego*", "depois, logo"),
    ]),

    h2("2. Heterogenéricos (gênero diferente)"),
    tb(["Espanhol", "Português", "Espanhol", "Português"], [0.22, 0.28, 0.22, 0.28], [
        ("**el** viaje, **el** mensaje", "**a** viagem, **a** mensagem", "**la** leche", "**o** leite"),
        ("**el** puente", "**a** ponte", "**la** sangre", "**o** sangue"),
        ("**el** árbol", "**a** árvore", "**la** nariz", "**o** nariz"),
        ("**el** color, **el** dolor", "**a** cor, **a** dor", "**la** sal, **la** miel", "**o** sal, **o** mel"),
        ("**el** origen", "**a** origem", "**la** señal", "**o** sinal"),
    ]),
    bl("Palavras terminadas em **-aje** são **masculinas** em espanhol (*el viaje, el garaje, el paisaje, el homenaje*); em português, **-agem** é feminino.",
       "Os nomes das letras do alfabeto são **femininos** em espanhol: *la a, la be*.",
       "Lembre: *el agua, el arma, el águila* são **femininos** com artigo *el* por eufonia (*el arma blanca*)."),

    h2("3. Heterotônicos (tonicidade diferente)"),
    tb(["Espanhol (sílaba tônica)", "Português"], [0.5, 0.5], [
        ("po-li-**CÍ**-a", "po-**LÍ**-cia"),
        ("a-ca-**DE**-mia", "a-ca-de-**MI**-a"),
        ("de-mo-**CRA**-cia", "de-mo-cra-**CI**-a"),
        ("ni-**VEL**", "**NÍ**-vel"),
        ("ce-**RE**-bro", "**CÉ**-re-bro"),
        ("al-co-**HOL**", "**ÁL**-co-ol"),
        ("te-**LÉ**-fo-no", "te-le-**FO**-ne"),
        ("**HÉ**-ro-e", "he-**RÓI**"),
    ]),

    h2("4. Divergências gramaticais"),
    tb(["Tema", "Espanhol", "Observação"], [0.2, 0.4, 0.4], [
        ("**Artigo neutro**", "*lo bueno, lo importante, lo que pasó*", "Não existe em português como artigo; traduz-se por “o”"),
        ("**Contrações**", "Só *al* e *del*", "*En el* (no), *de la* (da), *por el* (pelo) **não** se contraem"),
        ("**Apócope**", "*buen, mal, gran, primer, tercer, algún, ningún, cien*", "Antes de substantivo: *un **buen** policía*, *el **primer** día*, *un **gran** "
         "problema*"),
        ("**Muy x mucho**", "*muy* + adjetivo/advérbio; *mucho* + substantivo/verbo", "*Muy grande*; *mucho trabajo*; exceção: *mucho mejor*"),
        ("**Colocação pronominal**", "Pronome **antes** do verbo conjugado (*me llamo, lo vi*); **depois, unido**, no infinitivo, gerúndio e imperativo afirmativo",
         "Com verbo conjugado, o pronome vem antes: *Me llamo Ana* (e não *Llamo-me*); no imperativo afirmativo, vem unido: *Llámame*"),
        ("**Gustar**", "*Me gusta el café*; *Me **gustan** los perros*", "O que agrada é o **sujeito**: o verbo concorda com ele"),
        ("**Tratamento**", "*usted/ustedes* + verbo na **3ª pessoa**", "*Vosotros* (2ª plural) é usado na Espanha"),
    ]),
    trap("Pegadinha: gustar",
         "Em “Me **gustan** las películas”, o sujeito é *las películas*, por isso o verbo vai ao plural. A forma *“Yo gusto de películas”* é **errada** em "
         "espanhol."),

    h2("5. Haber, hacer, eufonia e numerais"),
    bl("***Hay*** (de *haber*) indica **existência** e é **impessoal**: *Hay dos sospechosos* (há/tem dois suspeitos). Não se usa *tener* nesse sentido.",
       "***Hace*** + tempo indica tempo decorrido: ***Hace** dos años que trabajo aquí* (há dois anos). Também indica clima: *hace calor, hace frío*.",
       "**Eufonia**: *y → e* antes de *i-/hi-* (*policías **e** investigadores*); *o → u* antes de *o-/ho-* (*uno **u** otro*).",
       "**Numerais**: a conjunção *y* aparece **só entre dezenas e unidades**: *treinta **y** uno*, *cuarenta **y** cinco*; mas *ciento uno*, *doscientos "
       "tres*. De 16 a 29 escreve-se junto: *dieciséis, veintiuno*. *Cien* antes de substantivo ou de *mil* (*cien policías, cien mil*); *ciento* nas "
       "demais (*ciento veinte*).",
       "Sinais de pontuação **duplos**: *¿...?* e *¡...!*."),

    h2("6. Como o Cebraspe cobra"),
    bl("*Embarazada* = grávida; *oficina* = escritório; *acordarse* = lembrar-se.",
       "*El viaje*, *la leche*, *el puente*, *la sangre*.",
       "*Policía* tem tônica no **í**.",
       "*Lo* neutro; só *al* e *del*.",
       "*Un buen policía*; *el primer día*.",
       "*Me gustan* + plural; *hay* = existe; *hace* + tempo."),
]

QUIZ = quiz([
    ("C", "Em espanhol, “acordarse” significa “lembrar-se”.", "Acordar = despertar."),
    ("E", "Em espanhol, “brincar” significa “brincar, divertir-se”.", "Significa pular; brincar = jugar."),
    ("C", "Em espanhol, “cachorro” significa “filhote”.", "Cachorro (cão) = perro."),
    ("E", "Em espanhol, “escritorio” significa “escritório”.", "Escrivaninha; escritório = oficina."),
    ("C", "Em espanhol, “sitio” pode significar “lugar, local”.", "Heterossemântico."),
    ("E", "Em espanhol, “rato” significa “rato, roedor”.", "Momento; rato = ratón."),
    ("C", "Em espanhol, “viaje” é substantivo masculino: “el viaje”.", "-aje masculino."),
    ("E", "Em espanhol, “leche” é substantivo masculino: “el leche”.", "La leche."),
    ("C", "Em espanhol, “puente” é masculino, diferentemente do português “ponte”.", "El puente."),
    ("C", "Em espanhol, a palavra “policía” tem a sílaba tônica em “cí”.", "Po-li-cí-a."),
    ("E", "Em espanhol, “nivel” é paroxítona, como “nível” em português.", "Ni-vel é oxítona."),
    ("C", "Em espanhol, “lo importante” é exemplo de uso do artigo neutro.", "Lo + adjetivo."),
    ("E", "Em espanhol, a preposição “en” contrai-se com o artigo “el”, formando “enl”.", "Só al e del."),
    ("C", "Em espanhol, diz-se “un buen policía”, com apócope de “bueno” antes do substantivo masculino singular.", "Apócope."),
    ("E", "Em espanhol, a forma correta é “el tercero día”.", "El tercer día."),
    ("C", "Em espanhol, na frase “Me gustan los perros”, o verbo concorda com “los perros”.", "Sujeito do gustar."),
    ("E", "Em espanhol, a forma “Yo gusto de café” é a construção padrão para expressar gosto.", "Me gusta el café."),
    ("C", "Em espanhol, “Hace dos años que trabajo aquí” equivale a “Há dois anos que trabalho aqui”.", "Hace + tempo."),
    ("E", "Em espanhol, para indicar existência, usa-se “tiene”, como em “Tiene dos sospechosos en la calle”.", "Hay dos sospechosos."),
    ("C", "Em espanhol, escreve-se “treinta y uno”, mas “ciento uno”, sem a conjunção.", "Y só entre dezenas e unidades."),
], 20)

SOURCES = ["REAL ACADEMIA ESPAÑOLA. Nueva gramática de la lengua española.", "Diccionario de la lengua española (RAE).", SRC_A]
