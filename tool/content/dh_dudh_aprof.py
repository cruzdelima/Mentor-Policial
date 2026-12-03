# -- coding: utf-8 --
"""Direitos Humanos · Declaração Universal dos Direitos Humanos (1948) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-03"

MATERIAL = material(
    "dh-dudh-02", "DH", TOPIC, "aprofundado",
    "Declaração Universal dos Direitos Humanos", "Direitos Humanos · Sistema global",
    "direitos_humanos_dudh_aprofundado", "Direitos_Humanos_DUDH_APROFUNDADO.pdf",
    "Direitos Humanos  ·  DUDH (1948)",
    ["Declaração Universal", "dos Direitos Humanos"],
    ["A DUDH de 1948: origem, natureza jurídica, estrutura dos 30 artigos, direitos civis,",
     "políticos, sociais e culturais, com 20 questões no estilo Cebraspe."],
    [("01", "Origem e natureza", "ONU, Resolução 217-A, votação e força jurídica"),
     ("02", "Estrutura", "preâmbulo e 30 artigos: quatro blocos de direitos"),
     ("03", "Liberdades e garantias", "vida, tortura, prisão, presunção de inocência e asilo"),
     ("04", "Direitos políticos e sociais", "participação, trabalho, educação e cultura"),
     ("05", "Limites e deveres", "arts. 29 e 30 e as pegadinhas da prova"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Declaração Universal dos Direitos Humanos — Direitos Humanos",
    "Base: Declaração Universal dos Direitos Humanos (Resolução 217-A (III) da Assembleia Geral da ONU, 10/12/1948).", 90)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a **letra da DUDH**: quase todo item reproduz um artigo com uma palavra trocada. Memorize as **datas** (10/12/1948), a "
         "**natureza** (resolução da Assembleia Geral, sem força de tratado) e os detalhes de artigos clássicos: **asilo** (não vale para crimes "
         "de direito comum), **nacionalidade**, **família** (homem e mulher de maior idade), **associação** (ninguém é obrigado a se associar), "
         "**instrução** (gratuita e obrigatória no grau elementar) e os **deveres** do art. 29."),

    h2("1. Origem e natureza jurídica"),
    bl("Foi adotada e proclamada pela **Assembleia Geral da ONU** em **10 de dezembro de 1948**, em **Paris**, pela **Resolução 217-A (III)**. "
       "Houve **48 votos a favor**, **nenhum contra** e **8 abstenções**.",
       "Surge como resposta às atrocidades da Segunda Guerra e concretiza a promessa da **Carta da ONU** (1945) de promover os direitos humanos.",
       "É uma **resolução**, e não um tratado: formalmente, **não exige ratificação** e não tem força vinculante própria (**soft law**). Parte da "
       "doutrina e a prática internacional reconhecem, porém, que muitos de seus preceitos têm força de **costume internacional** e até de "
       "**jus cogens** (como a proibição da tortura e da escravidão).",
       "Junto com o **Pacto Internacional dos Direitos Civis e Políticos** e o **Pacto Internacional dos Direitos Econômicos, Sociais e "
       "Culturais** (ambos de 1966), forma a **Carta Internacional de Direitos Humanos** (International Bill of Human Rights).",
       "Consagra a **universalidade**, a **indivisibilidade** e a **inter-relação** dos direitos: no mesmo documento convivem direitos civis e "
       "políticos e direitos sociais, econômicos e culturais."),
    key("Preâmbulo",
        "Reconhece a **dignidade inerente** a todos os membros da família humana e seus **direitos iguais e inalienáveis** como fundamento da "
        "**liberdade, da justiça e da paz** no mundo. Afirma ser essencial que os direitos humanos sejam protegidos pelo **império da lei**, "
        "para que o homem não seja compelido, como último recurso, à **rebelião contra a tirania e a opressão**. A Declaração é proclamada como "
        "**ideal comum** a ser atingido por todos os povos e nações."),

    h2("2. Estrutura dos 30 artigos"),
    tb(["Artigos", "Conteúdo"], [0.18, 0.82], [
        ("**1º e 2º**", "Princípios: todos nascem **livres e iguais em dignidade e direitos**, dotados de **razão e consciência**, e devem agir com "
         "**espírito de fraternidade**; **não discriminação** por raça, cor, sexo, língua, religião, opinião, origem, riqueza, nascimento ou "
         "qualquer outra condição, nem pela condição política do país ou território"),
        ("**3º a 21**", "Direitos **civis e políticos**"),
        ("**22 a 27**", "Direitos **econômicos, sociais e culturais**"),
        ("**28 a 30**", "Ordem social e internacional, **deveres** e regra de **interpretação**"),
    ]),

    h2("3. Liberdades e garantias (arts. 3º a 20)"),
    tb(["Artigo", "O que assegura"], [0.14, 0.86], [
        ("**3º**", "Direito à **vida, à liberdade e à segurança pessoal**"),
        ("**4º**", "Ninguém será mantido em **escravidão ou servidão**; escravidão e tráfico de escravos são proibidos em **todas as suas formas**"),
        ("**5º**", "Ninguém será submetido a **tortura** nem a tratamento ou castigo **cruel, desumano ou degradante**"),
        ("**6º e 7º**", "Reconhecimento como **pessoa perante a lei**; **igualdade** perante a lei e igual proteção contra a discriminação"),
        ("**8º**", "**Recurso efetivo** aos tribunais nacionais contra atos que violem direitos fundamentais"),
        ("**9º**", "Ninguém será **arbitrariamente preso, detido ou exilado**"),
        ("**10**", "Audiência **justa e pública** por tribunal **independente e imparcial**"),
        ("**11**", "**Presunção de inocência** até prova de culpa em julgamento público com garantias de defesa; **irretroatividade** da lei penal "
         "mais grave"),
        ("**12**", "Proteção contra interferências arbitrárias na **vida privada**, família, lar, correspondência, honra e reputação"),
        ("**13**", "Liberdade de **locomoção** e residência dentro do Estado; direito de **deixar qualquer país**, inclusive o próprio, e a **ele "
         "regressar**"),
        ("**14**", "Direito de procurar e gozar **asilo**, que **não pode ser invocado** em perseguição motivada por **crimes de direito comum** ou por "
         "atos contrários aos propósitos da ONU"),
        ("**15**", "Direito a uma **nacionalidade**; ninguém será **arbitrariamente privado** dela nem do direito de **mudá-la**"),
        ("**16**", "Homens e mulheres **de maior idade**, sem restrição de raça, nacionalidade ou religião, têm direito de **casar e fundar família**; "
         "casamento só com **livre e pleno consentimento**; a família é o **núcleo natural e fundamental** da sociedade"),
        ("**17**", "Direito à **propriedade**, só ou em sociedade; ninguém será arbitrariamente privado dela"),
        ("**18**", "Liberdade de **pensamento, consciência e religião**, inclusive de **mudar** de religião ou crença e de manifestá-la em público ou "
         "em particular"),
        ("**19**", "Liberdade de **opinião e expressão**, inclusive de procurar, receber e transmitir informações **sem interferência e independentemente "
         "de fronteiras**"),
        ("**20**", "Liberdade de **reunião e associação pacíficas**; **ninguém pode ser obrigado a fazer parte** de uma associação"),
    ]),
    trap("Pegadinha: asilo e nacionalidade",
         "O asilo **não** protege quem é perseguido por **crime comum**. E a DUDH não garante o direito de **entrar** em qualquer país, apenas o de "
         "**sair** de qualquer país e **regressar** ao seu."),

    h2("4. Direitos políticos, sociais e culturais (arts. 21 a 27)"),
    bl("**Art. 21**: todos têm direito de tomar parte no **governo** de seu país, diretamente ou por representantes livremente escolhidos, e de "
       "**acesso ao serviço público**; a **vontade do povo** é a base da autoridade, expressa em **eleições periódicas e legítimas**, por "
       "**sufrágio universal**, **voto secreto** ou processo equivalente.",
       "**Art. 22**: direito à **segurança social** e à realização dos direitos econômicos, sociais e culturais, pelo esforço nacional e pela "
       "**cooperação internacional**, de acordo com os recursos de cada Estado.",
       "**Art. 23**: direito ao **trabalho**, à livre escolha de emprego, a condições **justas e favoráveis** e à **proteção contra o desemprego**; "
       "**salário igual por trabalho igual**, sem distinção; remuneração que assegure existência digna; direito de **organizar sindicatos** e "
       "neles ingressar.",
       "**Art. 24**: direito a **repouso e lazer**, a **limitação razoável das horas de trabalho** e a **férias remuneradas periódicas**.",
       "**Art. 25**: padrão de vida capaz de assegurar **saúde e bem-estar** (alimentação, vestuário, habitação, cuidados médicos); **maternidade e "
       "infância** têm direito a cuidados especiais; todas as crianças, **nascidas dentro ou fora do matrimônio**, gozam da mesma proteção social.",
       "**Art. 26**: direito à **instrução**, que será **gratuita, pelo menos nos graus elementares e fundamentais**; a instrução **elementar** será "
       "**obrigatória**; a técnico-profissional será acessível a todos, e a superior, baseada no **mérito**. Os **pais têm prioridade** de direito "
       "na escolha do gênero de instrução dos filhos.",
       "**Art. 27**: direito de participar livremente da **vida cultural**, das artes e do **progresso científico**; proteção dos interesses morais e "
       "materiais do **autor**.",
       "**Art. 28**: direito a uma **ordem social e internacional** em que os direitos da Declaração possam ser plenamente realizados."),

    h2("5. Deveres, limites e interpretação"),
    key("Arts. 29 e 30",
        "Toda pessoa tem **deveres para com a comunidade**. No exercício de seus direitos, só se sujeita às **limitações determinadas por lei**, "
        "exclusivamente para assegurar o **reconhecimento e respeito dos direitos alheios** e satisfazer as justas exigências da **moral, da ordem "
        "pública e do bem-estar** de uma sociedade democrática. Os direitos não podem ser exercidos contrariamente aos **propósitos e princípios "
        "da ONU**. Nenhuma disposição da Declaração pode ser interpretada como autorização a qualquer Estado, grupo ou pessoa para destruir os "
        "direitos nela previstos (art. 30)."),
    bl("A DUDH **não prevê** órgão próprio de fiscalização nem mecanismo de petição; o monitoramento atual é feito, por exemplo, pela **Revisão "
       "Periódica Universal** do **Conselho de Direitos Humanos** da ONU, que tem a Declaração como parâmetro.",
       "A Declaração **não proíbe expressamente a pena de morte**; protege a vida (art. 3º) e veda a tortura (art. 5º)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Natureza**: resolução de 1948, sem força de tratado; parte de seus preceitos é **costume internacional**.",
       "**Asilo**: não vale para crimes de **direito comum**.",
       "**Família**: homens e mulheres de **maior idade**; casamento com **livre e pleno** consentimento.",
       "**Associação**: ninguém é **obrigado** a associar-se.",
       "**Instrução**: gratuita nos graus **elementares e fundamentais**; obrigatória a **elementar**; **pais** escolhem o gênero de instrução.",
       "**Limites**: só os previstos **em lei**, para direitos alheios, moral, ordem pública e bem-estar."),
]

QUIZ = quiz([
    ("C", "A DUDH foi adotada pela Assembleia Geral das Nações Unidas em 10 de dezembro de 1948.",
     "Resolução 217-A (III), em Paris."),
    ("E", "A DUDH é um tratado internacional que exigiu ratificação dos Estados para entrar em vigor.",
     "É resolução da Assembleia Geral; não depende de ratificação."),
    ("C", "Segundo a DUDH, todos os seres humanos nascem livres e iguais em dignidade e direitos.",
     "Art. 1º."),
    ("E", "A DUDH aceita distinções baseadas na condição política do país ou território a que pertença a pessoa.",
     "O art. 2º proíbe expressamente essa distinção."),
    ("C", "A DUDH proíbe a escravidão e o tráfico de escravos em todas as suas formas.",
     "Art. 4º."),
    ("E", "A DUDH admite a prisão arbitrária quando necessária à ordem pública.",
     "Ninguém será arbitrariamente preso, detido ou exilado (art. 9º)."),
    ("C", "Toda pessoa acusada de ato delituoso tem o direito de ser presumida inocente até que sua culpabilidade tenha sido provada.",
     "Art. 11."),
    ("E", "A DUDH assegura a toda pessoa o direito de ingressar e fixar residência em qualquer país.",
     "Assegura a locomoção dentro do Estado e o direito de deixar qualquer país e regressar ao próprio (art. 13)."),
    ("C", "O direito de asilo não pode ser invocado em caso de perseguição legitimamente motivada por crimes de direito comum.",
     "Art. 14, 2."),
    ("E", "Segundo a DUDH, ninguém pode mudar de nacionalidade.",
     "Ninguém será arbitrariamente privado de sua nacionalidade nem do direito de mudá-la (art. 15)."),
    ("C", "O casamento somente será válido com o livre e pleno consentimento dos nubentes.",
     "Art. 16, 2."),
    ("E", "A DUDH permite que a lei obrigue a pessoa a fazer parte de associação de classe.",
     "Ninguém pode ser obrigado a fazer parte de uma associação (art. 20, 2)."),
    ("C", "Segundo a DUDH, a vontade do povo será expressa em eleições periódicas e legítimas, por sufrágio universal e voto secreto ou processo equivalente.",
     "Art. 21, 3."),
    ("E", "A DUDH não trata de direitos econômicos e sociais, que só apareceram em 1966.",
     "Os arts. 22 a 27 tratam de seguridade, trabalho, repouso, padrão de vida, instrução e cultura."),
    ("C", "A DUDH prevê o direito a férias remuneradas periódicas.",
     "Art. 24."),
    ("E", "Segundo a DUDH, a instrução será gratuita e obrigatória em todos os graus, inclusive no superior.",
     "Gratuita ao menos nos graus elementares e fundamentais; obrigatória a elementar; a superior baseia-se no mérito (art. 26)."),
    ("C", "Os pais têm prioridade de direito na escolha do gênero de instrução que será ministrada a seus filhos.",
     "Art. 26, 3."),
    ("E", "A DUDH não prevê deveres da pessoa para com a comunidade.",
     "O art. 29 prevê esses deveres."),
    ("C", "No exercício de seus direitos, a pessoa estará sujeita apenas às limitações determinadas por lei para assegurar os direitos alheios e satisfazer as justas exigências da moral, da ordem pública e do bem-estar.",
     "Art. 29, 2."),
    ("E", "A DUDH criou um comitê próprio para receber petições individuais de vítimas de violações.",
     "A Declaração não prevê órgão de fiscalização nem petições."),
], 20)

SOURCES = [
    "Declaração Universal dos Direitos Humanos, Resolução 217-A (III) da Assembleia Geral da ONU, 10/12/1948.",
    SRC_A,
]
