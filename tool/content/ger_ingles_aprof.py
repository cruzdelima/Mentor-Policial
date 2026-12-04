# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Língua estrangeira: inglês (interpretação) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "GER-03"

TEXT1 = ("**Texto 1**\n"
         "Every year, thousands of people are injured on federal highways because drivers ignore basic safety rules. According to recent "
         "reports, speeding and drunk driving remain the leading causes of fatal crashes. However, experts argue that enforcement alone "
         "cannot solve the problem. They claim that education campaigns, better road design and stricter penalties should work together.\n"
         "Since last year, patrol officers have been using portable breathalyzers that deliver results in seconds. Drivers who refuse the "
         "test may still be fined and have their licenses suspended. Although some motorists complain about the checkpoints, surveys suggest "
         "that most citizens support them. As one officer put it, “Our goal is not to punish people, but to make sure everyone gets home "
         "safely.”\n*Texto inédito, escrito para o Taticum.*")

TEXT2 = ("**Texto 2**\n"
         "Road crashes are now one of the main causes of death among young people worldwide. In many countries, the number of motorcycles "
         "has grown faster than the infrastructure needed to accommodate them. As a result, riders often share narrow lanes with heavy "
         "trucks, which increases the risk of serious injuries. Wearing a certified helmet reduces the chance of death considerably, yet many "
         "riders still travel without one, especially on short trips. Authorities believe that the problem will not disappear unless helmet "
         "laws are strictly enforced and affordable helmets become widely available.\n*Texto inédito, escrito para o Taticum.*")

MATERIAL = material(
    "ger-ingles-02", "GER", TOPIC, "aprofundado",
    "Língua estrangeira: inglês (interpretação)", "Conhecimentos Gerais e Ética · Língua estrangeira",
    "lingua_inglesa_aprofundado", "Lingua_Inglesa_APROFUNDADO.pdf",
    "Língua estrangeira  ·  Inglês",
    ["Inglês:", "interpretação de textos"],
    ["Estratégias de leitura, cognatos e falsos cognatos, grupos nominais, tempos verbais, voz passiva,",
     "modais, conectivos, referência e phrasal verbs, com 20 questões no estilo Cebraspe."],
    [("01", "Estratégias de leitura", "skimming, scanning, cognatos e contexto"),
     ("02", "Falsos cognatos", "as armadilhas de vocabulário mais cobradas"),
     ("03", "Grupos nominais e referência", "núcleo à direita, genitivo e pronomes"),
     ("04", "Verbos", "tempos, voz passiva e modais"),
     ("05", "Conectivos e afixos", "contraste, concessão, conclusão e condição"),
     ("06", "Questões", "10 de gramática e 10 sobre dois textos inéditos")],
    "Tópico do edital: Língua estrangeira: inglês ou espanhol (interpretação) — Conhecimentos Gerais e Ética",
    "Base: edital PRF 2021 (compreensão de textos e itens gramaticais relevantes para o sentido); textos e itens inéditos.", 100)

