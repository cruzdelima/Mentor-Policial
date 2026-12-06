# -- coding: utf-8 --
"""Língua Estrangeira · Classes de palavras: substantivos, adjetivos, artigos, pronomes e advérbios — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-03"

MATERIAL = material(
    "le-classes-02", "LE", TOPIC, "aprofundado",
    "Classes de palavras: substantivos, adjetivos, artigos, pronomes e advérbios", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_classes_aprofundado", "Lingua_Estrangeira_Classes_Palavras_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Classes de", "palavras"],
    ["Substantivos contáveis e incontáveis, plurais irregulares, artigos, adjetivos e graus, advérbios, pronomes e",
     "determinantes em inglês e em espanhol, com 20 questões no estilo Cebraspe."],
    [("01", "Substantivos (inglês)", "contáveis, incontáveis, plurais e genitivo"),
     ("02", "Artigos e adjetivos (inglês)", "a/an, the, comparativo e superlativo"),
     ("03", "Advérbios (inglês)", "-ly, frequência e posição"),
     ("04", "Pronomes (inglês)", "sujeito, objeto, possessivos e reflexivos"),
     ("05", "Espanhol", "artigos, gênero e número, pronomes, muy e mucho"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Classes de palavras: substantivos, adjetivos, artigos, pronomes e advérbios — Língua Estrangeira (inglês ou espanhol)",
    "Base: MURPHY, English Grammar in Use; REAL ACADEMIA ESPAÑOLA, Nueva gramática.", 85)

MATERIAL["header"] = "Língua Estrangeira · Classes de palavras"

THEORY = [
    exam("Como estudar este material",
         "Em inglês, a banca cobra **incontáveis** (*information, advice, evidence*), **plurais irregulares**, **a x an** (pelo **som**), **comparativos** e a "
         "diferença entre **possessive adjective** (*my*) e **possessive pronoun** (*mine*). Em espanhol, cobra **artigos** (inclusive o neutro **lo**), "
         "**muy x mucho** e a **colocação dos pronomes**."),

    h2("1. Substantivos (inglês)"),
    bl("**Contáveis** têm singular e plural (*a car, two cars*). **Incontáveis** não vão para o plural nem aceitam *a/an*: *information, advice, evidence, "
       "news, money, furniture, equipment, traffic*. Para contá-los: *a piece of information*, *a piece of evidence*.",
       "**Plurais irregulares**: *man → men, woman → women, child → children, person → people, foot → feet, tooth → teeth, mouse → mice, knife → knives, "
       "thief → thieves*. Terminados em consoante + y: *city → cities*; em -s, -sh, -ch, -x: *+ es* (*boxes, witnesses*).",
       "*Police* é usado com verbo no **plural**: *The police **are** investigating*. *News* é singular: *The news **is** good*.",
       "**Genitivo (possessivo)**: *the officer**'s** car* (de um policial); *the officers**'** cars* (de vários); *the children**'s** school*."),

    h2("2. Artigos e adjetivos (inglês)"),
    bl("**A** antes de **som** de consoante; **an** antes de **som** de vogal: *a university* (/ju/), *a uniform*; *an hour* (h mudo), *an honest man*, "
       "*an officer*.",
       "**The** é o artigo definido (singular e plural). **Não** se usa *the* com generalizações no plural ou incontáveis: *Crime is a problem*; *Dogs are "
       "loyal*.",
       "**Adjetivos** são **invariáveis** (não têm plural) e vêm **antes** do substantivo: *two dangerous criminals*.",
       "**Comparativo**: adjetivos curtos + **-er** (*faster than*); longos com **more** (*more dangerous than*). **Superlativo**: **the + -est** ou **the "
       "most** (*the fastest, the most dangerous*).",
       "**Irregulares**: *good → better → the best*; *bad → worse → the worst*; *far → farther/further → the farthest/furthest*.",
       "**Igualdade**: *as ... as* (*as tall as*); **inferioridade**: *less ... than*."),

    h2("3. Advérbios (inglês)"),
    bl("Muitos se formam com **-ly**: *quick → quickly, careful → carefully, easy → easily*.",
       "Irregulares: *good → **well***; *fast → fast*; *hard → hard*. Atenção: ***hardly*** significa **quase não** (*I hardly know him*) e ***lately*** "
       "significa **ultimamente**.",
       "**Advérbios de frequência** (*always, usually, often, sometimes, rarely, seldom, never*) vêm **antes do verbo principal** e **depois do verbo to be**: "
       "*He **always** arrives early*; *She **is** **never** late*."),

    h2("4. Pronomes (inglês)"),
    tb(["Sujeito", "Objeto", "Adj. possessivo", "Pron. possessivo", "Reflexivo"], [0.18, 0.18, 0.22, 0.22, 0.2], [
        ("I", "me", "my", "mine", "myself"),
        ("you", "you", "your", "yours", "yourself / yourselves"),
        ("he / she / it", "him / her / it", "his / her / its", "his / hers / —", "himself / herself / itself"),
        ("we", "us", "our", "ours", "ourselves"),
        ("they", "them", "their", "theirs", "themselves"),
    ]),
    bl("O **adjetivo possessivo** vem **com** o substantivo (*This is **my** badge*); o **pronome possessivo** o **substitui** (*This badge is **mine***).",
       "*Its* (dele/dela, para coisas e animais) **não tem apóstrofo**; *it's* = *it is*.",
       "**Indefinidos**: *some* (afirmativas e ofertas), *any* (negativas e perguntas), *no* / *none*. *Much* (incontáveis) x *many* (contáveis); *little* x "
       "*few*. *Much money, many cars*."),
    trap("Pegadinha: whose x who's; their x there",
         "*Whose* = cujo, de quem; *who's* = *who is*. *Their* = deles; *there* = lá, há (*there is*); *they're* = *they are*."),

    h2("5. Espanhol"),
    h3("5.1 Artigos e substantivos"),
    bl("Artigos definidos: **el, la, los, las** e o **neutro lo**, que substantiva adjetivos: ***lo** importante* (o importante), ***lo** bueno*.",
       "Contrações: **a + el = al**; **de + el = del**. São as **únicas** contrações obrigatórias.",
       "Substantivos **femininos** iniciados por **a- ou ha- tônico** usam **el** no singular: ***el** agua, **el** arma, **el** águila*; no plural, *las "
       "aguas, las armas*. O adjetivo continua feminino: *el agua fría*.",
       "Plural: vogal + **s** (*casa → casas*); consoante + **es** (*ley → leyes, policía → policías, ciudad → ciudades*); **z → ces** (*lápiz → lápices, vez → "
       "veces*)."),
    h3("5.2 Pronomes e determinantes"),
    tb(["Sujeito", "Objeto direto", "Objeto indireto", "Possessivo"], [0.25, 0.25, 0.25, 0.25], [
        ("yo / tú", "me / te", "me / te", "mi(s), mío / tu(s), tuyo"),
        ("él, ella, **usted**", "lo, la", "le (**se** antes de lo/la)", "su(s), suyo"),
        ("nosotros / vosotros", "nos / os", "nos / os", "nuestro / vuestro"),
        ("ellos, ellas, **ustedes**", "los, las", "les (**se**)", "su(s), suyo"),
    ]),
    bl("**Usted/ustedes** (tratamento formal) levam o verbo na **3ª pessoa**: *¿Usted **tiene** documento?*",
       "Quando *le/les* vem antes de *lo, la, los, las*, vira **se**: *Le doy el informe → **Se lo** doy*.",
       "Pronomes átonos vêm **antes** do verbo conjugado (*Lo detuvieron*) e **depois, unidos**, no infinitivo, gerúndio e imperativo afirmativo (*detener**lo**, "
       "dí**melo***).",
       "Demonstrativos: **este** (perto de quem fala), **ese** (perto de quem ouve), **aquel** (longe de ambos)."),
    h3("5.3 Muy x mucho"),
    bl("**Muy** antes de **adjetivo e advérbio**: *muy rápido, muy lejos*.",
       "**Mucho** antes de **substantivo** (concorda: *mucha gente, muchos casos*) e depois de **verbo** (*trabaja mucho*).",
       "Exceções: usa-se **mucho** antes de *más, menos, mejor, peor, mayor, menor* (*mucho mejor, mucho más*)."),

    h2("6. Como o Cebraspe cobra"),
    bl("*Information, advice, evidence, news*: **incontáveis**.",
       "*A/an* pelo **som**: *an hour, a university*.",
       "Adjetivo inglês **não** vai para o plural.",
       "*My* + substantivo; *mine* sozinho.",
       "Espanhol: *el agua, el arma*; *lo* neutro; *al* e *del*.",
       "*Muy* + adjetivo; *mucho* + substantivo."),
]

QUIZ = quiz([
    ("C", "Em inglês, “information” é um substantivo incontável e, por isso, não admite a forma “informations”.", "A piece of information."),
    ("E", "Em inglês, o plural de “child” é “childs”.", "Children."),
    ("C", "Na frase “The police are looking for the suspect”, o verbo no plural está correto.", "Police leva verbo no plural."),
    ("E", "Em inglês, a expressão “an university” está correta, porque “university” começa com vogal.", "O som inicial é /ju/: a university."),
    ("C", "Em inglês, usa-se “an” em “an hour”, porque o h é mudo.", "Som de vogal."),
    ("E", "Em inglês, adjetivos concordam em número com o substantivo, como em “dangerous criminals” → “dangerouses criminals”.", "Adjetivos são invariáveis."),
    ("C", "Em espanhol, “lo” pode funcionar como artigo neutro, como em “lo importante”.", "Substantiva adjetivos."),
    ("E", "Em espanhol, a forma correta é “la agua”, por se tratar de substantivo feminino.", "El agua (a tônico)."),
    ("C", "Em espanhol, “a + el” forma a contração “al”.", "Também de + el = del."),
    ("C", "Em espanhol, o plural de “lápiz” é “lápices”.", "z → ces."),
    ("C", "O comparativo de superioridade de “good” é “better”, e o superlativo é “the best”.", "Irregular."),
    ("E", "Em inglês, o comparativo de “dangerous” é “dangerouser”.", "More dangerous."),
    ("C", "Na frase “I hardly slept last night”, “hardly” indica que a pessoa quase não dormiu.", "Hardly = quase não."),
    ("C", "Em inglês, advérbios de frequência como “always” costumam vir antes do verbo principal e depois do verbo “to be”.", "He always arrives; she is always late."),
    ("E", "Na frase “This badge is my”, o possessivo está corretamente empregado.", "This badge is mine."),
    ("E", "Em inglês, “its” e “it's” têm o mesmo significado.", "Its = dele (coisa); it's = it is."),
    ("E", "Em espanhol, “usted” exige o verbo na segunda pessoa do singular.", "Verbo na 3ª pessoa."),
    ("C", "Em espanhol, na frase “Se lo doy”, o “se” substitui o pronome “le” diante de “lo”.", "Le lo → se lo."),
    ("E", "Em espanhol, a forma correta é “mucho rápido”.", "Muy rápido."),
    ("C", "Em espanhol, a construção “mucho mejor” está correta.", "Exceção: mucho + mejor."),
], 20)

SOURCES = ["MURPHY, R. English Grammar in Use. Cambridge.", "REAL ACADEMIA ESPAÑOLA. Nueva gramática de la lengua española.", SRC_A]
