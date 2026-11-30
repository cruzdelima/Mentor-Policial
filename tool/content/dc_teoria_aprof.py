# -- coding: utf-8 --
"""Direito Constitucional · Teoria da Constituição: conceito, classificação e estrutura — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:teoria-da-constituicao-conceito-classificacao-e"
TOPIC_PM = "PMPE26_TEN:teoria-da-constituicao-conceito-classificacao-e"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-teoria-02", "DC", TOPIC, "aprofundado",
    "Teoria da Constituição: conceito, classificação e estrutura", "Direito Constitucional · Teoria da Constituição",
    "constitucional_teoria_aprofundado", "Constitucional_Teoria_da_Constituicao_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Teoria da Constituição",
    ["Teoria da", "Constituição"],
    ["Conceito, classificações, histórico, elementos e estrutura da Constituição de 1988,",
     "com 20 questões no estilo Cebraspe."],
    [("01", "Conceito", "sentidos sociológico, político, jurídico e cultural"),
     ("02", "Classificação", "origem, forma, estabilidade, extensão, conteúdo e finalidade"),
     ("03", "Histórico", "as sete constituições do Brasil, de 1824 a 1988"),
     ("04", "Elementos e estrutura", "preâmbulo, parte dogmática e ADCT"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Constituição: conceito, classificação, histórico, elementos e estrutura — Direito Constitucional",
    "Base: Constituição Federal de 1988, doutrina constitucional e jurisprudência do STF.", 150)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "É o assunto de abertura do edital e cai como **teoria pura**: a banca pede o nome de uma concepção (Lassalle, Schmitt, Kelsen), "
         "a classificação da Constituição de 1988 ou o conceito de um elemento. Decore as **palavras-chave** de cada autor e de cada "
         "classificação, resolva as 20 questões e revise pelo **resumo**."),

    h2("1. O que é Constituição"),
    p("Constituição é a **lei fundamental e suprema** de um Estado. Ela organiza o poder político (quem governa, como e com que limites), "
      "define a forma de Estado e de governo, distribui competências e declara os **direitos e garantias fundamentais**. Toda a ordem "
      "jurídica retira dela o seu fundamento de validade: é a ideia de **supremacia da Constituição**."),
    bl("**Objeto** da Constituição: estruturar o Estado, organizar e limitar o poder e proteger os direitos fundamentais.",
       "**Constitucionalismo**: movimento que defende um governo limitado por uma Constituição. Marcos: Magna Carta (1215), constituições "
       "dos EUA (1787) e da França (1791).",
       "**Constitucionalismo social**: as constituições passam a prever direitos sociais (México, 1917; Weimar, 1919). No Brasil, a primeira "
       "foi a de **1934**.",
       "**Neoconstitucionalismo**: após a Segunda Guerra, a Constituição ganha **força normativa**, os princípios passam a ser normas e a "
       "**dignidade da pessoa humana** vira o centro do sistema."),

    h2("2. As concepções (sentidos) de Constituição"),
    tb(["Sentido", "Autor", "Ideia central", "Palavra-chave"], [0.15, 0.17, 0.46, 0.22], [
        ("Sociológico", "**Ferdinand Lassalle**", "A Constituição real é a soma dos **fatores reais de poder** que regem a sociedade. Se o texto escrito "
         "não corresponde a esses fatores, ele não passa de uma **folha de papel**.", "fatores reais de poder; folha de papel"),
        ("Político", "**Carl Schmitt**", "A Constituição é a **decisão política fundamental** do titular do poder constituinte. Distingue a "
         "**Constituição** (as decisões fundamentais) das **leis constitucionais** (o que está no texto, mas não é essencial).", "decisão política fundamental"),
        ("Jurídico", "**Hans Kelsen**", "A Constituição é **norma pura**, o topo do ordenamento (pirâmide). Em sentido **lógico-jurídico**, é a "
         "**norma hipotética fundamental** (pressuposta); em sentido **jurídico-positivo**, é a Constituição escrita, norma positiva suprema.", "norma pura; norma hipotética fundamental"),
        ("Culturalista", "Meirelles Teixeira e outros", "A Constituição é produto da **cultura** e, ao mesmo tempo, condiciona a cultura. Reúne "
         "os aspectos sociológico, político e jurídico (**Constituição total**).", "Constituição total"),
    ]),
    p("**Konrad Hesse** respondeu a Lassalle com a obra **A força normativa da Constituição**: o texto constitucional não é mera folha de "
      "papel; ele também conforma a realidade, desde que haja **vontade de Constituição**."),
    trap("Pegadinha: trocar os autores",
         "“Fatores reais de poder” e “folha de papel” são de **Lassalle** (sociológico). “Decisão política fundamental” é de **Schmitt** "
         "(político). “Norma hipotética fundamental” e “pirâmide” são de **Kelsen** (jurídico). “Força normativa” é de **Hesse**. "
         "A banca costuma pôr a expressão certa ao lado do autor errado."),

    h2("3. Classificações das constituições"),
    tb(["Critério", "Tipos", "Explicação"], [0.17, 0.27, 0.56], [
        ("Origem", "**Promulgada** (democrática, popular)", "Elaborada por uma assembleia de representantes do povo. Ex.: 1891, 1934, 1946 e **1988**."),
        ("", "**Outorgada** (imposta)", "Imposta pelo governante, sem participação popular. Ex.: 1824, 1937, 1967 (para a maioria) e a EC 1/1969."),
        ("", "**Cesarista** (bonapartista)", "Elaborada pelo governante e depois submetida a **referendo** popular, só para dar aparência democrática."),
        ("", "**Pactuada** (dualista)", "Resulta de um pacto entre forças políticas rivais (ex.: rei e parlamento). Ex.: Magna Carta de 1215."),
        ("Forma", "**Escrita** × **não escrita**", "Escrita: sistematizada em documento. Não escrita (costumeira): baseada em costumes, jurisprudência e "
         "textos esparsos (ex.: Inglaterra)."),
        ("Sistematização", "**Codificada** × **legal**", "Codificada (unitária): um só documento. Legal (variada, inorgânica): vários documentos esparsos."),
        ("Modo de elaboração", "**Dogmática** × **histórica**", "Dogmática: feita de uma vez, por um órgão constituinte, com os dogmas do momento "
         "(sempre escrita). Histórica: formada lentamente ao longo do tempo (não escrita)."),
        ("Estabilidade", "**Imutável**, **rígida**, **flexível**, **semirrígida**", "Rígida: alteração por processo **mais difícil** que o das leis. "
         "Flexível: alterada como lei comum. Semirrígida: parte rígida, parte flexível (ex.: **1824**, art. 178). **Super-rígida** (Alexandre de "
         "Moraes): rígida com núcleo imutável (cláusulas pétreas)."),
        ("Extensão", "**Analítica** × **sintética**", "Analítica (prolixa): longa, detalhista (ex.: **1988**). Sintética (concisa): só princípios e "
         "organização do Estado (ex.: EUA, 1787)."),
        ("Conteúdo", "**Material** × **formal**", "Material: só o que trata de matéria essencialmente constitucional (organização do poder e direitos "
         "fundamentais), esteja onde estiver. Formal: tudo o que está no documento solene, **qualquer que seja o assunto**."),
        ("Finalidade", "**Garantia**, **balanço**, **dirigente**", "Garantia: limita o poder e protege liberdades (liberal). Balanço: registra o estágio "
         "de uma sociedade (socialistas). Dirigente: traça **programas e metas** para o Estado (normas programáticas)."),
        ("Ideologia", "**Ortodoxa** × **eclética**", "Ortodoxa: uma só ideologia. Eclética (compromissória): concilia ideologias diferentes."),
        ("Correspondência com a realidade (Loewenstein)", "**Normativa**, **nominal**, **semântica**", "Normativa: o processo de poder se submete a ela. "
         "Nominal: tem intenção de regular, mas ainda não corresponde à realidade. Semântica: só legitima quem já está no poder."),
    ]),
    nt("Na classificação ontológica de **Karl Loewenstein**, a imagem clássica é a da roupa: a normativa é a roupa **sob medida**; a nominal, "
       "a roupa **larga** demais, ainda à espera do corpo; a semântica, um **disfarce**."),

    h2("4. Como se classifica a Constituição de 1988"),
    key("CF/88 — classificação mais cobrada",
        "**Promulgada** (democrática), **escrita**, **codificada**, **dogmática**, **rígida** (super-rígida para parte da doutrina), **formal**, "
        "**analítica**, **dirigente**, **eclética** e, quanto à realidade, **normativa** (pretensão; parte da doutrina a vê como nominal)."),
    bl("**Rígida**: emenda exige proposta qualificada, votação em **dois turnos** em cada Casa e aprovação por **três quintos** (art. 60).",
       "**Formal**: tudo o que está no texto tem status constitucional, mesmo que o assunto não seja tipicamente constitucional. "
       "Exemplo clássico: o **Colégio Pedro II** mantido na órbita federal (art. 242, § 2º).",
       "**Dirigente**: está cheia de normas programáticas (ex.: arts. 3º, 196, 205, 215).",
       "**Eclética**: combina livre iniciativa com valorização do trabalho e justiça social (art. 170)."),
    trap("Pegadinha: rígida não é imutável",
         "A CF/88 é **rígida**, mas **pode ser emendada**. O que não pode é a emenda **tendente a abolir** as cláusulas pétreas. Por isso parte "
         "da doutrina usa “super-rígida”. Constituição **imutável** é a que não admite nenhuma alteração."),

    h2("5. Histórico das constituições brasileiras"),
    tb(["Constituição", "Origem", "Marcas"], [0.14, 0.18, 0.68], [
        ("1824", "Outorgada", "Império; **Poder Moderador** do imperador; religião oficial católica; **semirrígida**; a mais longa da história (65 anos)."),
        ("1891", "Promulgada", "**República** e **federação**; presidencialismo; Estado laico; habeas corpus constitucional; controle **difuso** de constitucionalidade."),
        ("1934", "Promulgada", "Primeira **social** (direitos trabalhistas); **voto feminino** e secreto; Justiça Eleitoral; mandado de segurança; ação popular."),
        ("1937", "Outorgada", "Estado Novo de Getúlio Vargas; “**Polaca**”; concentração de poder; pena de morte para crimes políticos."),
        ("1946", "Promulgada", "Redemocratização; restabelece direitos e garantias; independência dos Poderes."),
        ("1967", "Outorgada (para a maioria)", "Regime militar; aprovada por um Congresso sem liberdade; concentração no Executivo; somada aos Atos Institucionais (AI-5, 1968)."),
        ("EC 1/1969", "Outorgada", "Editada pela junta militar; muitos a tratam como nova Constituição."),
        ("1988", "Promulgada", "“**Constituição Cidadã**” (Ulysses Guimarães); ampla declaração de direitos; remédios novos (mandado de injunção, habeas data, MS coletivo)."),
    ]),
    nt("São **sete** constituições (1824, 1891, 1934, 1937, 1946, 1967 e 1988), ou **oito** para quem conta a EC 1/1969 como Constituição autônoma."),

    h2("6. Elementos da Constituição"),
    p("Classificação de **José Afonso da Silva**, muito cobrada: as normas da Constituição têm naturezas diferentes e podem ser agrupadas em "
      "cinco categorias de **elementos**."),
    tb(["Elemento", "O que regula", "Exemplos na CF/88"], [0.27, 0.36, 0.37], [
        ("**Orgânicos**", "A estrutura do Estado e do poder", "Títulos III (Organização do Estado) e IV (Organização dos Poderes); Forças Armadas e segurança pública"),
        ("**Limitativos**", "Os limites ao poder estatal: direitos e garantias individuais", "Título II, **exceto** os direitos sociais"),
        ("**Socioideológicos**", "O compromisso do Estado social: direitos sociais e intervenção na economia", "Direitos sociais (arts. 6º a 11); Títulos VII (Ordem Econômica) e VIII (Ordem Social)"),
        ("**De estabilização constitucional**", "A defesa da Constituição, do Estado e da democracia em crise", "Controle de constitucionalidade; intervenção; estado de defesa e de sítio; processo de emenda (art. 60)"),
        ("**Formais de aplicabilidade**", "As regras de aplicação da própria Constituição", "**Preâmbulo**; ADCT; art. 5º, § 1º (aplicação imediata dos direitos fundamentais)"),
    ]),
    trap("Pegadinha: direitos sociais",
         "Os direitos **individuais** são elementos **limitativos**; os direitos **sociais** são elementos **socioideológicos**. E o "
         "**preâmbulo** é elemento **formal de aplicabilidade**, não limitativo."),

    h2("7. Estrutura da Constituição de 1988"),
    p("A Constituição de 1988 tem três partes: **preâmbulo**, **parte dogmática** (o corpo permanente, arts. 1º a 250, distribuídos em "
      "**nove títulos**) e **Ato das Disposições Constitucionais Transitórias (ADCT)**."),
    tb(["Parte", "O que é", "Natureza"], [0.2, 0.44, 0.36], [
        ("Preâmbulo", "Introdução que anuncia os valores da nova ordem (“Nós, representantes do povo brasileiro...”), com menção a Deus",
         "**Sem força normativa** (STF, ADI 2.076): não é parâmetro de controle nem norma de reprodução obrigatória; serve de **diretriz de interpretação**"),
        ("Parte dogmática", "Títulos I a IX: princípios, direitos, organização do Estado e dos Poderes, defesa do Estado, tributação, ordens econômica e social, disposições gerais",
         "Normas constitucionais com plena hierarquia"),
        ("ADCT", "Regras de transição entre a ordem antiga e a nova (e outras inseridas por emenda)",
         "**Tem força normativa** e a **mesma hierarquia** das demais normas constitucionais; pode ser alterado por emenda; muitas normas já se **exauriram**"),
    ]),
    tb(["Título", "Assunto"], [0.16, 0.84], [
        ("I", "Princípios fundamentais (arts. 1º a 4º)"),
        ("II", "Direitos e garantias fundamentais (arts. 5º a 17)"),
        ("III", "Organização do Estado (arts. 18 a 43)"),
        ("IV", "Organização dos Poderes (arts. 44 a 135)"),
        ("V", "Defesa do Estado e das instituições democráticas (arts. 136 a 144-A)"),
        ("VI", "Tributação e orçamento (arts. 145 a 169)"),
        ("VII", "Ordem econômica e financeira (arts. 170 a 192)"),
        ("VIII", "Ordem social (arts. 193 a 232)"),
        ("IX", "Disposições constitucionais gerais (arts. 233 a 250)"),
    ]),
    bl("Não há **hierarquia** entre normas constitucionais originárias (princípio da **unidade da Constituição**). O STF não admite a tese de "
       "“normas constitucionais inconstitucionais” originárias (ADI 815).",
       "Normas incluídas por **emenda** podem ser declaradas inconstitucionais se violarem cláusula pétrea ou o processo do art. 60.",
       "Os **tratados de direitos humanos** aprovados em cada Casa do Congresso, em **dois turnos**, por **três quintos** dos votos, equivalem "
       "a **emendas constitucionais** (art. 5º, § 3º). Os demais tratados de direitos humanos têm status **supralegal** (STF, RE 466.343)."),

    h2("8. Supremacia e bloco de constitucionalidade"),
    bl("**Supremacia material**: decorre do conteúdo (toda Constituição tem).",
       "**Supremacia formal**: decorre da **rigidez**; é ela que permite o **controle de constitucionalidade**.",
       "**Bloco de constitucionalidade**: conjunto de normas com status constitucional que servem de parâmetro de controle: o texto da "
       "Constituição, as emendas, o ADCT e os tratados de direitos humanos aprovados pelo rito do art. 5º, § 3º (ex.: Convenção sobre os "
       "Direitos das Pessoas com Deficiência)."),

    h2("9. Como o Cebraspe cobra"),
    bl("**Autor × concepção**: Lassalle (sociológica), Schmitt (política), Kelsen (jurídica), Hesse (força normativa).",
       "**Classificação da CF/88**: promulgada, escrita, dogmática, rígida, formal, analítica, dirigente, eclética.",
       "**Conceitos de classificação**: cesarista × outorgada; semirrígida (1824); material × formal.",
       "**Elementos**: limitativos (direitos individuais) × socioideológicos (direitos sociais); preâmbulo como elemento formal de aplicabilidade.",
       "**Estrutura**: preâmbulo sem força normativa; ADCT com força normativa e mesma hierarquia.",
       "**Histórico**: primeira republicana (1891), primeira social e com voto feminino (1934), Polaca (1937)."),
]

QUIZ = quiz([
    ("C", "Para Ferdinand Lassalle, a Constituição real de um país corresponde à soma dos fatores reais de poder que nele atuam, e a Constituição escrita que não os reflita não passa de uma folha de papel.",
     "É a concepção sociológica de Lassalle."),
    ("E", "A concepção política de Constituição, formulada por Hans Kelsen, entende a Constituição como a decisão política fundamental do titular do poder constituinte.",
     "A concepção política é de Carl Schmitt. Kelsen formulou a concepção jurídica (norma pura)."),
    ("C", "No sentido lógico-jurídico, Kelsen trata a Constituição como norma hipotética fundamental, pressuposta, que dá validade à Constituição positiva.",
     "No sentido jurídico-positivo, a Constituição é a norma positiva suprema; no lógico-jurídico, a norma fundamental pressuposta."),
    ("E", "A Constituição de 1988 classifica-se como outorgada, uma vez que foi elaborada por Assembleia Nacional Constituinte convocada por emenda constitucional.",
     "A CF/88 é promulgada (democrática): elaborada por representantes eleitos pelo povo."),
    ("C", "Constituição cesarista é aquela elaborada pelo detentor do poder e submetida a referendo popular, que apenas ratifica a vontade do governante.",
     "É a constituição bonapartista: a consulta popular serve só de fachada democrática."),
    ("C", "Quanto à estabilidade, a Constituição de 1824 é apontada como exemplo de constituição semirrígida, pois apenas parte de seu texto exigia processo especial de alteração.",
     "O art. 178 da Carta de 1824 só considerava constitucional o que tratasse dos limites dos Poderes e dos direitos políticos e individuais."),
    ("E", "Por ser rígida, a Constituição de 1988 não admite alteração de seu texto, salvo por meio de nova Assembleia Constituinte.",
     "Rígida não é imutável: a CF/88 pode ser emendada pelo processo qualificado do art. 60, respeitadas as cláusulas pétreas."),
    ("C", "Em sentido formal, é constitucional toda norma inserida no texto da Constituição, independentemente de seu conteúdo.",
     "É o critério formal; por ele, até normas sem conteúdo tipicamente constitucional têm status constitucional."),
    ("E", "Segundo a classificação de José Afonso da Silva, os direitos sociais integram os elementos limitativos da Constituição.",
     "Os direitos sociais são elementos socioideológicos. Os limitativos são os direitos e garantias individuais."),
    ("C", "O Ato das Disposições Constitucionais Transitórias possui natureza de norma constitucional e a mesma hierarquia das normas da parte permanente da Constituição.",
     "O ADCT tem força normativa e pode ser alterado por emenda, como o restante da Constituição."),

    ("E", "Conforme o entendimento do STF, o preâmbulo da Constituição Federal tem força normativa e serve como parâmetro para o controle de constitucionalidade.",
     "O STF entende que o preâmbulo não tem força normativa nem é norma de reprodução obrigatória (ADI 2.076)."),
    ("C", "A Constituição Federal de 1988 é classificada como analítica, por tratar de forma detalhada de diversos assuntos, inclusive de matérias que não são essencialmente constitucionais.",
     "É uma constituição extensa e detalhista, o oposto da sintética."),
    ("E", "Konrad Hesse sustentou que a Constituição escrita é mera folha de papel quando confrontada com os fatores reais de poder.",
     "Essa é a tese de Lassalle. Hesse a contestou ao defender a força normativa da Constituição."),
    ("C", "Constituição dirigente é aquela que estabelece programas, metas e tarefas a serem cumpridos pelo Estado, característica presente na Constituição de 1988.",
     "As normas programáticas (arts. 3º, 196, 205, por exemplo) tornam a CF/88 dirigente."),
    ("E", "A primeira Constituição brasileira a prever direitos sociais e o voto feminino foi a de 1891.",
     "Foi a de 1934, a primeira de caráter social. A de 1891 foi a primeira republicana."),
    ("C", "Na classificação ontológica de Karl Loewenstein, constituição semântica é aquela que apenas formaliza e legitima a situação de quem já detém o poder.",
     "A normativa submete o poder; a nominal ainda não corresponde à realidade; a semântica é um disfarce do poder."),
    ("E", "Os elementos de estabilização constitucional são as normas que tratam da estrutura do Estado e da organização dos Poderes.",
     "Essas são os elementos orgânicos. Os de estabilização destinam-se à defesa da Constituição e do Estado (controle de constitucionalidade, intervenção, estado de sítio)."),
    ("C", "Os tratados internacionais sobre direitos humanos aprovados, em cada Casa do Congresso Nacional, em dois turnos, por três quintos dos votos dos respectivos membros, serão equivalentes às emendas constitucionais.",
     "Art. 5º, § 3º, da Constituição."),
    ("E", "Por ser uma constituição eclética, a Constituição de 1988 adota uma única ideologia, de matriz liberal, em todo o seu texto.",
     "Eclética (compromissória) é a que concilia ideologias diferentes. A que adota uma só é ortodoxa."),
    ("C", "Quanto ao modo de elaboração, a Constituição de 1988 é dogmática, pois foi elaborada de uma só vez por um órgão constituinte, a partir das ideias dominantes no momento.",
     "Dogmática se opõe à histórica, formada lentamente pelos costumes."),
], 20)

SOURCES = [
    "Constituição da República Federativa do Brasil de 1988: preâmbulo, arts. 1º a 250 e ADCT; arts. 5º, §§ 1º a 3º, e 60.",
    "Supremo Tribunal Federal: ADI 2.076 (preâmbulo), ADI 815 (normas constitucionais originárias), RE 466.343 (status supralegal dos tratados).",
    "Doutrina: José Afonso da Silva, Curso de direito constitucional positivo; Alexandre de Moraes, Direito constitucional; Pedro Lenza, "
    "Direito constitucional; Lassalle, A essência da Constituição; Hesse, A força normativa da Constituição.",
    SRC_A,
]
