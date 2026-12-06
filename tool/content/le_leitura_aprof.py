# -- coding: utf-8 --
"""Língua Estrangeira (inglês ou espanhol) · Leitura e compreensão de textos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-01"

TEXT_EN = ("**Community policing in small towns**\n"
           "In many small towns, police officers are no longer seen only as law enforcers. Over the last two decades, departments have adopted "
           "community policing, a strategy that encourages officers to build long-term relationships with residents. Instead of simply responding to "
           "calls, officers attend neighborhood meetings, visit schools and work with local businesses to identify problems before they turn into crimes. "
           "Supporters argue that this approach increases trust and makes people more willing to report suspicious activity. However, critics point out "
           "that it requires more staff and time, which smaller departments often lack. Despite these limitations, several studies suggest that towns "
           "that invest in community policing tend to see a gradual decline in property crime.\n"
           "(Texto inédito, escrito para o Taticum.)")

TEXT_ES = ("**La prevención empieza en la escuela**\n"
           "En varias ciudades latinoamericanas, la policía ha puesto en marcha programas de prevención en las escuelas. Los agentes visitan las aulas "
           "una vez por semana y hablan con los alumnos sobre temas como el acoso escolar, el consumo de drogas y la seguridad en internet. Según los "
           "organizadores, el objetivo no es vigilar a los jóvenes, sino acercarlos a las instituciones. Aunque los resultados todavía son preliminares, "
           "los docentes afirman que los estudiantes se sienten más cómodos para pedir ayuda cuando tienen algún problema.\n"
           "(Texto inédito, escrito para o Taticum.)")

MATERIAL = material(
    "le-leitura-02", "LE", TOPIC, "aprofundado",
    "Leitura e compreensão de textos", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_leitura_aprofundado", "Lingua_Estrangeira_Leitura_Compreensao_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Leitura e compreensão", "de textos"],
    ["Estratégias de leitura (skimming, scanning, cognatos, inferência), referência pronominal, marcadores do discurso",
     "e dois textos inéditos, um em inglês e um em espanhol, com 20 questões no estilo Cebraspe."],
    [("01", "Estratégias de leitura", "skimming, scanning, cognatos e palavras-chave"),
     ("02", "Referência e coesão", "a que termo o pronome se refere"),
     ("03", "Marcadores do discurso", "adição, contraste, causa e conclusão"),
     ("04", "Texto em inglês", "community policing"),
     ("05", "Texto em espanhol", "prevenção nas escolas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Leitura e compreensão de textos — Língua Estrangeira (inglês ou espanhol)",
    "Base: textos inéditos escritos para o Taticum; gramáticas de referência (Murphy; Real Academia Española).", 70)

THEORY = [
    exam("Como estudar este material",
         "O candidato escolhe **inglês ou espanhol**: estude a parte da sua língua e use a outra só como reforço. As questões de leitura pedem a **ideia "
         "principal**, uma **informação específica**, o **sentido de uma palavra no contexto** e o **referente de um pronome**. A técnica é sempre a mesma: "
         "leia primeiro as perguntas, localize o trecho no texto e **releia a frase inteira** antes de responder."),

    h2("1. Estratégias de leitura"),
    tb(["Estratégia", "Como usar"], [0.25, 0.75], [
        ("**Skimming**", "Leitura **rápida** para captar a **ideia geral**: título, primeiro e último períodos de cada parágrafo"),
        ("**Scanning**", "Busca de uma **informação específica** (data, número, nome) sem ler tudo"),
        ("**Cognatos**", "Palavras parecidas com o português e de mesmo sentido: *strategy*, *problem*, *community*; *prevención*, *institución*"),
        ("**Falsos cognatos**", "Parecidas, mas de **sentido diferente**: *actually* (na verdade), *pretend* (fingir); *exquisito* (delicioso), *oficina* (escritório)"),
        ("**Palavras-chave e repetidas**", "Mostram o **tema** do texto"),
        ("**Inferência**", "Deduzir o sentido de uma palavra desconhecida pelo **contexto** e pela **classe gramatical**"),
        ("**Pistas tipográficas**", "Títulos, números, datas, aspas, negrito e a **fonte** do texto"),
    ]),
    trap("Pegadinha: extrapolação",
         "A alternativa errada costuma dizer **mais** do que o texto diz (“sempre”, “todos”, “comprova”) ou trazer uma informação **verdadeira no mundo** que o "
         "texto **não menciona**. Responda só com base no texto."),

    h2("2. Referência e coesão"),
    bl("Pronomes retomam termos já citados: em inglês, *it*, *they*, *this*, *which*, *who*; em espanhol, *lo*, *la*, *los*, *les*, *que*, *quien*, *cuyo*.",
       "Para achar o referente, **substitua** o pronome pelo termo candidato e veja se a frase mantém o sentido. Ex.: “critics point out that **it** requires "
       "more staff” → **it** = *this approach* (o policiamento comunitário).",
       "Em espanhol, os pronomes átonos vêm **antes** do verbo conjugado e **unidos** ao infinitivo, ao gerúndio e ao imperativo afirmativo: “acercar**los**” "
       "= aproximar **os jovens**."),

    h2("3. Marcadores do discurso"),
    tb(["Função", "Inglês", "Espanhol"], [0.2, 0.4, 0.4], [
        ("**Adição**", "*and, also, moreover, furthermore, in addition, besides*", "*y (e), además, también, asimismo*"),
        ("**Contraste**", "*but, however, although, though, despite, nevertheless, whereas*", "*pero, sin embargo, aunque, no obstante, sino*"),
        ("**Causa**", "*because, since, as, due to, because of*", "*porque, ya que, puesto que, debido a*"),
        ("**Conclusão / consequência**", "*so, therefore, thus, hence, consequently*", "*así que, por lo tanto, por eso, por consiguiente*"),
        ("**Exemplo**", "*for example, for instance, such as*", "*por ejemplo, como*"),
        ("**Alternativa à ideia anterior**", "*instead of* (em vez de), *rather than*", "*en lugar de, en vez de*"),
    ]),
    trap("Pegadinha: sino x si no; despite x although",
         "Em espanhol, **sino** corrige uma negação (“no es vigilar, **sino** acercar” = não é vigiar, **mas sim** aproximar); **si no** é “se não”. Em inglês, "
         "**despite** e **in spite of** pedem **substantivo ou -ing** (*despite these limitations*); **although** pede **oração** (*although it is expensive*)."),

    h2("4. Texto em inglês"),
    p(TEXT_EN),
    tb(["Expressão do texto", "Sentido"], [0.4, 0.6], [
        ("*no longer*", "não mais"),
        ("*law enforcers*", "aplicadores da lei, agentes de fiscalização"),
        ("*long-term relationships*", "relações de longo prazo"),
        ("*instead of simply responding to calls*", "**em vez de** apenas atender a chamados"),
        ("*turn into crimes*", "**transformar-se** em crimes"),
        ("*willing to report*", "**dispostos** a denunciar"),
        ("*point out*", "salientam, apontam"),
        ("*which smaller departments often lack*", "que os departamentos menores muitas vezes **não têm** (*lack* = carecer de)"),
        ("*a gradual decline in property crime*", "uma **queda gradual** nos crimes contra o patrimônio"),
    ]),

    h2("5. Texto em espanhol"),
    p(TEXT_ES),
    tb(["Expressão do texto", "Sentido"], [0.4, 0.6], [
        ("*ha puesto en marcha*", "**pôs em prática**, implantou"),
        ("*las aulas*", "as **salas de aula** (falso cognato)"),
        ("*acoso escolar*", "**bullying** (assédio escolar)"),
        ("*no es vigilar ... sino acercarlos*", "não é vigiar, **mas sim** aproximá-los"),
        ("*aunque*", "**embora**"),
        ("*todavía*", "**ainda**"),
        ("*los docentes*", "os **professores**"),
        ("*pedir ayuda*", "pedir **ajuda**"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Responda **com base no texto**, não no seu conhecimento prévio.",
       "Desconfie de **generalizações** (“sempre”, “todos”).",
       "Ache o referente **substituindo** o pronome.",
       "*However*, *although*, *sin embargo*, *aunque*: **contraste**.",
       "*Therefore*, *thus*, *por lo tanto*: **conclusão**."),
]

QUIZ = quiz([
    ("C", "De acordo com o texto em inglês, o policiamento comunitário incentiva os policiais a construir relações de longo prazo com os moradores.", "“build long-term relationships with residents”."),
    ("E", "Segundo o texto em inglês, no policiamento comunitário os policiais limitam-se a responder a chamados.", "“Instead of simply responding to calls”."),
    ("C", "No texto em inglês, a expressão “no longer” poderia ser traduzida por “não mais”.", "Sentido."),
    ("C", "No texto em inglês, o termo “However” introduz uma ideia de contraste em relação ao que foi dito antes.", "Apresenta as críticas."),
    ("C", "No texto em inglês, o pronome “it”, em “it requires more staff and time”, refere-se à abordagem do policiamento comunitário.", "“this approach”."),
    ("E", "No texto em inglês, o verbo “lack” tem sentido equivalente a “possuir em abundância”.", "Lack = carecer de, não ter."),
    ("C", "Segundo o texto em espanhol, os agentes visitam as escolas semanalmente.", "“una vez por semana”."),
    ("C", "No texto em espanhol, “aulas” corresponde, em português, a “salas de aula”.", "Falso cognato."),
    ("E", "De acordo com o texto em espanhol, o objetivo principal do programa é vigiar os jovens.", "“no es vigilar a los jóvenes, sino acercarlos”."),
    ("C", "No texto em espanhol, “sino” introduz uma ideia que substitui a negada anteriormente.", "Não é X, mas sim Y."),
    ("C", "Infere-se do texto em inglês que departamentos menores podem ter dificuldade para adotar o policiamento comunitário.", "Faltam pessoal e tempo."),
    ("E", "O texto em inglês afirma que o policiamento comunitário elimina imediatamente os crimes contra o patrimônio.", "Fala em queda gradual, segundo estudos."),
    ("C", "No texto em inglês, “willing to report” significa “dispostos a denunciar”.", "Willing = disposto."),
    ("E", "No texto em inglês, “Despite these limitations” tem sentido de causa.", "Tem sentido de concessão (apesar de)."),
    ("C", "A estratégia de leitura em que se procura uma informação específica, como uma data, sem ler todo o texto, é denominada scanning.", "Skimming = ideia geral."),
    ("E", "A palavra inglesa “actually” é cognata verdadeira de “atualmente”.", "Significa “na verdade”."),
    ("C", "No texto em espanhol, “Aunque” pode ser traduzido por “embora”.", "Conjunção concessiva."),
    ("E", "No texto em espanhol, “todavía” significa “contudo”.", "Significa “ainda”."),
    ("E", "O texto em espanhol afirma que os resultados do programa já são definitivos.", "“todavía son preliminares”."),
    ("C", "No texto em espanhol, o pronome “los”, em “acercarlos”, refere-se aos jovens.", "Aproximá-los = aproximar os jovens."),
], 20)

SOURCES = ["Textos inéditos escritos para o Taticum.", "MURPHY, R. English Grammar in Use. Cambridge.",
           "REAL ACADEMIA ESPAÑOLA. Nueva gramática de la lengua española.", SRC_A]
