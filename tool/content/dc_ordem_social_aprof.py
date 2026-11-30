# -- coding: utf-8 --
"""Direito Constitucional · Ordem social (arts. 193 a 232) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:ordem-social"
TOPIC_PM = "PMPE26_TEN:ordem-social"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-ordem-social-02", "DC", TOPIC, "aprofundado",
    "Ordem social", "Direito Constitucional · Título VIII da Constituição",
    "constitucional_ordem_social_aprofundado", "Constitucional_Ordem_Social_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Título VIII da CF/88",
    ["Ordem", "social"],
    ["Seguridade social, educação, cultura, desporto, comunicação social, meio ambiente,",
     "família, criança, idoso e indígenas, com 20 questões no estilo Cebraspe."],
    [("01", "Seguridade", "saúde, previdência e assistência social"),
     ("02", "Educação e cultura", "princípios, deveres do Estado e desporto"),
     ("03", "Comunicação e ambiente", "liberdade de imprensa e art. 225"),
     ("04", "Família e indígenas", "criança, adolescente, jovem, idoso e povos indígenas"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ordem social — Direito Constitucional",
    "Base: Constituição Federal de 1988, arts. 193 a 232, e jurisprudência do STF.", 150)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "O Título VIII é longo, e a banca cobra **literalidade**: quem tem direito a quê, “independentemente de contribuição” ou não, "
         "percentuais e idades. Concentre-se nos pontos marcados como **pegadinha** e nas tabelas; são eles que viram alternativa."),

    h2("1. Base e objetivo (art. 193)"),
    key("Texto da Constituição",
        "A ordem social tem como **base o primado do trabalho**, e como **objetivo o bem-estar e a justiça sociais**."),
    p("Não confunda com a **ordem econômica** (art. 170), que é **fundada na valorização do trabalho humano e na livre iniciativa** e tem por "
      "fim assegurar a todos existência digna, conforme os ditames da justiça social."),

    h2("2. Seguridade social (arts. 194 a 204)"),
    p("A seguridade social é o **conjunto integrado** de ações de iniciativa dos **Poderes Públicos e da sociedade**, destinado a assegurar os "
      "direitos relativos à **saúde**, à **previdência** e à **assistência social**."),
    tb(["Área", "Quem tem direito", "Contribuição"], [0.2, 0.44, 0.36], [
        ("**Saúde**", "**Todos** (direito de todos e dever do Estado)", "**Independe** de contribuição"),
        ("**Previdência**", "Os **segurados** e seus dependentes", "**Contributiva** e de filiação **obrigatória**"),
        ("**Assistência social**", "**Quem dela necessitar**", "**Independe** de contribuição"),
    ]),
    key("Objetivos da seguridade (art. 194, parágrafo único)",
        "I – **universalidade** da cobertura e do atendimento; II – **uniformidade e equivalência** dos benefícios e serviços às populações "
        "urbanas e rurais; III – **seletividade e distributividade** na prestação; IV – **irredutibilidade do valor** dos benefícios; V – "
        "**equidade** na forma de participação no custeio; VI – **diversidade da base de financiamento**; VII – caráter **democrático e "
        "descentralizado** da administração, com gestão **quadripartite** (trabalhadores, empregadores, aposentados e Governo)."),
    h3("Saúde"),
    bl("“A saúde é direito de todos e dever do Estado, garantido mediante políticas sociais e econômicas (...) e ao acesso **universal e "
       "igualitário** às ações e serviços” (art. 196).",
       "As ações e serviços de saúde são de **relevância pública** (art. 197).",
       "**SUS** (art. 198): rede **regionalizada e hierarquizada**, com as diretrizes de **descentralização** (direção única em cada esfera), "
       "**atendimento integral** (prioridade para as atividades preventivas) e **participação da comunidade**.",
       "A assistência à saúde é **livre à iniciativa privada**, que pode participar do SUS de forma **complementar**, com preferência para "
       "entidades **filantrópicas e sem fins lucrativos** (art. 199). É **vedada** a destinação de recursos públicos para auxílios ou "
       "subvenções a instituições privadas **com fins lucrativos**.",
       "É vedada a **comercialização** de órgãos, tecidos, sangue e derivados (art. 199, § 4º)."),
    h3("Previdência e assistência"),
    bl("A previdência é organizada sob a forma de **regime geral**, de caráter **contributivo** e filiação **obrigatória**, observados "
       "critérios que preservem o **equilíbrio financeiro e atuarial** (art. 201).",
       "Nenhum benefício que substitua o salário de contribuição ou o rendimento do trabalho terá valor mensal **inferior ao salário mínimo**.",
       "A assistência social será prestada **a quem dela necessitar, independentemente de contribuição** (art. 203).",
       "**Benefício de prestação continuada (BPC)**: garantia de **um salário mínimo** mensal à **pessoa com deficiência** e ao **idoso** que "
       "comprovem não possuir meios de prover à própria manutenção ou de tê-la provida por sua família (art. 203, V)."),
    trap("Pegadinha: quem contribui",
         "Só a **previdência** é contributiva. A banca escreve “a assistência social será prestada a quem dela necessitar, **mediante "
         "contribuição**” ou “a saúde é garantida aos **segurados**”. As duas estão erradas."),

    h2("3. Educação (arts. 205 a 214)"),
    key("Art. 205",
        "A educação, direito de todos e **dever do Estado e da família**, será promovida e incentivada com a **colaboração da sociedade**, "
        "visando ao pleno desenvolvimento da pessoa, seu preparo para o exercício da cidadania e sua qualificação para o trabalho."),
    tb(["Regra", "Conteúdo"], [0.3, 0.7], [
        ("Obrigatoriedade (art. 208, I)", "Educação básica **obrigatória e gratuita dos 4 aos 17 anos**, assegurada a oferta gratuita a quem não teve acesso na idade própria"),
        ("Creche e pré-escola (art. 208, IV)", "Educação infantil às crianças **até 5 anos** de idade"),
        ("Direito subjetivo (art. 208, § 1º)", "O acesso ao ensino obrigatório e gratuito é **direito público subjetivo**; o não oferecimento importa **responsabilidade da autoridade**"),
        ("Gratuidade (art. 206, IV)", "Ensino público **gratuito** em estabelecimentos **oficiais** (SV 12: taxa de matrícula em universidade pública é inconstitucional)"),
        ("Universidades (art. 207)", "**Autonomia** didático-científica, administrativa e de gestão financeira e patrimonial; indissociabilidade entre ensino, pesquisa e extensão"),
        ("Ensino religioso (art. 210, § 1º)", "De **matrícula facultativa**, nos horários normais das escolas públicas de ensino fundamental (STF admitiu o modelo confessional, ADI 4.439)"),
        ("Vinculação de receita (art. 212)", "A **União** aplica, no mínimo, **18%**; **Estados, DF e Municípios**, no mínimo, **25%** da receita de impostos, inclusive transferências"),
        ("Atuação prioritária (art. 211)", "**Municípios**: ensino fundamental e educação infantil. **Estados e DF**: ensino fundamental e médio"),
    ]),
    bl("Princípios do ensino (art. 206): igualdade de condições de acesso e permanência; liberdade de aprender, ensinar, pesquisar; "
       "**pluralismo de ideias** e de concepções pedagógicas; gratuidade do ensino público; valorização dos profissionais; **gestão "
       "democrática** do ensino público; garantia de padrão de qualidade; piso salarial profissional nacional.",
       "O ensino é **livre à iniciativa privada**, atendidas as normas gerais e mediante autorização e avaliação do Poder Público (art. 209)."),

    h2("4. Cultura, desporto, ciência e tecnologia"),
    bl("**Cultura** (arts. 215 e 216): o Estado garante o pleno exercício dos direitos culturais. O **patrimônio cultural** brasileiro é "
       "protegido por inventários, registros, vigilância, **tombamento** e desapropriação. Ficam **tombados** os documentos e sítios detentores "
       "de reminiscências históricas dos antigos **quilombos** (art. 216, § 5º).",
       "**Desporto** (art. 217): dever do Estado fomentar práticas desportivas. O Judiciário **só admitirá** ações relativas à disciplina e às "
       "competições desportivas **após esgotarem-se as instâncias da Justiça Desportiva**, que tem prazo máximo de **60 dias** para a decisão "
       "final.",
       "**Ciência, tecnologia e inovação** (arts. 218 a 219-B): o Estado promove e incentiva o desenvolvimento científico, a pesquisa e a "
       "capacitação tecnológica."),

    h2("5. Comunicação social (arts. 220 a 224)"),
    bl("A manifestação do pensamento, a criação, a expressão e a informação **não sofrerão qualquer restrição**, observado o disposto na "
       "Constituição (art. 220).",
       "**Nenhuma lei** conterá dispositivo que possa constituir **embaraço à plena liberdade de informação jornalística**. É **vedada toda "
       "e qualquer censura** de natureza política, ideológica e artística (art. 220, §§ 1º e 2º).",
       "A publicação de veículo impresso de comunicação **independe de licença** de autoridade (art. 220, § 6º).",
       "Os meios de comunicação social **não podem**, direta ou indiretamente, ser objeto de **monopólio ou oligopólio** (art. 220, § 5º).",
       "A propriedade de empresa jornalística e de radiodifusão é privativa de **brasileiros natos ou naturalizados há mais de dez anos**, ou "
       "de pessoas jurídicas constituídas sob as leis brasileiras e com sede no País; pelo menos **70%** do capital total e votante deve "
       "pertencer, direta ou indiretamente, a brasileiros natos ou naturalizados há mais de dez anos (art. 222).",
       "O STF declarou **não recepcionada** a Lei de Imprensa (ADPF 130) e afastou a exigência de **diploma** para jornalista (RE 511.961)."),

    h2("6. Meio ambiente (art. 225)"),
    key("Caput do art. 225",
        "Todos têm direito ao **meio ambiente ecologicamente equilibrado**, **bem de uso comum do povo** e essencial à sadia qualidade de "
        "vida, impondo-se ao **Poder Público e à coletividade** o dever de defendê-lo e preservá-lo para as **presentes e futuras gerações**."),
    bl("Exige-se, na forma da lei, **estudo prévio de impacto ambiental**, a que se dará **publicidade**, para instalação de obra ou "
       "atividade **potencialmente causadora de significativa degradação** (art. 225, § 1º, IV).",
       "As condutas lesivas ao meio ambiente sujeitam os infratores, **pessoas físicas ou jurídicas**, a sanções **penais e administrativas**, "
       "independentemente da obrigação de **reparar os danos** (§ 3º). É a base constitucional da **responsabilidade penal da pessoa jurídica**.",
       "São **patrimônio nacional** a **Floresta Amazônica** brasileira, a **Mata Atlântica**, a **Serra do Mar**, o **Pantanal "
       "Mato-Grossense** e a **Zona Costeira** (§ 4º). O Cerrado e a Caatinga **não** estão na lista.",
       "As usinas que operem com **reator nuclear** devem ter sua localização definida em **lei federal** (§ 6º).",
       "Não se consideram cruéis as práticas desportivas que utilizem animais, desde que sejam **manifestações culturais** registradas como "
       "patrimônio cultural, regulamentadas por lei que assegure o bem-estar dos animais (§ 7º, incluído pela EC 96/2017, após o STF julgar a "
       "vaquejada)."),
    trap("Pegadinha: bem de uso comum",
         "O meio ambiente é **bem de uso comum do povo**, não “bem da União” nem “bem dominical”. E o dever de preservá-lo é do **Poder "
         "Público e da coletividade**, não só do Estado."),

    h2("7. Família, criança, adolescente, jovem e idoso (arts. 226 a 230)"),
    bl("A família, **base da sociedade**, tem **especial proteção do Estado**. O casamento é civil e **gratuita a celebração**; o casamento "
       "religioso tem efeito civil, nos termos da lei (art. 226).",
       "É reconhecida a **união estável** entre o homem e a mulher como entidade familiar (§ 3º); o STF estendeu o reconhecimento à **união "
       "homoafetiva** (ADI 4.277 e ADPF 132).",
       "O casamento civil **pode ser dissolvido pelo divórcio** (§ 6º, na redação da EC 66/2010, que **extinguiu** a exigência de separação "
       "prévia).",
       "O **planejamento familiar** é **livre decisão do casal**, vedada qualquer forma coercitiva por instituições oficiais ou privadas (§ 7º).",
       "O Estado cria mecanismos para **coibir a violência no âmbito das relações familiares** (§ 8º) — base da Lei Maria da Penha."),
    key("Art. 227 — prioridade absoluta",
        "É dever da **família, da sociedade e do Estado** assegurar à **criança, ao adolescente e ao jovem**, com **absoluta prioridade**, o "
        "direito à vida, à saúde, à alimentação, à educação, ao lazer, à profissionalização, à cultura, à dignidade, ao respeito, à liberdade e "
        "à convivência familiar e comunitária, além de colocá-los a salvo de toda forma de negligência, discriminação, exploração, violência, "
        "crueldade e opressão. (O **jovem** foi incluído pela **EC 65/2010**.)"),
    bl("A lei punirá severamente o **abuso, a violência e a exploração sexual** da criança e do adolescente (art. 227, § 4º).",
       "Os **filhos**, havidos ou não da relação do casamento, ou por adoção, terão os **mesmos direitos e qualificações**, proibidas "
       "designações discriminatórias (art. 227, § 6º).",
       "Idade mínima para o trabalho: **16 anos**, salvo na condição de **aprendiz, a partir de 14** (art. 7º, XXXIII, aplicado no art. 227, § 3º).",
       "São **penalmente inimputáveis** os **menores de dezoito anos**, sujeitos às normas da legislação especial (art. 228).",
       "Os pais têm o dever de assistir, criar e educar os filhos menores, e os filhos maiores têm o dever de ajudar e amparar os pais na "
       "velhice, carência ou enfermidade (art. 229).",
       "**Idosos** (art. 230): amparo pela família, sociedade e Estado; os programas de amparo serão executados **preferencialmente em seus "
       "lares**; aos **maiores de 65 anos** é garantida a **gratuidade dos transportes coletivos urbanos**."),

    h2("8. Indígenas (arts. 231 e 232)"),
    bl("São reconhecidos aos índios sua organização social, costumes, línguas, crenças e tradições, e os **direitos originários** sobre as "
       "terras que **tradicionalmente ocupam**, competindo à **União** demarcá-las, protegê-las e fazer respeitar todos os seus bens.",
       "As terras tradicionalmente ocupadas pelos índios são **bens da União** (art. 20, XI), destinam-se a sua **posse permanente**, cabendo-lhes "
       "o **usufruto exclusivo** das riquezas do solo, dos rios e dos lagos nelas existentes.",
       "São **inalienáveis e indisponíveis**, e os direitos sobre elas, **imprescritíveis** (§ 4º).",
       "É **vedada a remoção** dos grupos indígenas de suas terras, salvo, **ad referendum do Congresso Nacional**, em caso de **catástrofe ou "
       "epidemia** que ponha em risco sua população, ou no interesse da soberania do País, **após deliberação do Congresso**, garantido o "
       "**retorno imediato** logo que cesse o risco (§ 5º).",
       "O aproveitamento dos recursos hídricos e a lavra de riquezas minerais em terras indígenas dependem de **autorização do Congresso "
       "Nacional**, ouvidas as comunidades afetadas (§ 3º).",
       "Os índios, suas comunidades e organizações são **partes legítimas para ingressar em juízo** em defesa de seus direitos, intervindo o "
       "**Ministério Público** em todos os atos do processo (art. 232).",
       "Em 2023, o STF rejeitou a tese do **marco temporal** (RE 1.017.365, Tema 1.031). O assunto segue em debate com a Lei 14.701/2023."),

    h2("9. Como o Cebraspe cobra"),
    bl("**Seguridade**: saúde e assistência **independem** de contribuição; previdência é **contributiva**.",
       "**Objetivos** do art. 194 (universalidade, seletividade, irredutibilidade, gestão quadripartite).",
       "**Educação**: 4 a 17 anos; 18% União, 25% demais entes; ensino religioso facultativo.",
       "**Desporto**: esgotar a Justiça Desportiva; 60 dias.",
       "**Comunicação**: 10 anos e 70% de capital de brasileiros; vedação de censura.",
       "**Meio ambiente**: bem de uso comum; EIA; patrimônio nacional (lista fechada); responsabilidade penal da pessoa jurídica.",
       "**Família e idosos**: divórcio direto; prioridade absoluta; inimputabilidade aos 18; transporte gratuito aos 65.",
       "**Indígenas**: bens da União, posse permanente, usufruto exclusivo, remoção só excepcional."),
]

QUIZ = quiz([
    ("C", "A ordem social tem como base o primado do trabalho e como objetivo o bem-estar e a justiça sociais.",
     "Art. 193 da Constituição."),
    ("E", "A assistência social será prestada a quem dela necessitar, mediante contribuição à seguridade social.",
     "A assistência social independe de contribuição (art. 203). Só a previdência é contributiva."),
    ("C", "A saúde é direito de todos e dever do Estado, garantido mediante acesso universal e igualitário às ações e serviços para sua promoção, proteção e recuperação.",
     "Art. 196."),
    ("E", "As instituições privadas com fins lucrativos podem receber recursos públicos para auxílios ou subvenções, desde que participem do SUS.",
     "É vedada a destinação de recursos públicos para auxílios ou subvenções às instituições privadas com fins lucrativos (art. 199, § 2º)."),
    ("C", "A Constituição garante um salário mínimo de benefício mensal à pessoa com deficiência e ao idoso que comprovem não possuir meios de prover a própria manutenção ou de tê-la provida por sua família.",
     "É o benefício de prestação continuada (art. 203, V)."),
    ("E", "A educação básica é obrigatória e gratuita dos seis aos quatorze anos de idade.",
     "Desde a EC 59/2009, a educação básica é obrigatória e gratuita dos 4 aos 17 anos (art. 208, I)."),
    ("C", "A União aplicará, anualmente, nunca menos de dezoito por cento, e os estados, o Distrito Federal e os municípios, vinte e cinco por cento, no mínimo, da receita resultante de impostos na manutenção e desenvolvimento do ensino.",
     "Art. 212."),
    ("E", "O Poder Judiciário pode admitir ações relativas à disciplina e às competições desportivas independentemente do esgotamento das instâncias da Justiça Desportiva.",
     "O Judiciário só admite essas ações após esgotadas as instâncias da Justiça Desportiva (art. 217, § 1º)."),
    ("C", "É vedada toda e qualquer censura de natureza política, ideológica e artística.",
     "Art. 220, § 2º."),
    ("E", "A Floresta Amazônica, a Mata Atlântica, o Cerrado e a Caatinga são patrimônio nacional, nos termos do art. 225, § 4º, da Constituição.",
     "A lista é: Floresta Amazônica, Mata Atlântica, Serra do Mar, Pantanal Mato-Grossense e Zona Costeira. Cerrado e Caatinga não constam."),

    ("C", "As condutas e atividades consideradas lesivas ao meio ambiente sujeitarão os infratores, pessoas físicas ou jurídicas, a sanções penais e administrativas, independentemente da obrigação de reparar os danos causados.",
     "Art. 225, § 3º, base da responsabilidade penal da pessoa jurídica."),
    ("E", "O meio ambiente ecologicamente equilibrado é bem da União, cabendo exclusivamente ao poder público o dever de defendê-lo.",
     "É bem de uso comum do povo, e o dever de defendê-lo cabe ao Poder Público e à coletividade."),
    ("C", "Segundo a Constituição, o casamento civil pode ser dissolvido pelo divórcio, sem exigência de prévia separação judicial ou de prazo.",
     "Redação dada pela EC 66/2010 ao art. 226, § 6º."),
    ("E", "O planejamento familiar é de livre decisão do casal, cabendo às instituições oficiais adotar medidas coercitivas quando necessário ao controle demográfico.",
     "É vedada qualquer forma coercitiva por instituições oficiais ou privadas (art. 226, § 7º)."),
    ("C", "É dever da família, da sociedade e do Estado assegurar à criança, ao adolescente e ao jovem, com absoluta prioridade, o direito à vida, à saúde e à educação, entre outros.",
     "Art. 227, caput, com a inclusão do jovem pela EC 65/2010."),
    ("E", "São penalmente inimputáveis os menores de dezesseis anos, sujeitos às normas da legislação especial.",
     "A inimputabilidade alcança os menores de dezoito anos (art. 228)."),
    ("C", "Aos maiores de sessenta e cinco anos é garantida a gratuidade dos transportes coletivos urbanos.",
     "Art. 230, § 2º."),
    ("E", "As terras tradicionalmente ocupadas pelos índios são bens dos estados em que se localizam, cabendo-lhes a demarcação.",
     "São bens da União (art. 20, XI), e compete à União demarcá-las (art. 231)."),
    ("C", "É vedada a remoção dos grupos indígenas de suas terras, salvo, ad referendum do Congresso Nacional, em caso de catástrofe ou epidemia que ponha em risco sua população, garantido o retorno imediato logo que cesse o risco.",
     "Art. 231, § 5º, que também admite a remoção no interesse da soberania do País, após deliberação do Congresso."),
    ("E", "A propriedade de empresa jornalística é privativa de brasileiros natos.",
     "Também pode pertencer a naturalizados há mais de dez anos ou a pessoas jurídicas constituídas sob as leis brasileiras e com sede no País (art. 222)."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 7º, XXXIII, 20, XI, 170, 193 a 232; Emendas Constitucionais 59/2009, 65/2010, 66/2010 e 96/2017.",
    "Supremo Tribunal Federal: Súmula Vinculante 12; ADI 4.439 (ensino religioso); ADPF 130 (Lei de Imprensa); RE 511.961 (diploma de "
    "jornalista); ADI 4.277 e ADPF 132 (união homoafetiva); RE 1.017.365 (marco temporal).",
    "Doutrina: Pedro Lenza, Direito constitucional; Alexandre de Moraes, Direito constitucional.",
    SRC_A,
]
