# -- coding: utf-8 --
"""Direito Penal · Crimes contra a fé pública — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-13"

MATERIAL = material(
    "dp-fe-publica-02", "DP", TOPIC, "aprofundado",
    "Crimes contra a fé pública", "Direito Penal · Parte Especial",
    "direito_penal_fe_publica_aprofundado", "Direito_Penal_Fe_Publica_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 289 a 311-A",
    ["Crimes contra", "a fé pública"],
    ["Moeda falsa, falsificação de documento público e particular, falsidade ideológica, uso de documento falso,",
     "falsa identidade, adulteração de sinal de veículo e fraudes em certames, com 20 questões no estilo Cebraspe."],
    [("01", "Moeda falsa", "fabricação, circulação e falsificação grosseira"),
     ("02", "Falsidade material", "documento público, equiparados e documento particular"),
     ("03", "Falsidade ideológica", "conteúdo falso em documento verdadeiro"),
     ("04", "Uso e identidade", "uso de documento falso, falsa identidade e súmulas"),
     ("05", "Outras falsidades", "sinal identificador de veículo e certames"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a fé pública — Direito Penal",
    "Base: CP, arts. 289 a 311-A, com a Lei 14.562/2023 no art. 311.", 90)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a diferença entre **falsidade material** (a **forma** do documento é falsa) e **ideológica** (a forma é verdadeira, o **conteúdo** é falso), "
         "os **documentos equiparados a público** (art. 297, § 2º), o **uso de documento falso** (mesma pena da falsificação) e as súmulas sobre **falsificação "
         "grosseira**, **falsa identidade** e **absorção pelo estelionato**."),

    h2("1. Moeda falsa (arts. 289 a 292)"),
    tb(["Figura", "Pena e conteúdo"], [0.27, 0.73], [
        ("**Moeda falsa** (art. 289)", "Falsificar, fabricando ou alterando, moeda metálica ou papel-moeda de curso legal no país ou no estrangeiro: reclusão de **3 a 12 "
         "anos** e multa. Na mesma pena incorre quem **importa, exporta, adquire, vende, guarda** ou introduz na circulação moeda falsa (§ 1º)"),
        ("**Forma privilegiada** (§ 2º)", "Quem recebe **de boa-fé** e, **depois de conhecer** a falsidade, a restitui à circulação: detenção de **6 meses a 2 anos**"),
        ("**Funcionário ou diretor de banco** (§ 3º)", "Fabrica ou autoriza emissão irregular: reclusão de **3 a 15 anos**"),
    ]),
    bl("A falsificação deve ser **apta a enganar** o homem médio. Se for **grosseira**, pode configurar **estelionato**, de competência da **Justiça "
       "estadual** (**Súmula 73 do STJ**).",
       "A **moeda falsa** é crime **federal** (fé pública da União), e **não** admite o princípio da **insignificância**."),

    h2("2. Falsidade material de documento"),
    tb(["Crime", "Conduta", "Pena"], [0.24, 0.48, 0.28], [
        ("**Falsificação de documento público** (art. 297)", "**Falsificar**, no todo ou em parte, documento público, ou **alterar** documento público verdadeiro",
         "Reclusão de **2 a 6 anos** e multa; **+1/6** se funcionário público que se prevalece do cargo"),
        ("**Falsificação de documento particular** (art. 298)", "Falsificar ou alterar documento particular verdadeiro. Equipara-se a documento particular o **cartão de "
         "crédito ou débito**", "Reclusão de **1 a 5 anos** e multa"),
    ]),
    key("Documentos públicos por equiparação (art. 297, § 2º)",
        "Para fins penais, equiparam-se a documento público: o emanado de **entidade paraestatal**, o **título ao portador ou transmissível por endosso** "
        "(cheque, nota promissória), as **ações de sociedade comercial**, os **livros mercantis** e o **testamento particular**. Também responde pelo art. 297 "
        "quem insere dados falsos em documentos da **Previdência Social** (CTPS, folha de pagamento) (§§ 3º e 4º)."),
    p("O **cheque**, portanto, é documento **público por equiparação** (art. 297), e não particular; já o **cartão de crédito** é **particular** por equiparação "
      "(art. 298, parágrafo único)."),

    h2("3. Falsidade ideológica (art. 299)"),
    p("**Omitir**, em documento público ou particular, declaração que dele devia constar, ou nele **inserir ou fazer inserir declaração falsa** ou diversa da "
      "que devia ser escrita, com o fim de **prejudicar direito, criar obrigação ou alterar a verdade sobre fato juridicamente relevante**. Pena: reclusão de "
      "**1 a 5 anos** e multa (documento **público**) ou de **1 a 3 anos** e multa (documento **particular**)."),
    tb(["Falsidade material", "Falsidade ideológica"], [0.5, 0.5], [
        ("A **forma** do documento é falsa (contrafação ou alteração)", "A forma é **verdadeira**; o **conteúdo** (a ideia) é falso"),
        ("Pode ser constatada por **perícia** grafotécnica", "Em regra, não se prova por perícia, mas por outros meios"),
        ("Ex.: fabricar uma CNH", "Ex.: declarar endereço falso para obter documento verdadeiro"),
    ]),
    bl("**+1/6** se o agente é **funcionário público** e comete o crime prevalecendo-se do cargo, ou se a falsificação é de **assentamento de registro civil** "
       "(art. 299, parágrafo único).",
       "**Falso reconhecimento de firma** (art. 300) e **certidão ou atestado ideologicamente falso** (art. 301, detenção de **2 meses a 1 ano**) são figuras "
       "específicas.",
       "**Falsidade de atestado médico** (art. 302): o **médico** que dá atestado falso, detenção de **1 mês a 1 ano**."),

    h2("4. Uso de documento falso e falsa identidade"),
    tb(["Crime", "Pena e pontos-chave"], [0.27, 0.73], [
        ("**Uso de documento falso** (art. 304)", "Fazer uso de qualquer dos papéis falsificados ou alterados dos arts. 297 a 302: **mesma pena** cominada à "
         "falsificação ou alteração. Se o próprio falsificador usa o documento, responde **só pela falsificação** (o uso é *post factum* impunível)"),
        ("**Supressão de documento** (art. 305)", "Destruir, suprimir ou ocultar documento verdadeiro de que não podia dispor: **2 a 6 anos** (público) ou **1 a 5** "
         "(particular)"),
        ("**Falsa identidade** (art. 307)", "Atribuir-se ou atribuir a terceiro **falsa identidade** para obter vantagem ou causar dano: detenção de **3 meses a 1 ano**, "
         "ou multa, se o fato não constitui crime mais grave (**subsidiário**)"),
        ("**Uso de documento de identidade alheio** (art. 308)", "Usar como próprio passaporte, título de eleitor ou documento de identidade **alheio** (ou cedê-lo): "
         "detenção de **4 meses a 2 anos** e multa"),
    ]),
    bl("É **típica** a conduta de atribuir-se falsa identidade perante a **autoridade policial**, **ainda que em autodefesa** (**Súmula 522 do STJ**).",
       "Compete à Justiça **Federal** julgar o uso de documento falso quando apresentado a órgão federal; a competência se define pela **entidade ou órgão ao "
       "qual o documento foi apresentado**, não importando a qualificação do órgão expedidor (**Súmula 546 do STJ**).",
       "Quando o falso se **exaure no estelionato**, sem mais potencialidade lesiva, é por este **absorvido** (**Súmula 17 do STJ**).",
       "O crime de uso de documento falso é **formal**: consuma-se com a **apresentação** do documento, ainda que exigida pela autoridade (ex.: CNH falsa "
       "apresentada em blitz)."),

    h2("5. Sinal identificador de veículo e certames"),
    tb(["Crime", "Pena e pontos-chave"], [0.27, 0.73], [
        ("**Adulteração de sinal identificador de veículo** (art. 311, Lei 14.562/2023)", "Adulterar, remarcar ou suprimir número de **chassi**, monobloco, motor, "
         "**placa** ou qualquer sinal identificador de veículo automotor, elétrico, híbrido, **reboque**, semirreboque ou componente: reclusão de **3 a 6 anos** e "
         "multa; **+1/3** se no exercício da função pública. Também responde quem **licencia** veículo adulterado, **possui** ferramentas para adulteração ou "
         "**adquire, transporta ou usa** veículo que **devia saber** adulterado; no exercício de atividade **comercial**: **4 a 8 anos**"),
        ("**Fraudes em certames de interesse público** (art. 311-A)", "Utilizar ou divulgar indevidamente **conteúdo sigiloso** de concurso público, avaliação, "
         "vestibular ou exame: reclusão de **1 a 4 anos** e multa; **2 a 6** se há dano à administração; **+1/3** se cometido por funcionário público"),
    ]),
    nt("Trocar a placa do veículo por outra, ou colar **fita isolante** alterando seus caracteres, configura o art. 311, segundo o STJ."),

    h2("6. Como o Cebraspe cobra"),
    bl("Moeda falsa: **3 a 12**; recebida de boa-fé e repassada: **privilegiada**; grosseira: **estelionato** (Súm. 73).",
       "Material: **forma** falsa; ideológica: **conteúdo** falso.",
       "Cheque e testamento particular: documento **público** por equiparação; cartão: **particular**.",
       "Uso de documento falso: **mesma pena** da falsificação; o falsificador que usa responde **só** pelo falso.",
       "Falsa identidade perante a polícia em autodefesa: **crime** (Súm. 522).",
       "Falso exaurido no estelionato: **absorvido** (Súm. 17).",
       "Adulterar placa ou chassi: **3 a 6 anos**."),
]

QUIZ = quiz([
    ("C", "Quem, tendo recebido de boa-fé moeda falsa, a restitui à circulação depois de conhecer a falsidade, responde pela forma privilegiada do crime.", "Art. 289, § 2º."),
    ("E", "A utilização de papel-moeda grosseiramente falsificado configura crime de moeda falsa, de competência da Justiça Federal.",
     "Pode configurar estelionato, de competência da Justiça estadual (Súmula 73 do STJ)."),
    ("C", "Equipara-se a documento público, para fins penais, o título ao portador ou transmissível por endosso.", "Art. 297, § 2º."),
    ("E", "O cartão de crédito é equiparado a documento público.", "É equiparado a documento particular (art. 298, parágrafo único)."),
    ("C", "Na falsidade ideológica, o documento é formalmente verdadeiro, mas seu conteúdo é falso.", "Art. 299."),
    ("E", "A falsidade ideológica em documento particular tem a mesma pena que em documento público.", "Público: 1 a 5 anos; particular: 1 a 3 anos (art. 299)."),
    ("C", "O funcionário público que pratica falsidade ideológica prevalecendo-se do cargo tem a pena aumentada de um sexto.", "Art. 299, parágrafo único."),
    ("E", "O crime de uso de documento falso tem pena própria, inferior à da falsificação.", "Aplica-se a pena cominada à falsificação ou alteração (art. 304)."),
    ("C", "O agente que falsifica o documento e depois o usa responde apenas pela falsificação.", "O uso é *post factum* impunível."),
    ("E", "Não configura crime a conduta de atribuir-se falsa identidade perante a autoridade policial para ocultar maus antecedentes, por ser exercício de autodefesa.",
     "É típica (Súmula 522 do STJ)."),
    ("C", "A falsa identidade é crime expressamente subsidiário.", "Art. 307: se o fato não constitui elemento de crime mais grave."),
    ("E", "Quando o falso se exaure no estelionato, o agente responde pelos dois crimes em concurso material.", "O falso é absorvido (Súmula 17 do STJ)."),
    ("C", "A competência para julgar o uso de documento falso define-se em razão da entidade ou órgão ao qual foi apresentado o documento.", "Súmula 546 do STJ."),
    ("E", "O uso de CNH falsa só configura crime se o agente a apresentar espontaneamente, e não quando exigida pelo policial.",
     "Configura o crime também quando apresentada por exigência da autoridade."),
    ("C", "Adulterar a placa de veículo automotor configura o crime do art. 311 do CP.", "Adulteração de sinal identificador."),
    ("E", "Após a Lei 14.562/2023, o crime de adulteração de sinal identificador passou a ser punido com detenção.", "Reclusão de 3 a 6 anos e multa."),
    ("C", "Incorre nas penas do art. 311 quem adquire ou utiliza veículo que devia saber estar com sinal identificador adulterado.", "Art. 311, § 2º, III."),
    ("E", "Divulgar indevidamente o conteúdo sigiloso de concurso público não é crime, mas apenas ilícito administrativo.", "Art. 311-A."),
    ("C", "Usar como próprio documento de identidade alheio configura crime previsto no CP.", "Art. 308."),
    ("E", "O testamento particular é considerado documento particular para fins penais.", "É equiparado a documento público (art. 297, § 2º)."),
], 20)

SOURCES = ["CP, arts. 289 a 311-A, com a Lei 14.562/2023; Súmulas 17, 73, 522 e 546 do STJ.", SRC_A]
