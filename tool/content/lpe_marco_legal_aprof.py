# -- coding: utf-8 --
"""Legislação Penal Especial · Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:marco-legal-do-combate-ao-crime-organizado-lei-1"

MATERIAL = material(
    "lpe-marco-legal-02", "LPE", TOPIC, "aprofundado",
    "Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026)", "Legislação Penal Especial · Crime organizado",
    "legislacao_penal_marco_legal_aprofundado", "Legislacao_Penal_Marco_Legal_Crime_Organizado_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 15.358/2026 (Lei Raul Jungmann)",
    ["Marco Legal do Combate", "ao Crime Organizado"],
    ["Organização criminosa ultraviolenta, crimes de domínio social estruturado e de favorecimento, vedações,",
     "inquérito e prazos, execução penal, medidas patrimoniais e alterações em outras leis, com 20 questões."],
    [("01", "Objeto e definições", "facção, grupo paramilitar e milícia privada"),
     ("02", "Domínio social estruturado", "condutas, pena de 20 a 40 anos, aumentos e vedações"),
     ("03", "Favorecimento", "condutas de apoio e pena de 12 a 20 anos"),
     ("04", "Investigação e processo", "prazos do inquérito, custódia, varas colegiadas"),
     ("05", "Execução e patrimônio", "progressão, presídio federal, bloqueio e perdimento"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026) — Legislação Penal Especial",
    "Base: Lei 15.358/2026 (publicada em 25/3/2026; vetados o § 3º do art. 2º e o art. 43); Lei 8.072/1990; LEP, art. 112.", 90)

THEORY = [
    exam("Como estudar este material",
         "Lei **nova** (março de 2026) e, por isso, muito provável na prova. A banca vai cobrar os **números**: facção com **3 ou mais pessoas**, domínio social "
         "estruturado com **20 a 40 anos**, favorecimento com **12 a 20 anos**, inquérito de **90 dias (preso)** e **270 dias (solto)**, e a progressão de **70% a "
         "85%** nos hediondos. Também cobra que os crimes da lei são **hediondos** e as **vedações** (anistia, graça, indulto, fiança e livramento condicional)."),

    h2("1. Objeto e definições"),
    p("A Lei 15.358/2026, chamada **Lei Raul Jungmann**, institui o **Marco Legal do Combate ao Crime Organizado**: define e pune as condutas de **organizações "
      "criminosas ultraviolentas, grupos paramilitares e milícias privadas** que, com violência ou grave ameaça, atentam contra a paz pública, a segurança "
      "coletiva ou as instituições, e altera diversas leis penais e processuais."),
    key("Organização criminosa ultraviolenta (facção criminosa)",
        "Agrupamento de **3 ou mais pessoas** que emprega **violência, grave ameaça ou coação** para **impor controle territorial ou social**, **intimidar** "
        "populações ou autoridades ou **atacar serviços essenciais**. Grupos paramilitares e milícias privadas seguem o **mesmo regime**."),
    tb(["Figura", "Mínimo de pessoas", "Fonte"], [0.4, 0.2, 0.4], [
        ("**Associação criminosa**", "**3**", "CP, art. 288"),
        ("**Organização criminosa**", "**4**", "Lei 12.850/2013"),
        ("**Organização criminosa ultraviolenta** (facção)", "**3**", "Lei 15.358/2026"),
    ]),

    h2("2. Crime de domínio social estruturado (art. 2º)"),
    p("Pune com **reclusão de 20 a 40 anos**, **sem prejuízo** das penas dos demais crimes, o integrante de facção, grupo paramilitar ou milícia que pratica uma "
      "das **dez condutas** do artigo, entre elas: **impor controle territorial ou social** pela violência; usar **armas ou explosivos** contra a paz pública; "
      "**obstruir a atuação policial**; atacar **instituições financeiras**, **estabelecimentos prisionais**, meios de **transporte**, aeroportos e **serviços "
      "essenciais**; e atacar **sistemas informáticos** públicos."),
    tb(["Regra", "Conteúdo"], [0.27, 0.73], [
        ("**Aumentos** (§ 1º)", "De **2/3 até o dobro** em 11 hipóteses, como **liderança** ou **financiamento**, vítimas vulneráveis, participação de **criança ou "
         "adolescente**, **funcionário público**, infiltração no setor público, **arma de uso restrito**, conexão **transnacional**, uso de **drones**"),
        ("**Atos preparatórios** (§ 5º)", "Punidos com a pena do crime consumado **reduzida de 1/3 a 1/2**"),
        ("**Vedações** (§ 4º)", "**Anistia, graça, indulto, fiança e livramento condicional**"),
        ("**Outras regras**", "Sem **auxílio-reclusão** para os dependentes; **líderes** cumprem pena em **presídio federal de segurança máxima**"),
    ]),
    trap("Pegadinha: atos preparatórios puníveis",
         "Em regra, a preparação não é punida (CP, art. 14). Aqui, por **exceção expressa**, os atos preparatórios do domínio social estruturado são punidos, com "
         "redução de **1/3 a 1/2** (como ocorre no terrorismo, Lei 13.260/2016)."),

    h2("3. Favorecimento ao domínio social estruturado (art. 3º)"),
    p("Pune com **reclusão de 12 a 20 anos** e multa quem, sem praticar as condutas do art. 2º, **apoia** a facção: **fundar ou aderir** a ela, **incitar** por "
      "mensagens, **fornecer armas ou explosivos**, **ceder local** e **fornecer informações** de apoio, entre outras condutas."),
    bl("Os crimes de **domínio social estruturado** e de **favorecimento** são **hediondos** (Lei 8.072/1990, art. 1º, parágrafo único, VIII).",
       "O **homicídio** praticado por integrante dessas organizações passa a ter pena de **20 a 40 anos** (CP, art. 121, § 2º-D).",
       "Crimes de **drogas** praticados por integrante: pena **em dobro** (Lei 11.343/2006, art. 40-A). Crimes do **Estatuto do Desarmamento** (arts. 12, 14 e 16) "
       "nesse contexto: **+2/3** (Lei 10.826/2003, art. 21-A)."),

    h2("4. Investigação e processo"),
    tb(["Regra", "Conteúdo"], [0.27, 0.73], [
        ("**Inquérito** (art. 5º)", "**90 dias** com o investigado **preso** e **270 dias** com ele **solto**, prorrogáveis por **igual período**"),
        ("**Prazos de decisão**", "Juiz em **15 dias**; MP em **5 dias**; em urgência, **24 horas**. O descumprimento de prazos **não gera soltura automática**"),
        ("**Prisão preventiva**", "Integrar essas organizações é fundamento suficiente para a preventiva (CPP, art. 313)"),
        ("**Audiência de custódia**", "Em até **24 horas**, admitida a **videoconferência**"),
        ("**Homicídios conexos**", "Julgados por **varas criminais colegiadas** (Lei 12.694/2012, art. 1º-A)"),
        ("**Meios de prova**", "Aplicam-se os da **Lei 12.850/2013** (colaboração premiada, infiltração, ação controlada) e da Lei de Lavagem"),
        ("**Integração**", "**Forças-tarefa** com MP e Gaecos; **Banco Nacional** de organizações criminosas"),
    ]),

    h2("5. Execução penal e medidas patrimoniais"),
    tb(["Situação (LEP, art. 112)", "Progressão"], [0.62, 0.38], [
        ("Primário em crime **hediondo** ou equiparado", "**70%**"),
        ("**Comando** de organização que pratica hediondo; hediondo com **morte**, primário; **feminicídio**", "**75%**, sem livramento"),
        ("**Reincidente** em hediondo", "**80%**"),
        ("Reincidente em hediondo **com morte**", "**85%**, sem livramento"),
    ]),
    bl("Os novos percentuais são **mais gravosos** e **não retroagem**: valem para crimes praticados a partir de **25/3/2026**.",
       "**Visitas** em parlatório ou virtuais podem ser **gravadas**; a comunicação entre **advogado e cliente** só é analisada com autorização judicial "
       "fundamentada (LEP, arts. 41-A e 41-B).",
       "**Medidas cautelares patrimoniais** (art. 9º): **bloqueio de bens e contas**, de **Pix** e plataformas, suspensão de atividades, entre outras, que podem ser "
       "decretadas **sem ouvir** a parte; o investigado tem **10 dias** para provar a **origem lícita**.",
       "**Intervenção em empresas** (art. 10): afastamento dos sócios e nomeação de interventor por **6 meses**, prorrogáveis.",
       "**Confisco ampliado** de bens incompatíveis com a renda dos **últimos 5 anos** e **dissolução compulsória** de pessoas jurídicas usadas pela organização.",
       "**Ação civil de perdimento** de bens: **autônoma** e **imprescritível**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Facção (organização ultraviolenta): **3 ou mais** pessoas; orcrim da Lei 12.850: **4**.",
       "Domínio social estruturado: **20 a 40 anos**; aumentos de **2/3 ao dobro**.",
       "Favorecimento: **12 a 20 anos**.",
       "Ambos **hediondos**; vedados **anistia, graça, indulto, fiança e livramento**.",
       "Preparatórios: punidos com redução de **1/3 a 1/2**.",
       "Inquérito: **90 dias** (preso) e **270** (solto), prorrogáveis.",
       "Progressão: **70%, 75%, 80%, 85%**; **não retroage**."),
]

QUIZ = quiz([
    ("C", "Para a Lei 15.358/2026, a organização criminosa ultraviolenta é o agrupamento de três ou mais pessoas que emprega violência, grave ameaça ou coação para impor controle territorial ou social.",
     "Art. 2º, § 2º."),
    ("E", "A organização criminosa ultraviolenta exige, como a da Lei 12.850/2013, no mínimo quatro integrantes.", "Exige três ou mais pessoas."),
    ("C", "O crime de domínio social estruturado é punido com reclusão de vinte a quarenta anos, sem prejuízo das penas dos demais crimes.", "Art. 2º."),
    ("E", "O crime de domínio social estruturado absorve os demais crimes praticados pelo agente, como o homicídio.", "Aplica-se sem prejuízo das penas dos outros crimes."),
    ("C", "As penas do domínio social estruturado aumentam de dois terços até o dobro se o agente exerce liderança na organização.", "Art. 2º, § 1º."),
    ("E", "Os atos preparatórios do crime de domínio social estruturado não são puníveis, como determina a regra geral do CP.",
     "São puníveis, com redução de 1/3 a 1/2 (art. 2º, § 5º)."),
    ("C", "São vedados anistia, graça, indulto, fiança e livramento condicional ao condenado por domínio social estruturado.", "Art. 2º, § 4º."),
    ("E", "O favorecimento ao domínio social estruturado é punido com reclusão de vinte a quarenta anos.", "Reclusão de 12 a 20 anos e multa (art. 3º)."),
    ("C", "Fornecer armas ou explosivos à organização criminosa ultraviolenta pode configurar favorecimento ao domínio social estruturado.", "Art. 3º."),
    ("E", "Os crimes criados pela Lei 15.358/2026 não foram incluídos no rol dos crimes hediondos.", "São hediondos (Lei 8.072/1990, art. 1º, parágrafo único, VIII)."),
    ("C", "Nos crimes da Lei 15.358/2026, o inquérito deve terminar em noventa dias se o investigado estiver preso e em duzentos e setenta dias se solto, prorrogáveis por igual período.",
     "Art. 5º."),
    ("E", "O descumprimento dos prazos processuais da Lei 15.358/2026 gera a soltura automática do preso.", "Não gera soltura automática."),
    ("C", "Os líderes de organização criminosa ultraviolenta cumprem pena em estabelecimento penal federal de segurança máxima.", "Art. 2º, § 7º."),
    ("E", "Os dependentes do condenado por domínio social estruturado têm direito ao auxílio-reclusão.", "É vedado (art. 2º, § 6º)."),
    ("C", "O condenado primário por crime hediondo praticado após a Lei 15.358/2026 progride de regime depois de cumprir 70% da pena.", "LEP, art. 112, V."),
    ("E", "Os novos percentuais de progressão trazidos pela Lei 15.358/2026 aplicam-se aos crimes praticados antes de sua vigência.", "Lei mais gravosa não retroage."),
    ("C", "Os crimes de drogas praticados por integrante de organização criminosa ultraviolenta têm as penas aplicadas em dobro.", "Lei 11.343/2006, art. 40-A."),
    ("E", "O homicídio praticado por integrante de facção no contexto da Lei 15.358/2026 tem pena de doze a trinta anos.", "Pena de 20 a 40 anos (CP, art. 121, § 2º-D)."),
    ("C", "A Lei 15.358/2026 prevê a ação civil autônoma e imprescritível de perdimento de bens ligados à organização.", "Art. 12."),
    ("E", "As medidas cautelares patrimoniais da Lei 15.358/2026 exigem a prévia oitiva do investigado.", "Podem ser decretadas sem ouvir a parte (art. 9º)."),
], 20)

SOURCES = ["Lei 15.358/2026; Lei 8.072/1990, art. 1º; CP, art. 121, § 2º-D; Lei 11.343/2006, art. 40-A; Lei 10.826/2003, art. 21-A; LEP, arts. 41-A, "
           "41-B e 112; Lei 12.694/2012, art. 1º-A.", SRC_A]
