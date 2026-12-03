# -- coding: utf-8 --
"""Direitos Humanos · Pessoa com deficiência: Convenção de Nova York e Estatuto (Lei 13.146/2015) — APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:pessoa-com-deficiencia-convencoes-e-estatuto-lei"

MATERIAL = material(
    "dh-deficiencia-02", "DH", TOPIC, "aprofundado",
    "Pessoa com deficiência: convenções e Estatuto (Lei 13.146/2015)", "Direitos Humanos · Proteção específica",
    "direitos_humanos_deficiencia_aprofundado", "Direitos_Humanos_Pessoa_com_Deficiencia_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Convenção de Nova York e LBI",
    ["Pessoa com deficiência", "Convenção e Estatuto"],
    ["Convenção de Nova York (Decreto 6.949/2009), Tratado de Marraqueche e Lei Brasileira de",
     "Inclusão, com 20 questões no estilo Cebraspe."],
    [("01", "Convenção de Nova York", "status de emenda, conceito e princípios"),
     ("02", "Conceitos-chave", "barreiras, adaptação razoável, desenho universal e discriminação"),
     ("03", "Capacidade civil", "art. 6º da LBI, curatela e tomada de decisão apoiada"),
     ("04", "Direitos e acessibilidade", "prioridade, educação, trabalho e percentuais"),
     ("05", "Crimes e órgãos", "crimes da LBI, Comitê e Protocolo"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Pessoa com deficiência: convenções e Estatuto (Lei 13.146/2015) — Direitos Humanos",
    "Base: Convenção sobre os Direitos das Pessoas com Deficiência e Protocolo (Decreto 6.949/2009); Tratado de Marraqueche (Decreto 9.522/2018); "
    "Lei 13.146/2015.", 110)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra: o **status de emenda constitucional** da Convenção de Nova York (o primeiro tratado aprovado pelo rito do art. 5º, § 3º), "
         "o **conceito** de pessoa com deficiência (**modelo social**: impedimento + **barreiras**), a **capacidade civil plena** (art. 6º da LBI), "
         "a **curatela** como medida **extraordinária** que só afeta atos **patrimoniais e negociais** e os **percentuais** de acessibilidade."),

    h2("1. Convenção de Nova York (2007)"),
    bl("A **Convenção sobre os Direitos das Pessoas com Deficiência** e seu **Protocolo Facultativo** foram assinados em **Nova York**, em **2007**. "
       "O Congresso os aprovou pelo **rito do art. 5º, § 3º**, da Constituição (Decreto Legislativo 186/2008), e foram promulgados pelo **Decreto "
       "6.949/2009**: têm **equivalência de emenda constitucional**. Foi o **primeiro** tratado com esse status no Brasil.",
       "O **Tratado de Marraqueche** (2013), que facilita o acesso a obras publicadas às pessoas **cegas, com deficiência visual** ou com outras "
       "dificuldades para ler textos impressos, também foi aprovado com força de **emenda** (Decreto 9.522/2018).",
       "Propósito: **promover, proteger e assegurar** o exercício pleno e equitativo de todos os direitos humanos pelas pessoas com deficiência e "
       "**promover o respeito** por sua **dignidade inerente**."),
    key("Conceito (Convenção, art. 1º, e LBI, art. 2º)",
        "Pessoa com deficiência é aquela que tem **impedimento de longo prazo** de natureza **física, mental, intelectual ou sensorial**, o qual, "
        "em **interação com uma ou mais barreiras**, pode obstruir sua **participação plena e efetiva** na sociedade em **igualdade de condições** "
        "com as demais pessoas. A deficiência resulta da **interação** com as barreiras (**modelo social**), e não apenas da condição médica. Na LBI, "
        "a avaliação, quando necessária, é **biopsicossocial**, feita por **equipe multiprofissional e interdisciplinar**."),
    tb(["Princípios da Convenção (art. 3º)", ""], [0.5, 0.5], [
        ("Respeito pela **dignidade inerente**, pela **autonomia individual** (inclusive a liberdade de fazer as próprias escolhas) e pela "
         "**independência**", "**Igualdade de oportunidades**"),
        ("**Não discriminação**", "**Acessibilidade**"),
        ("**Participação e inclusão** plenas e efetivas na sociedade", "**Igualdade entre o homem e a mulher**"),
        ("Respeito pela **diferença** e aceitação da deficiência como parte da **diversidade humana**", "Respeito pelas **capacidades em "
         "desenvolvimento** das crianças e por sua **identidade**"),
    ]),

    h2("2. Conceitos-chave"),
    tb(["Conceito", "Significado"], [0.28, 0.72], [
        ("**Barreiras**", "Entraves que limitam a participação: **urbanísticas, arquitetônicas, nos transportes, nas comunicações, atitudinais** e "
         "**tecnológicas** (LBI, art. 3º, IV)"),
        ("**Adaptação razoável**", "Modificações e ajustes **necessários e adequados** que **não acarretem ônus desproporcional e indevido**, para "
         "assegurar à pessoa com deficiência o exercício de direitos em igualdade de condições"),
        ("**Desenho universal**", "Concepção de produtos, ambientes, programas e serviços a serem usados **por todas as pessoas**, sem necessidade de "
         "adaptação ou projeto específico"),
        ("**Tecnologia assistiva**", "Produtos, equipamentos, recursos e serviços que promovem **funcionalidade, autonomia e inclusão**"),
        ("**Discriminação** (LBI, art. 4º)", "Toda distinção, restrição ou exclusão, por ação ou omissão, com o propósito ou efeito de prejudicar os "
         "direitos da pessoa com deficiência, **incluindo a recusa de adaptações razoáveis** e de fornecimento de **tecnologias assistivas**"),
    ]),
    nt("A pessoa com deficiência **não está obrigada** à fruição de benefícios decorrentes de **ação afirmativa** (LBI, art. 4º, § 2º)."),

    h2("3. Capacidade civil"),
    key("Art. 6º da LBI",
        "A deficiência **não afeta a plena capacidade civil** da pessoa, inclusive para: **casar-se e constituir união estável**; exercer **direitos "
        "sexuais e reprodutivos**; decidir sobre o **número de filhos** e ter acesso a informações sobre reprodução e planejamento familiar; "
        "**conservar sua fertilidade**, sendo **vedada a esterilização compulsória**; exercer o direito à **família** e à convivência familiar e "
        "comunitária; e exercer o direito à **guarda, à tutela, à curatela e à adoção**, como adotante ou adotando, em igualdade de oportunidades."),
    tb(["Instituto", "Regra"], [0.28, 0.72], [
        ("**Capacidade legal**", "A pessoa com deficiência tem direito ao exercício de sua capacidade legal **em igualdade de condições** com as demais "
         "(art. 84)"),
        ("**Tomada de decisão apoiada**", "**Faculdade** da própria pessoa com deficiência, que elege **pelo menos 2 pessoas idôneas**, de sua confiança, "
         "para apoiá-la em decisões da vida civil (CC, art. 1.783-A)"),
        ("**Curatela**", "Medida protetiva **extraordinária**, **proporcional** às necessidades e circunstâncias de cada caso, que dura **o menor tempo "
         "possível** (art. 84, § 3º)"),
        ("**Alcance da curatela**", "Afeta **tão somente** os atos de natureza **patrimonial e negocial**; **não** alcança o direito ao **próprio corpo**, à "
         "**sexualidade**, ao **matrimônio**, à **privacidade**, à **educação**, à **saúde**, ao **trabalho** e ao **voto** (art. 85)"),
    ]),
    trap("Pegadinha: incapacidade absoluta",
         "Desde a LBI, o Código Civil considera **absolutamente incapazes** apenas os **menores de 16 anos**. A pessoa com deficiência não é, por isso, "
         "incapaz; quem não pode exprimir sua vontade é **relativamente incapaz** (CC, art. 4º, III)."),

    h2("4. Direitos e acessibilidade"),
    bl("**Atendimento prioritário** em serviços públicos e privados, na tramitação de processos e no recebimento de restituição do IR (art. 9º).",
       "**Educação**: sistema educacional **inclusivo** em todos os níveis; as escolas **privadas** não podem cobrar **valores adicionais** em "
       "mensalidades e matrículas pelo cumprimento dessas obrigações (art. 28, § 1º; ADI 5.357).",
       "**Trabalho**: direito ao trabalho de livre escolha, em **ambiente acessível e inclusivo**, com igualdade de oportunidades e de remuneração; "
       "vedada a restrição ao trabalho e a discriminação, inclusive nas etapas de **recrutamento** (art. 34). Em concursos, a Constituição manda a "
       "lei **reservar** percentual de cargos (art. 37, VIII).",
       "**Saúde**: a pessoa com deficiência **não pode ser obrigada** a intervenção clínica ou cirúrgica, tratamento ou institucionalização "
       "**forçados** (art. 11); o consentimento prévio, livre e esclarecido é indispensável."),
    tb(["Acessibilidade", "Percentual"], [0.6, 0.4], [
        ("Vagas em **estacionamentos** abertos ao público, para veículos que transportem pessoa com deficiência com mobilidade reduzida (art. 47)",
         "**2%**, garantida ao menos **1** vaga"),
        ("Dormitórios acessíveis em **hotéis e pousadas** (art. 45)", "**10%**, garantida ao menos **1** unidade"),
        ("Veículos acessíveis na frota de **táxis** (art. 51)", "**10%**"),
        ("Locadoras de veículos (art. 52)", "**1** veículo adaptado a cada **20**"),
    ]),

    h2("5. Crimes e órgãos de controle"),
    tb(["Crime da LBI", "Pena"], [0.6, 0.4], [
        ("**Praticar, induzir ou incitar discriminação** de pessoa em razão de sua deficiência (art. 88)", "**Reclusão de 1 a 3 anos** e multa; "
         "aumenta 1/3 se a vítima estiver sob cuidado do agente; **2 a 5 anos** se por meio de comunicação social"),
        ("**Apropriar-se ou desviar** bens, proventos, pensão ou benefícios da pessoa com deficiência (art. 89)", "**Reclusão de 1 a 4 anos** e multa"),
        ("**Abandonar** pessoa com deficiência em hospitais, casas de saúde ou entidades de abrigamento (art. 90)", "**Reclusão de 6 meses a 3 anos** e "
         "multa"),
        ("**Reter** cartão magnético ou documento da pessoa com deficiência para obter vantagem (art. 91)", "**Detenção de 6 meses a 2 anos** e multa"),
    ]),
    bl("O **Comitê sobre os Direitos das Pessoas com Deficiência** examina os **relatórios** dos Estados; pelo **Protocolo Facultativo**, recebe "
       "**comunicações individuais**, após o esgotamento dos recursos internos, e pode fazer **investigações** de violações graves ou "
       "sistemáticas.",
       "Os Estados designam **pontos focais** no governo e mantêm mecanismo **independente** de monitoramento, com participação da sociedade civil e "
       "das próprias pessoas com deficiência (“**nada sobre nós sem nós**”)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Status**: Convenção de Nova York e Protocolo = **emenda constitucional** (Decreto 6.949/2009); Marraqueche também.",
       "**Conceito**: impedimento de **longo prazo** + **barreiras**; avaliação **biopsicossocial**.",
       "**Discriminação** inclui a **recusa de adaptação razoável**.",
       "**Capacidade**: plena; vedada **esterilização compulsória**; curatela **extraordinária**, só para atos **patrimoniais e negociais**.",
       "**Decisão apoiada**: iniciativa da pessoa, com **2 apoiadores**.",
       "**Percentuais**: estacionamento **2%**; hotéis e táxis **10%**."),
]

QUIZ = quiz([
    ("C", "A Convenção sobre os Direitos das Pessoas com Deficiência e seu Protocolo Facultativo foram aprovados pelo rito do art. 5º, § 3º, da Constituição e equivalem a emenda constitucional.",
     "Decreto 6.949/2009."),
    ("E", "A Convenção de Nova York tem, no Brasil, status apenas supralegal.",
     "Foi aprovada com equivalência de emenda constitucional."),
    ("C", "Pessoa com deficiência é aquela que tem impedimento de longo prazo que, em interação com uma ou mais barreiras, pode obstruir sua participação plena e efetiva na sociedade.",
     "LBI, art. 2º."),
    ("E", "Para a LBI, a deficiência é definida exclusivamente por laudo médico que ateste a condição clínica.",
     "A avaliação, quando necessária, é biopsicossocial, por equipe multiprofissional e interdisciplinar."),
    ("C", "A recusa de adaptações razoáveis é considerada forma de discriminação.",
     "LBI, art. 4º, § 1º."),
    ("E", "A pessoa com deficiência está obrigada a usufruir dos benefícios de ações afirmativas.",
     "Não está obrigada (LBI, art. 4º, § 2º)."),
    ("C", "A deficiência não afeta a plena capacidade civil da pessoa, inclusive para casar-se e constituir união estável.",
     "LBI, art. 6º, I."),
    ("E", "A LBI admite a esterilização compulsória da pessoa com deficiência intelectual, mediante autorização judicial.",
     "É vedada a esterilização compulsória (art. 6º, III)."),
    ("C", "A curatela da pessoa com deficiência é medida protetiva extraordinária, proporcional às necessidades e circunstâncias de cada caso.",
     "Art. 84, § 3º."),
    ("E", "A curatela da pessoa com deficiência alcança o direito ao voto e ao matrimônio.",
     "Afeta apenas atos patrimoniais e negociais (art. 85)."),
    ("C", "Na tomada de decisão apoiada, a pessoa com deficiência elege pelo menos duas pessoas idôneas para apoiá-la.",
     "CC, art. 1.783-A."),
    ("E", "A tomada de decisão apoiada é requerida pelo Ministério Público, independentemente da vontade da pessoa com deficiência.",
     "É faculdade da própria pessoa com deficiência."),
    ("C", "Após a LBI, somente os menores de dezesseis anos são absolutamente incapazes.",
     "CC, art. 3º."),
    ("E", "As escolas particulares podem cobrar valores adicionais dos alunos com deficiência para custear adaptações.",
     "É vedada a cobrança (art. 28, § 1º; ADI 5.357)."),
    ("C", "A pessoa com deficiência não pode ser obrigada a se submeter a intervenção clínica ou cirúrgica forçada.",
     "Art. 11."),
    ("E", "Os estacionamentos abertos ao público devem reservar 10% das vagas a veículos que transportem pessoa com deficiência.",
     "São 2%, com ao menos uma vaga (art. 47)."),
    ("C", "Os hotéis e pousadas devem dispor de pelo menos dez por cento de dormitórios acessíveis, garantida no mínimo uma unidade.",
     "Art. 45."),
    ("E", "Discriminar pessoa em razão de sua deficiência é contravenção penal punida com multa.",
     "É crime, com reclusão de 1 a 3 anos e multa (art. 88)."),
    ("C", "O Tratado de Marraqueche, sobre acesso a obras por pessoas com deficiência visual, foi aprovado com equivalência de emenda constitucional.",
     "Decreto 9.522/2018."),
    ("E", "O Protocolo Facultativo à Convenção de Nova York prevê apenas relatórios estatais, sem comunicações individuais.",
     "Permite comunicações individuais ao Comitê."),
], 20)

SOURCES = [
    "Convenção sobre os Direitos das Pessoas com Deficiência e Protocolo Facultativo (Nova York, 2007), Decreto 6.949/2009.",
    "Tratado de Marraqueche (2013), Decreto 9.522/2018.",
    "Lei 13.146/2015 (Lei Brasileira de Inclusão); Código Civil, arts. 3º, 4º e 1.783-A; STF, ADI 5.357.",
    SRC_A,
]
