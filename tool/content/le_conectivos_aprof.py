# -- coding: utf-8 --
"""Língua Estrangeira · Preposições, conjunções e orações condicionais e relativas — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-06"

MATERIAL = material(
    "le-conectivos-02", "LE", TOPIC, "aprofundado",
    "Preposições, conjunções e orações condicionais e relativas", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_conectivos_aprofundado", "Lingua_Estrangeira_Preposicoes_Conjuncoes_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Preposições, conjunções,", "condicionais e relativas"],
    ["Preposições de tempo e lugar, conectivos de adição, contraste, causa e conclusão, os quatro tipos de condicional,",
     "orações relativas em inglês e, em espanhol, preposições, conjunções, si condicional e relativos, com 20 questões."],
    [("01", "Preposições (inglês)", "at, on, in; preposições dependentes"),
     ("02", "Conjunções (inglês)", "adição, contraste, causa, conclusão e finalidade"),
     ("03", "Condicionais (inglês)", "zero, first, second, third e unless"),
     ("04", "Relativas (inglês)", "who, which, that, whose, where"),
     ("05", "Espanhol", "por x para, pero x sino, y/e, o/u, si, cuyo"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Preposições, conjunções e orações condicionais e relativas — Língua Estrangeira (inglês ou espanhol)",
    "Base: MURPHY, English Grammar in Use; REAL ACADEMIA ESPAÑOLA, Nueva gramática.", 85)

THEORY = [
    exam("Como estudar este material",
         "Os conectivos são a chave da **interpretação**: a banca pergunta se *however* pode ser trocado por *therefore* sem mudar o sentido (não pode). Nas "
         "**condicionais**, saiba montar e reconhecer os quatro tipos; nas **relativas**, a escolha do pronome e a diferença entre oração **restritiva** e "
         "**explicativa**. Em espanhol, **por x para**, **pero x sino** e a eufonia **y → e**, **o → u**."),

    h2("1. Preposições (inglês)"),
    tb(["Preposição", "Tempo", "Lugar"], [0.14, 0.43, 0.43], [
        ("**at**", "horas e momentos: *at 5 o'clock, at night, at noon, at the weekend* (britânico)", "ponto específico: *at the station, at the door, at home*"),
        ("**on**", "dias e datas: *on Monday, on May 5th, on Christmas Day*", "superfície: *on the table, on the wall, on the second floor*"),
        ("**in**", "meses, anos, estações, partes do dia: *in May, in 2026, in the morning*", "espaço fechado, cidade, país: *in the car, in Recife, in Brazil*"),
    ]),
    bl("Movimento: *into* (para dentro), *out of* (para fora), *through* (através de), *across* (de um lado ao outro), *towards* (em direção a).",
       "**Preposições dependentes**: *depend **on***, *interested **in***, *responsible **for***, *accused **of***, *charged **with***, *arrested **for***, *afraid "
       "**of***, *good **at***, *married **to***.",
       "*During* + substantivo (*during the night*); *for* + período (*for two hours*); *by* = até (prazo: *by Friday*); *until* = até (duração: *until Friday*)."),

    h2("2. Conjunções e conectivos (inglês)"),
    tb(["Ideia", "Conectivos", "Atenção"], [0.18, 0.47, 0.35], [
        ("**Adição**", "*and, also, moreover, furthermore, in addition, besides*", "*Besides* = além disso (≠ *beside*, ao lado de)"),
        ("**Contraste**", "*but, however, yet, although, though, even though, whereas, while, nevertheless*", "*Although* + oração"),
        ("**Concessão**", "*despite, in spite of*", "+ **substantivo** ou **-ing**"),
        ("**Causa**", "*because, since, as* (+ oração); *because of, due to* (+ substantivo)", "*Since* também indica **tempo** (desde)"),
        ("**Conclusão**", "*so, therefore, thus, hence, consequently, as a result*", ""),
        ("**Finalidade**", "*to, in order to* (+ verbo); *so that* (+ oração)", ""),
        ("**Condição**", "*if, unless* (= *if not*), *provided that, as long as, in case*", ""),
        ("**Tempo**", "*when, while, as soon as, until, before, after, once*", "Não se usa *will* depois de *when/as soon as* com valor futuro"),
    ]),

    h2("3. Orações condicionais (inglês)"),
    tb(["Tipo", "Estrutura", "Sentido", "Exemplo"], [0.12, 0.33, 0.2, 0.35], [
        ("**Zero**", "*if* + present, present", "verdade geral", "*If you heat ice, it melts.*"),
        ("**First**", "*if* + present, **will** + verbo", "situação **real/possível** no futuro", "*If he runs, we will catch him.*"),
        ("**Second**", "*if* + **past**, **would** + verbo", "hipótese **irreal** ou improvável no presente", "*If I **were** rich, I would travel.*"),
        ("**Third**", "*if* + **past perfect**, **would have** + particípio", "hipótese **irreal no passado** (arrependimento)", "*If we had arrived earlier, we would have caught him.*"),
    ]),
    bl("Na second conditional, usa-se ***were*** para todas as pessoas no registro formal: *If I were you, ...* (conselho).",
       "***Unless*** = *if not*: *You will be arrested **unless** you stop* (= *if you don't stop*).",
       "Inversão formal: *Had I known* = *If I had known*; *Should you need help* = *If you need help*."),

    h2("4. Orações relativas (inglês)"),
    tb(["Pronome", "Uso", "Exemplo"], [0.16, 0.38, 0.46], [
        ("**who**", "pessoas (sujeito ou objeto)", "*The man **who** robbed the bank was arrested.*"),
        ("**which**", "coisas e animais", "*The car **which** was stolen is blue.*"),
        ("**that**", "pessoas ou coisas, **só** em restritivas", "*The gun **that** they found was loaded.*"),
        ("**whose**", "posse (cujo)", "*The witness **whose** car was hit called us.*"),
        ("**where / when**", "lugar / tempo", "*The house **where** he lives*; *the day **when** it happened*"),
        ("**whom**", "pessoa como **objeto** (formal)", "*The officer **to whom** I spoke...*"),
    ]),
    bl("**Restritiva** (*defining*): identifica o termo, **sem vírgulas**, aceita *that*: *The officers **who** work at night get extra pay* (só os do turno da noite).",
       "**Explicativa** (*non-defining*): acrescenta informação, **entre vírgulas**, **não aceita that**: *My brother, **who** lives in Recife, is a police officer*.",
       "O pronome relativo **objeto** pode ser **omitido** na restritiva: *The man (who) I saw* — mas não o sujeito: *The man **who** called*."),

    h2("5. Espanhol"),
    bl("**Preposições**: *a, ante, bajo, con, contra, de, desde, en, entre, hacia, hasta, para, por, según, sin, sobre, tras*.",
       "**A** antes de **objeto direto de pessoa**: *Detuvieron **a**l sospechoso*; *Vi **a** María*.",
       "**Por**: causa, meio, agente da passiva, troca, lugar por onde (*por la calle*), tempo aproximado. **Para**: **finalidade**, destino, prazo, opinião "
       "(*para mí*). *Lo hice **por** ti* (por sua causa) x *Lo hice **para** ti* (destinado a você).",
       "**Pero** (mas, porém) x **sino** (mas sim, após negação): *No es policía, **sino** bombero*.",
       "**Eufonia**: **y → e** antes de palavra iniciada por *i-/hi-* (*padres **e** hijos*, *Francia **e** Italia*); **o → u** antes de *o-/ho-* (*siete **u** "
       "ocho*, *mujer **u** hombre*).",
       "Conjunções: *aunque* (embora), *sin embargo* (contudo), *porque* (porque), *pues / ya que* (pois, já que), *así que* (então), *mientras* (enquanto)."),
    tb(["Condicional (espanhol)", "Estrutura", "Exemplo"], [0.25, 0.35, 0.4], [
        ("Real", "*si* + presente, futuro/imperativo", "*Si llueve, cancelaremos la operación.*"),
        ("Irreal no presente", "*si* + **imperfecto de subjuntivo**, condicional", "*Si **tuviera** pruebas, lo **detendría**.*"),
        ("Irreal no passado", "*si* + pluscuamperfecto de subjuntivo, condicional compuesto", "*Si **hubiera** llegado antes, lo **habría** visto.*"),
    ]),
    bl("Depois de *si* condicional **não** se usa futuro nem presente de subjuntivo: *Si **llueve*** (e não *si lloverá*).",
       "**Relativos**: *que* (geral), *quien/quienes* (pessoas, inclusive após preposição: *la persona **con quien** hablé*), *el cual / la cual*, ***cuyo, "
       "cuya, cuyos, cuyas*** (concorda com o **possuído**: *el testigo **cuya** declaración...*), *donde* (lugar)."),

    h2("6. Como o Cebraspe cobra"),
    bl("*At* hora; *on* dia/data; *in* mês/ano.",
       "*However* = contraste; *therefore* = conclusão.",
       "*Unless* = *if not*.",
       "Second: *if* + passado, *would*; third: *had* + particípio, *would have*.",
       "*That* **não** entra em explicativa; *whose* = cujo.",
       "Espanhol: *para* = finalidade; *sino* após negação; *e* antes de *i-*; *cuyo* concorda com o possuído."),
]

QUIZ = quiz([
    ("C", "Em inglês, usa-se “on” antes de dias da semana, como em “on Monday”.", "At = hora; in = mês/ano."),
    ("E", "A frase “The meeting is in 5 o'clock” está correta.", "At 5 o'clock."),
    ("C", "Na frase “He was accused of robbery”, a preposição “of” é exigida por “accused”.", "Accused of."),
    ("E", "Os conectivos “however” e “therefore” podem ser trocados entre si sem alteração de sentido.", "Contraste x conclusão."),
    ("C", "Na frase “Despite the rain, the operation continued”, “despite” introduz uma ideia de concessão.", "Apesar da chuva."),
    ("E", "A frase “Although the rain, they continued” está gramaticalmente correta.", "Although + oração: although it was raining."),
    ("C", "Na frase “Since he lost his job, he has been depressed”, “since” pode indicar tempo ou causa, conforme o contexto.", "Desde que / já que."),
    ("C", "Em espanhol, a preposição “a” é usada antes de objeto direto de pessoa, como em “Detuvieron al sospechoso”.", "A personal."),
    ("E", "Em espanhol, na frase “Lo hice para ti”, a preposição indica causa ou motivo.", "Para = destinação, finalidade; por = causa."),
    ("C", "Em espanhol, na frase “No es policía, sino bombero”, “sino” introduz a informação que substitui a negada.", "Mas sim."),
    ("C", "A frase “If he runs, we will catch him” é exemplo de first conditional.", "If + present, will."),
    ("E", "A frase “If I were rich, I would travel” expressa uma situação real e provável.", "Second conditional: hipótese irreal."),
    ("C", "Na frase “If we had arrived earlier, we would have caught him”, fala-se de uma hipótese não realizada no passado.", "Third conditional."),
    ("C", "“You will be arrested unless you stop” equivale a “You will be arrested if you don't stop”.", "Unless = if not."),
    ("E", "Em inglês, o pronome relativo “which” é o mais indicado para retomar pessoas.", "Para pessoas: who."),
    ("C", "Na frase “The witness whose car was hit called the police”, “whose” indica posse.", "Cujo."),
    ("E", "A frase “My brother, that lives in Recife, is a police officer” está correta.", "Explicativa não aceita that: who."),
    ("E", "Em espanhol, a forma correta é “Francia y Italia”.", "Eufonia: Francia e Italia."),
    ("C", "Em espanhol, a frase “Si tuviera pruebas, lo detendría” expressa uma hipótese irreal no presente.", "Imperfeito do subjuntivo + condicional."),
    ("E", "Em espanhol, “cuyo” concorda em gênero e número com o possuidor.", "Concorda com o possuído."),
], 20)

SOURCES = ["MURPHY, R. English Grammar in Use. Cambridge.", "REAL ACADEMIA ESPAÑOLA. Nueva gramática de la lengua española.", SRC_A]