THEORY = [
    exam("Como estudar este material",
         "No último concurso da PRF, o candidato escolheu **inglês ou espanhol**, e o edital cobrou **compreensão de textos** e **itens "
         "gramaticais relevantes para o sentido**. O Cebraspe traz um texto curto (notícia, relatório, campanha) e itens **em português**: "
         "“de acordo com o texto”, “o termo X poderia ser substituído por Y”, “a palavra X refere-se a”. Você **não** precisa falar inglês; "
         "precisa **ler com precisão** e conhecer as armadilhas de vocabulário e de conectivos."),

    h2("1. Estratégias de leitura"),
    bl("**Leia os itens antes do texto**: eles dizem o que procurar.",
       "**Skimming**: leitura rápida para captar a ideia geral (título, primeira e última frases de cada parágrafo).",
       "**Scanning**: busca de uma informação específica (número, nome, data, palavra do item).",
       "**Cognatos**: palavras parecidas com o português e de mesmo sentido (accident, police, federal, important). Use-os como apoio.",
       "**Contexto**: deduza a palavra desconhecida pelo que vem antes e depois; a banca raramente cobra vocabulário raro sem pista.",
       "**Cuidado com extrapolação**: o item pode ser verdadeiro no mundo real e **errado segundo o texto**. Julgue sempre pelo que está escrito.",
       "**Palavras absolutas** no item (sempre, nunca, apenas, todos) costumam indicar erro se o texto for mais nuançado (some, may, often)."),

    h2("2. Falsos cognatos"),
    tb(["Palavra", "Significa", "Não significa"], [0.24, 0.38, 0.38], [
        ("**actually**", "na verdade, de fato", "atualmente (nowadays, currently)"),
        ("**eventually**", "finalmente, por fim", "eventualmente (occasionally)"),
        ("**pretend**", "fingir", "pretender (intend)"),
        ("**push**", "empurrar", "puxar (pull)"),
        ("**injury**", "lesão, ferimento", "injúria (insult)"),
        ("**policy**", "política, diretriz", "polícia (police)"),
        ("**realize**", "perceber, dar-se conta", "realizar (carry out, accomplish)"),
        ("**attend**", "comparecer, frequentar", "atender (answer, assist)"),
        ("**assist**", "ajudar", "assistir (watch)"),
        ("**exquisite**", "requintado, refinado", "esquisito (strange, weird)"),
        ("**library**", "biblioteca", "livraria (bookstore)"),
        ("**parents**", "pais", "parentes (relatives)"),
        ("**prejudice**", "preconceito", "prejuízo (damage, loss)"),
        ("**sensible**", "sensato", "sensível (sensitive)"),
        ("**resume**", "retomar, recomeçar", "resumir (summarize)"),
        ("**data**", "dados", "data (date)"),
    ]),

    h2("3. Grupos nominais e referência"),
    bl("Em inglês, os modificadores vêm **antes** do substantivo, e o **núcleo** fica **no fim** do grupo. Leia **da direita para a esquerda**: "
       "**federal highway police officers** = **policiais** (núcleo) da polícia rodoviária federal.",
       "**Genitivo 's**: **the driver's license** = a habilitação **do motorista**; **the officers' report** = o relatório **dos policiais**.",
       "**Referência pronominal**: **it** (singular, coisa), **they/them** (plural), **who** (pessoas), **which** (coisas ou a ideia anterior "
       "inteira), **whose** (cujo), **that** (pessoas ou coisas). A banca pergunta “a que se refere o pronome”: volte e teste a substituição.",
       "**Which** depois de vírgula pode retomar **a oração inteira**: *riders share lanes with trucks, which increases the risk* = **o fato** de "
       "dividirem as faixas aumenta o risco."),

    h2("4. Verbos: tempos, voz passiva e modais"),
    tb(["Tempo", "Forma", "Uso"], [0.24, 0.3, 0.46], [
        ("**Simple present**", "drive / drives", "Fatos, hábitos, verdades gerais"),
        ("**Present continuous**", "is driving", "Ação em andamento"),
        ("**Simple past**", "drove, stopped", "Ação concluída no passado"),
        ("**Present perfect**", "has increased", "Passado com **relação com o presente** (resultado, experiência); com **since/for**"),
        ("**Present perfect continuous**", "have been using", "Ação que **começou no passado e continua**"),
        ("**Past perfect**", "had left", "Passado anterior a outro passado"),
        ("**Future**", "will / be going to", "Previsão, decisão, plano"),
    ]),
    bl("**Voz passiva** (**be + particípio**) é comum em notícias: *Drivers **were stopped** by the police* = os motoristas **foram parados** pela "
       "polícia. O **sujeito** (drivers) **sofre** a ação; o **agente** (the police) vem com **by**.",
       "**Particípios irregulares** frequentes: driven, caught, found, held, seized (apreendido), given, taken, shot."),
    tb(["Modal", "Sentido"], [0.22, 0.78], [
        ("**can / could**", "Capacidade, permissão, possibilidade"),
        ("**may / might**", "Possibilidade (might, mais remota); may também é permissão formal"),
        ("**must**", "**Obrigação** forte ou **dedução** lógica (he must be tired = ele deve estar cansado)"),
        ("**have to**", "Obrigação externa"),
        ("**should / ought to**", "Conselho, recomendação"),
        ("**would**", "Condicional (faria), pedido educado, hábito no passado"),
    ]),

    h2("5. Conectivos, afixos e phrasal verbs"),
    tb(["Ideia", "Conectivos"], [0.22, 0.78], [
        ("**Contraste**", "**however**, but, yet (no sentido de no entanto), **nevertheless**, whereas (ao passo que), while, on the other hand"),
        ("**Concessão**", "**although**, though, **even though**, despite / in spite of (+ substantivo)"),
        ("**Adição**", "and, also, **moreover**, **furthermore**, in addition, besides, as well as"),
        ("**Causa**", "because, **since**, as, due to, because of"),
        ("**Conclusão / consequência**", "**therefore**, **thus**, hence, so, consequently, as a result"),
        ("**Condição**", "if, **unless** (**a menos que**, se não), provided that, as long as"),
        ("**Finalidade**", "to, in order to, so that"),
    ]),
    bl("**Prefixos**: un-, in-, im-, dis- (negação: unsafe, illegal, disagree); mis- (erro: misunderstand); over- (excesso: overload); "
       "under- (insuficiência); re- (repetição).",
       "**Sufixos**: **-less** (sem: careless = descuidado, helmetless); **-ful** (cheio de: careful); -ly (advérbio); -ness e -ment "
       "(substantivo); -er/-or (agente: driver, inspector).",
       "**Phrasal verbs** de trânsito e polícia: **pull over** (encostar, parar o veículo), **slow down** (reduzir a velocidade), **speed up** "
       "(acelerar), **run over** (atropelar), **break down** (quebrar, pifar), **carry out** (realizar), **find out** (descobrir), **look for** "
       "(procurar), **set up** (montar, instalar), **turn off** (desligar), **give up** (desistir)."),
    trap("Pegadinha: yet e since",
         "**Yet** pode ser “ainda” (not yet) ou “no entanto” (…, yet many riders…). **Since** pode ser “desde” (since last year) ou “já que” "
         "(since it was late). Decida pelo **contexto**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Compreensão**: o item resume uma ideia do texto; confira cada detalhe (quem, quanto, sempre ou às vezes).",
       "**Substituição de conectivos**: however por nevertheless (sim); however por therefore (não); although por even though (sim).",
       "**Referência**: a que termo se refere it, they, which.",
       "**Vocabulário**: falsos cognatos (actually, injury, policy, pretend).",
       "**Verbos**: present perfect liga passado e presente; voz passiva tem o agente com by.",
       "**Modais**: must = obrigação ou dedução; may/might = possibilidade; should = conselho."),
]

