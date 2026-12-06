# -- coding: utf-8 --
"""Língua Estrangeira · Tempos e modos verbais; verbos regulares e irregulares — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-04"

MATERIAL = material(
    "le-tempos-02", "LE", TOPIC, "aprofundado",
    "Tempos e modos verbais; verbos regulares e irregulares", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_tempos_aprofundado", "Lingua_Estrangeira_Tempos_Verbais_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Tempos e modos", "verbais"],
    ["Presente, passado, perfeitos e futuro em inglês, verbos irregulares, verb patterns (gerúndio x infinitivo) e os",
     "modos indicativo, subjuntivo e imperativo em espanhol, com 20 questões no estilo Cebraspe."],
    [("01", "Presente e passado (inglês)", "simple e continuous"),
     ("02", "Perfeitos (inglês)", "present perfect x simple past; past perfect"),
     ("03", "Futuro (inglês)", "will, going to e present continuous"),
     ("04", "Irregulares e verb patterns", "-ing ou to + infinitivo"),
     ("05", "Espanhol", "indicativo, subjuntivo, imperativo e irregulares"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Tempos e modos verbais; verbos regulares e irregulares — Língua Estrangeira (inglês ou espanhol)",
    "Base: MURPHY, English Grammar in Use; REAL ACADEMIA ESPAÑOLA, Nueva gramática.", 90)

THEORY = [
    exam("Como estudar este material",
         "Em inglês, o ponto mais cobrado é a diferença entre **simple past** (tempo **terminado e definido**: *yesterday, in 2020, ago*) e **present perfect** "
         "(passado **sem tempo definido** ou que **chega até agora**: *ever, never, already, yet, since, for*). Depois vêm os **irregulares** e os **verb "
         "patterns**. Em espanhol, a banca cobra o **pretérito indefinido** (*canté, fui, tuve*), o **perfecto compuesto** (*he cantado*) e o **subjuntivo**."),

    h2("1. Presente e passado (inglês)"),
    tb(["Tempo", "Forma", "Uso", "Exemplo"], [0.2, 0.22, 0.28, 0.3], [
        ("**Simple present**", "verbo; **-s** na 3ª pessoa; *do/does*", "hábitos, verdades, rotinas", "*She patrols the area every day.*"),
        ("**Present continuous**", "*am/is/are* + **-ing**", "ação **em andamento**; planos combinados", "*They are interviewing the witness now.*"),
        ("**Simple past**", "**-ed** ou forma irregular; *did*", "ação **concluída** em tempo **definido**", "*The suspect escaped yesterday.*"),
        ("**Past continuous**", "*was/were* + **-ing**", "ação em andamento no passado, muitas vezes **interrompida**", "*I was driving when the radio rang.*"),
    ]),
    bl("Nas negativas e perguntas do simple present e do simple past, o auxiliar carrega o tempo e o verbo principal volta à **forma base**: *He **doesn't** "
       "work*; *Did she **call**?* (e não *Did she called?*).",
       "**Verbos de estado** (*know, believe, want, own, need, understand*) normalmente **não** vão para o continuous: *I know the answer* (e não *I am "
       "knowing*)."),

    h2("2. Tempos perfeitos (inglês)"),
    tb(["Tempo", "Forma", "Uso"], [0.24, 0.3, 0.46], [
        ("**Present perfect**", "*have/has* + **particípio**", "Passado **sem tempo definido**, experiência, ação que **continua** ou tem efeito no presente: *I have "
         "**never** been there*; *She has worked here **for** ten years / **since** 2016*"),
        ("**Present perfect continuous**", "*have/has been* + **-ing**", "Ação que começou no passado e **continua**, com ênfase na duração: *They have been "
         "searching for hours*"),
        ("**Past perfect**", "*had* + **particípio**", "Ação **anterior a outra** no passado: *When the police **arrived**, the thieves **had left***"),
        ("**Future perfect**", "*will have* + **particípio**", "Ação concluída **antes** de um momento futuro: *By June, we will have finished*"),
    ]),
    trap("Pegadinha: for x since; present perfect x simple past",
         "*For* + **período** (*for two years*); *since* + **ponto de início** (*since 2020, since Monday*). Com marcadores de tempo **terminado** (*yesterday, "
         "last week, in 2019, ago*), use o **simple past**: *I **saw** him yesterday* (e não *I have seen him yesterday*)."),

    h2("3. Futuro (inglês)"),
    bl("***Will*** + verbo: decisões **no momento da fala**, previsões, promessas: *I'll help you*.",
       "***Be going to*** + verbo: **planos** já decididos e previsões com **evidência**: *Look at the clouds, it's going to rain*.",
       "**Present continuous**: compromissos **marcados**: *I'm meeting the commander at 9*.",
       "**Simple present**: horários fixos (*The bus leaves at 6*)."),

    h2("4. Verbos irregulares e verb patterns"),
    tb(["Base", "Passado", "Particípio", "Base", "Passado", "Particípio"], [0.16, 0.17, 0.17, 0.16, 0.17, 0.17], [
        ("go", "went", "gone", "catch", "caught", "caught"),
        ("take", "took", "taken", "steal", "stole", "stolen"),
        ("see", "saw", "seen", "shoot", "shot", "shot"),
        ("write", "wrote", "written", "run", "ran", "run"),
        ("bring", "brought", "brought", "leave", "left", "left"),
        ("buy", "bought", "bought", "put / hit", "put / hit", "put / hit"),
    ]),
    tb(["Padrão", "Verbos", "Exemplo"], [0.22, 0.43, 0.35], [
        ("Verbo + **-ing**", "*enjoy, avoid, finish, mind, deny, admit, keep, suggest, consider*", "*He denied **stealing** the car.*"),
        ("Verbo + **to** + infinitivo", "*want, decide, plan, hope, refuse, agree, promise, need, manage*", "*She refused **to answer**.*"),
        ("Muda o sentido", "*stop, remember, forget, try*", "*He stopped **smoking*** (parou de fumar) x *He stopped **to smoke*** (parou para fumar)"),
        ("Preposição + **-ing**", "Depois de preposição, sempre **-ing**", "*He is accused **of robbing** a bank.*"),
    ]),

    h2("5. Espanhol"),
    h3("5.1 Modos e tempos do indicativo"),
    tb(["Tempo", "-ar (cantar)", "-er (comer)", "Uso"], [0.25, 0.2, 0.2, 0.35], [
        ("**Presente**", "canto, cantas, canta", "como, comes, come", "hábitos, presente"),
        ("**Pretérito perfecto compuesto**", "he cantado", "he comido", "passado ligado ao presente (*hoy, esta semana*); auxiliar **haber**"),
        ("**Pretérito indefinido**", "canté, cantaste, cantó", "comí, comiste, comió", "ação **concluída** em tempo **terminado** (*ayer, en 2020*)"),
        ("**Pretérito imperfecto**", "cantaba", "comía", "hábitos e descrições no passado"),
        ("**Futuro / condicional**", "cantaré / cantaría", "comeré / comería", "futuro / hipótese, cortesia"),
    ]),
    bl("O auxiliar dos tempos compostos é **haber** (*he visto, había salido*), e **não** *tener*: “**tenho visto**” em português (ação repetida) não "
       "corresponde a “*he visto*”.",
       "**Irregulares** frequentes no indefinido: *ser/ir → fui, fue*; *tener → tuve*; *estar → estuve*; *hacer → hice, **hizo***; *decir → dije*; *poder → "
       "pude*; *poner → puse*; *venir → vine*.",
       "**Ditongação** no presente: e → **ie** (*querer → quiero, cerrar → cierro*); o → **ue** (*poder → puedo, volver → vuelvo*); e → **i** (*pedir → "
       "pido*).",
       "**Particípios irregulares**: *hecho, dicho, escrito, visto, puesto, vuelto, roto, muerto, abierto*.",
       "**Gerúndio**: *cantando, comiendo, viviendo*; irregulares: *diciendo, durmiendo, leyendo, **yendo** (ir)*."),
    h3("5.2 Subjuntivo e imperativo"),
    bl("**Presente de subjuntivo**: -ar → **-e** (*cante*); -er/-ir → **-a** (*coma, viva*). Usado após expressões de desejo, dúvida, ordem e finalidade: "
       "*Quiero que **vengas***; *Es posible que **llueva***; *para que **entiendan***.",
       "**Imperfecto de subjuntivo**: *cantara* ou *cantase*; usado nas condicionais irreais: *Si **tuviera** tiempo, **iría*** (Se eu tivesse tempo, iria).",
       "**Imperativo**: afirmativo *¡Habla! ¡Hable usted!*; negativo usa o subjuntivo: *¡No **hables**!*. Pronomes unidos no afirmativo: *¡Dígamelo!*"),

    h2("6. Como o Cebraspe cobra"),
    bl("*Yesterday, ago, last*: **simple past**.",
       "*Ever, never, already, yet, for, since*: **present perfect**.",
       "Ação anterior a outra no passado: **past perfect**.",
       "*Enjoy, avoid, deny* + **-ing**; *want, decide, refuse* + **to**.",
       "Espanhol: auxiliar **haber**; *ayer* pede **indefinido**.",
       "*Si tuviera ... iría*: imperfeito do subjuntivo + condicional."),
]

QUIZ = quiz([
    ("C", "Na frase “She patrols the area every day”, o simple present indica uma ação habitual.", "Rotina."),
    ("E", "A frase “Did she called the station?” está gramaticalmente correta.", "Did she call...? O verbo volta à forma base."),
    ("C", "Na frase “I was driving when the radio rang”, o past continuous indica uma ação em andamento interrompida por outra.", "Uso típico."),
    ("E", "A frase “I am knowing the answer” é a forma usual de expressar conhecimento no momento presente.", "Know é verbo de estado: I know."),
    ("C", "Na frase “She has worked here since 2016”, o present perfect indica uma situação que começou no passado e continua no presente.", "Since + ponto de início."),
    ("E", "A frase “I have seen him yesterday” está correta, pois o present perfect pode ser usado com “yesterday”.", "Yesterday pede simple past."),
    ("C", "Em espanhol, o auxiliar dos tempos compostos é o verbo “haber”, como em “he visto”.", "Não tener."),
    ("E", "Em espanhol, a frase “Ayer he ido a la comisaría” é a forma padrão recomendada para ação ocorrida ontem.", "Ayer pede indefinido: ayer fui."),
    ("C", "Em espanhol, “hizo” é a forma do pretérito indefinido do verbo “hacer” na terceira pessoa do singular.", "Hice, hiciste, hizo."),
    ("C", "Na frase “When the police arrived, the thieves had left”, os ladrões saíram antes da chegada da polícia.", "Past perfect = anterioridade."),
    ("C", "Em inglês, usa-se “for” com períodos de tempo, como em “for ten years”.", "Since = ponto de início."),
    ("E", "Em “Look at those clouds! It's going to rain”, o “going to” expressa uma decisão tomada no momento da fala.", "Previsão com evidência."),
    ("C", "O passado e o particípio de “catch” são, ambos, “caught”.", "Irregular."),
    ("E", "O particípio de “steal” é “stealed”.", "Stolen."),
    ("C", "Na frase “He denied stealing the car”, o verbo “deny” é seguido de forma em -ing.", "Deny + -ing."),
    ("E", "Na frase “He stopped to smoke”, entende-se que ele deixou de fumar.", "Parou para fumar; deixou de fumar = stopped smoking."),
    ("C", "Em espanhol, o verbo “poder” sofre ditongação no presente: “yo puedo”.", "o → ue."),
    ("E", "Em espanhol, o particípio de “escribir” é “escribido”.", "Escrito."),
    ("C", "Em espanhol, na frase “Quiero que vengas”, “vengas” está no presente do subjuntivo.", "Desejo + que + subjuntivo."),
    ("E", "Em espanhol, o imperativo negativo de “hablar” (tú) é “¡No habla!”.", "¡No hables! (subjuntivo)."),
], 20)

SOURCES = ["MURPHY, R. English Grammar in Use. Cambridge.", "REAL ACADEMIA ESPAÑOLA. Nueva gramática de la lengua española.", SRC_A]