QUIZ = quiz([
    ("C", "A palavra actually significa na verdade, e não atualmente.", "Falso cognato clássico."),
    ("E", "O verbo pretend significa pretender.", "Significa fingir; pretender é intend."),
    ("C", "No grupo nominal federal highway police officers, o núcleo é officers.", "Em inglês, o núcleo fica no fim do grupo."),
    ("E", "O modal must expressa apenas possibilidade remota.", "Expressa obrigação forte ou dedução lógica."),
    ("C", "Therefore e thus são conectivos que introduzem conclusão.", "Equivalem a portanto, assim."),
    ("E", "Na frase Drivers were stopped by the police, o agente da ação verbal é drivers.", "É the police; drivers é o sujeito paciente."),
    ("C", "O phrasal verb pull over significa encostar o veículo, parar.", "Ex.: The officer told him to pull over."),
    ("E", "O conectivo unless equivale a porque.", "Significa a menos que, se não."),
    ("C", "Em The number of crashes has increased, o present perfect relaciona um fato passado com o presente.", "Uso do present perfect."),
    ("E", "O sufixo -less, em careless, indica excesso.", "Indica ausência: careless = descuidado."),
    ("C", "De acordo com o texto 1, o excesso de velocidade e a embriaguez ao volante continuam sendo as principais causas de sinistros fatais.",
     "“speeding and drunk driving remain the leading causes of fatal crashes”.", TEXT1),
    ("E", "No primeiro parágrafo do texto 1, o conectivo However introduz uma conclusão e poderia ser substituído por Therefore sem prejuízo do "
     "sentido.", "However marca contraste; Therefore marca conclusão."),
    ("C", "No texto 1, a forma verbal have been using indica uma ação que começou no passado e continua no presente.",
     "Present perfect continuous, reforçado por since last year."),
    ("E", "Infere-se do texto 1 que os motoristas que se recusam a fazer o teste ficam livres de qualquer punição.",
     "O texto diz que eles may still be fined and have their licenses suspended."),
    ("C", "No texto 1, o conectivo Although poderia ser substituído por Even though sem alteração do sentido do período.",
     "Ambos expressam concessão (embora)."),
    ("C", "Segundo o texto 2, o número de motocicletas cresceu mais rapidamente que a infraestrutura necessária para acomodá-las.",
     "“has grown faster than the infrastructure needed to accommodate them”.", TEXT2),
    ("E", "No texto 2, o pronome which, em which increases the risk, refere-se apenas a heavy trucks.",
     "Retoma a situação descrita: o fato de os motociclistas dividirem faixas estreitas com caminhões."),
    ("C", "No texto 2, a palavra injuries tem o sentido de lesões, ferimentos.", "Falso cognato: não é injúrias."),
    ("E", "No texto 2, o vocábulo yet foi empregado com sentido temporal, equivalente a ainda.",
     "Em “..., yet many riders still travel without one”, yet significa no entanto."),
    ("E", "O último período do texto 2 afirma que o problema desaparecerá mesmo que as leis sobre capacete não sejam rigorosamente aplicadas.",
     "Unless: o problema não desaparecerá a menos que as leis sejam aplicadas."),
], 20)

SOURCES = ["Gramática e leitura instrumental em língua inglesa; textos e itens inéditos, escritos para o Taticum.", SRC_A]
