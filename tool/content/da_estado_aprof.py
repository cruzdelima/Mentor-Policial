# -- coding: utf-8 --
"""Direito Administrativo · Estado, governo e Administração Pública — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-estado-02", "DA", "DA-01", "aprofundado",
    "Estado, governo e Administração Pública", "Direito Administrativo · Noções introdutórias",
    "administrativo_estado_aprofundado", "Administrativo_Estado_Governo_Administracao_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Noções introdutórias",
    ["Estado, governo e", "Administração"],
    ["Conceito de Direito Administrativo, fontes, Estado e Poderes, governo e Administração,",
     "regime jurídico-administrativo e LINDB, com 20 questões no estilo Cebraspe."],
    [("01", "Direito Administrativo", "conceito, objeto, fontes e codificação"),
     ("02", "Estado e governo", "elementos do Estado, Poderes e funções"),
     ("03", "Administração Pública", "sentidos subjetivo e objetivo"),
     ("04", "Regime jurídico", "supremacia, indisponibilidade e a LINDB"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Estado, governo e Administração Pública; regime jurídico-administrativo e LINDB — Direito Administrativo",
    "Base: Constituição Federal de 1988, Decreto-Lei 4.657/1942 (LINDB, com a Lei 13.655/2018) e doutrina.", 120)

THEORY = [
    exam("Como estudar este material",
         "É a porta de entrada da matéria. A banca cobra **conceitos**: sentido subjetivo × objetivo de Administração, governo × "
         "Administração, as **pedras de toque** do regime jurídico-administrativo e as **fontes**. Para o CFO PMPE, o edital pede também a "
         "**LINDB** (arts. 20 a 30, incluídos pela Lei 13.655/2018), tratada no fim deste material."),

    h2("1. Direito Administrativo: conceito e fontes"),
    p("Direito Administrativo é o ramo do **direito público** que reúne os princípios e as regras que disciplinam a **função "
      "administrativa** e os **órgãos, agentes e entidades** que a exercem, para a realização dos fins do Estado."),
    tb(["Fonte", "Observação"], [0.24, 0.76], [
        ("**Lei** (em sentido amplo)", "Fonte **primária** e principal: Constituição, leis, medidas provisórias, decretos"),
        ("**Jurisprudência**", "Fonte secundária; as **súmulas vinculantes** obrigam a Administração (art. 103-A da CF)"),
        ("**Doutrina**", "Fonte secundária: orienta a interpretação e a elaboração das leis"),
        ("**Costumes**", "Fonte secundária; só valem **secundum legem** ou **praeter legem**, nunca contra a lei"),
    ]),
    bl("O Direito Administrativo brasileiro **não é codificado**: as normas estão espalhadas em leis esparsas (Lei 8.112/1990, 9.784/1999, "
       "14.133/2021, 8.429/1992...).",
       "Cada ente federativo legisla sobre o próprio Direito Administrativo (autonomia), salvo as matérias que a CF reserva à União "
       "(ex.: normas gerais de licitação, art. 22, XXVII; desapropriação, art. 22, II).",
       "Sistemas de controle: o Brasil adota o **sistema inglês** (de **jurisdição única**): qualquer lesão pode ser levada ao Judiciário "
       "(art. 5º, XXXV). Não há contencioso administrativo com coisa julgada, como no sistema francês."),

    h2("2. Estado: elementos e Poderes"),
    bl("**Estado** é pessoa jurídica de **direito público** (Código Civil, art. 41), formada por três elementos: **povo**, **território** "
       "e **governo soberano**. Alguns autores acrescentam a **finalidade**.",
       "O poder do Estado é **uno**; dividem-se as **funções**: legislativa, executiva (administrativa) e jurisdicional (art. 2º da CF).",
       "Cada Poder exerce **função típica** e, de forma **atípica**, as dos outros. **Todos os Poderes exercem função administrativa** quando "
       "gerem seus serviços, servidores e bens. Por isso a Administração Pública existe no Executivo, no Legislativo e no Judiciário.",
       "Forma de Estado: **federação** (União, Estados, DF e Municípios, todos autônomos)."),
    trap("Pegadinha: função administrativa só no Executivo",
         "A função administrativa é **típica** do Executivo, mas os três Poderes a exercem. O Tribunal que faz concurso e licita está "
         "exercendo função administrativa e se submete ao Direito Administrativo (inclusive ao art. 37 da CF)."),

    h2("3. Governo × Administração Pública"),
    tb(["", "Governo", "Administração Pública"], [0.18, 0.41, 0.41], [
        ("O que faz", "Função **política**: fixa diretrizes, planos e prioridades", "Função **administrativa**: executa as decisões, de forma concreta e contínua"),
        ("Natureza", "Atividade **política e discricionária**", "Atividade **neutra**, técnica, hierarquizada e **subordinada à lei**"),
        ("Responsabilidade", "**Constitucional e política**", "**Técnica e legal** pela execução"),
        ("Quem", "Chefes do Executivo, ministros e secretários, parlamentares (órgãos de cúpula)", "Órgãos, agentes e entidades que executam"),
    ]),

    h2("4. Sentidos da expressão Administração Pública"),
    tb(["Sentido", "Também chamado", "O que designa"], [0.22, 0.32, 0.46], [
        ("**Subjetivo**", "Orgânico ou formal", "**Quem** exerce a função administrativa: o conjunto de **órgãos, agentes e pessoas jurídicas**. "
         "Costuma ser grafado com **iniciais maiúsculas** (Administração Pública)."),
        ("**Objetivo**", "Material ou funcional", "**A atividade** administrativa em si. Grafado com **minúsculas** (administração pública)."),
    ]),
    bl("No sentido **objetivo**, a atividade administrativa abrange (Di Pietro): **fomento** (incentivo à iniciativa privada de interesse "
       "público), **polícia administrativa** (restrições ao exercício de direitos em favor do interesse coletivo), **serviço público** "
       "(prestações à coletividade) e **intervenção** (na propriedade e no domínio econômico). Alguns incluem a **regulação**.",
       "No sentido **subjetivo**, o Brasil adota o **critério formal**: é Administração Pública quem a lei assim considera — a **direta** "
       "(entes políticos e seus órgãos) e a **indireta** (autarquias, fundações públicas, empresas públicas e sociedades de economia mista). "
       "Concessionárias de serviço público **não integram** a Administração, embora prestem serviço público."),
    key("Para não confundir",
        "**Administração Pública** (maiúsculas) = **sujeito** (quem). **administração pública** (minúsculas) = **atividade** (o quê)."),

    h2("5. Regime jurídico-administrativo"),
    p("É o conjunto de **prerrogativas** e **sujeições** que diferencia a Administração dos particulares. Celso Antônio Bandeira de Mello o "
      "resume em duas **pedras de toque**:"),
    tb(["Princípio", "Gera", "Exemplos"], [0.3, 0.2, 0.5], [
        ("**Supremacia do interesse público** sobre o privado", "**Prerrogativas** (poderes)", "Desapropriação, requisição, cláusulas exorbitantes "
         "nos contratos, presunção de legitimidade e autoexecutoriedade dos atos, prazos processuais diferenciados"),
        ("**Indisponibilidade do interesse público**", "**Sujeições** (restrições)", "Dever de licitar, de fazer concurso, de motivar, de "
         "prestar contas; vedação de renunciar a receitas sem lei; bens públicos impenhoráveis"),
    ]),
    bl("Os dois princípios são **implícitos** (não estão escritos no art. 37), mas decorrem do sistema constitucional.",
       "O administrador **não é dono** do interesse público: só pode dispor dele nos termos da lei.",
       "A supremacia não é absoluta: deve ser ponderada com os **direitos fundamentais** e com a **proporcionalidade**.",
       "A Administração pode atuar sob regime de **direito privado** (ex.: empresas estatais que exploram atividade econômica, art. 173), "
       "mas nunca de forma **totalmente** privada: continua sujeita a concurso, licitação (com regras próprias) e controle."),

    h2("6. LINDB e segurança jurídica na Administração (Lei 13.655/2018)"),
    p("A Lei 13.655/2018 incluiu na **Lei de Introdução às Normas do Direito Brasileiro** (Decreto-Lei 4.657/1942) os **arts. 20 a 30**, com "
      "regras sobre a **decisão** e o **controle** na esfera pública. Ficou conhecida como lei do **pragmatismo** ou da **segurança jurídica**."),
    tb(["Artigo", "Regra"], [0.12, 0.88], [
        ("20", "Nas esferas administrativa, controladora e judicial, **não se decidirá com base em valores jurídicos abstratos sem que sejam "
         "consideradas as consequências práticas** da decisão. A motivação demonstrará a **necessidade e a adequação** da medida, inclusive "
         "diante das alternativas possíveis."),
        ("21", "A decisão que decretar a **invalidação** de ato, contrato, ajuste ou processo deverá indicar de modo expresso as suas "
         "**consequências jurídicas e administrativas**, e as condições para a regularização, quando for o caso."),
        ("22", "Na interpretação de normas de gestão pública, serão considerados os **obstáculos e as dificuldades reais do gestor** e as "
         "exigências das políticas públicas a seu cargo."),
        ("23", "A decisão que estabelecer **interpretação ou orientação nova** sobre norma de conteúdo indeterminado, impondo novo dever ou "
         "condicionamento de direito, deverá prever **regime de transição** quando indispensável."),
        ("24", "A revisão da validade de ato cuja produção já se houver completado levará em conta as **orientações gerais da época**; é vedado "
         "declarar inválidas situações plenamente constituídas com base em **mudança posterior de orientação geral**."),
        ("26", "Para eliminar irregularidade, incerteza jurídica ou situação contenciosa, a autoridade administrativa poderá, após oitiva do órgão "
         "jurídico e, quando for o caso, **consulta pública**, celebrar **compromisso** com os interessados."),
        ("28", "O agente público responderá pessoalmente por suas decisões ou opiniões técnicas **em caso de dolo ou erro grosseiro**."),
        ("29", "A edição de atos normativos por autoridade administrativa (salvo os de mera organização interna) poderá ser precedida de "
         "**consulta pública**."),
        ("30", "As autoridades públicas devem atuar para aumentar a **segurança jurídica** na aplicação das normas, inclusive por meio de "
         "regulamentos, súmulas administrativas e respostas a consultas, que terão **caráter vinculante** em relação ao órgão ou entidade."),
    ]),
    trap("Pegadinha: art. 28 da LINDB",
         "O agente responde por **dolo ou erro grosseiro**, não por qualquer culpa. A banca troca por “culpa leve” ou “qualquer modalidade de "
         "culpa”. O STF (ADIs 6.421 e outras, sobre a MP 966/2020) entendeu que configura erro grosseiro o ato que viola normas e critérios "
         "científicos e técnicos."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Sentidos**: subjetivo (quem; maiúsculas) × objetivo (atividade; minúsculas).",
       "**Governo × Administração**: política × execução; discricionária × subordinada à lei.",
       "**Função administrativa** em todos os Poderes.",
       "**Regime jurídico-administrativo**: supremacia (prerrogativas) × indisponibilidade (sujeições).",
       "**Fontes**: lei primária; jurisprudência, doutrina e costumes secundários; direito administrativo não codificado.",
       "**LINDB**: consequências práticas (art. 20), regime de transição (23), dolo ou erro grosseiro (28)."),
]

QUIZ = quiz([
    ("C", "Em sentido subjetivo, a Administração Pública corresponde ao conjunto de órgãos, agentes e pessoas jurídicas incumbidos de exercer a função administrativa.",
     "É o sentido orgânico ou formal: designa quem exerce a atividade."),
    ("E", "Em sentido objetivo, a expressão Administração Pública designa os entes que exercem a atividade administrativa, como as autarquias e as fundações públicas.",
     "O sentido objetivo (material) designa a atividade em si. Os entes compõem o sentido subjetivo."),
    ("C", "A função administrativa, embora típica do Poder Executivo, é exercida também pelos Poderes Legislativo e Judiciário.",
     "Os três Poderes administram seus serviços, servidores e bens."),
    ("E", "As concessionárias de serviço público integram a Administração Pública indireta, por prestarem serviço público por delegação.",
     "O Brasil adota o critério formal: só integram a indireta as autarquias, fundações públicas, empresas públicas e sociedades de economia mista."),
    ("C", "A supremacia do interesse público sobre o privado e a indisponibilidade do interesse público são os pilares do regime jurídico-administrativo.",
     "São as pedras de toque apontadas por Celso Antônio Bandeira de Mello."),
    ("E", "O princípio da indisponibilidade do interesse público fundamenta as prerrogativas da Administração, como a desapropriação e as cláusulas exorbitantes.",
     "As prerrogativas decorrem da supremacia do interesse público. A indisponibilidade gera sujeições, como o dever de licitar."),
    ("C", "O Direito Administrativo brasileiro não é codificado, estando suas normas distribuídas em diversas leis esparsas.",
     "Não há um código administrativo nacional."),
    ("E", "Os costumes podem ser invocados pela Administração para afastar a aplicação de lei expressa, desde que reiterados e aceitos pela coletividade.",
     "Costume contra a lei (contra legem) não é admitido no Direito Administrativo."),
    ("C", "O governo exerce atividade política e discricionária, ao passo que a Administração exerce atividade neutra, normalmente vinculada à lei.",
     "Governo fixa diretrizes; Administração as executa."),
    ("E", "O Brasil adota o sistema de contencioso administrativo, no qual as decisões administrativas fazem coisa julgada e não podem ser revistas pelo Judiciário.",
     "O Brasil adota a jurisdição única (sistema inglês): nenhuma lesão ou ameaça a direito é excluída da apreciação do Judiciário (art. 5º, XXXV)."),

    ("C", "Segundo a LINDB, nas esferas administrativa, controladora e judicial, não se decidirá com base em valores jurídicos abstratos sem que sejam consideradas as consequências práticas da decisão.",
     "Art. 20 da LINDB, incluído pela Lei 13.655/2018."),
    ("E", "Segundo a LINDB, o agente público responderá pessoalmente por suas decisões ou opiniões técnicas em caso de dolo ou culpa, ainda que leve.",
     "O art. 28 exige dolo ou erro grosseiro."),
    ("C", "A decisão administrativa que estabelecer interpretação nova sobre norma de conteúdo indeterminado, impondo novo dever, deverá prever regime de transição quando indispensável.",
     "Art. 23 da LINDB."),
    ("E", "A LINDB autoriza a Administração a declarar inválidas situações plenamente constituídas com base em mudança posterior de orientação geral, em nome da legalidade.",
     "O art. 24 veda essa invalidação: consideram-se as orientações gerais da época do ato."),
    ("C", "A decisão que decretar a invalidação de ato ou contrato deverá indicar de modo expresso suas consequências jurídicas e administrativas.",
     "Art. 21 da LINDB."),
    ("E", "No sentido objetivo, a administração pública restringe-se à prestação de serviços públicos, não abrangendo o poder de polícia nem o fomento.",
     "Abrange fomento, polícia administrativa, serviço público e intervenção."),
    ("C", "O Estado é pessoa jurídica de direito público, e seus elementos clássicos são o povo, o território e o governo soberano.",
     "Código Civil, art. 41, e doutrina."),
    ("E", "A supremacia do interesse público é princípio absoluto, que dispensa qualquer ponderação com os direitos fundamentais.",
     "A supremacia deve ser ponderada com os direitos fundamentais e a proporcionalidade."),
    ("C", "Os princípios da supremacia e da indisponibilidade do interesse público, embora não estejam expressos no caput do art. 37 da Constituição, decorrem do sistema constitucional.",
     "São princípios implícitos."),
    ("E", "As súmulas vinculantes do STF obrigam os órgãos do Poder Judiciário, mas não a Administração Pública.",
     "Vinculam o Judiciário e a administração pública direta e indireta, nas três esferas (art. 103-A)."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 2º, 5º, XXXV, 22, 37, 103-A e 173; Código Civil, art. 41.",
    "Decreto-Lei 4.657/1942 (LINDB), arts. 20 a 30, incluídos pela Lei 13.655/2018.",
    "Doutrina: Maria Sylvia Zanella Di Pietro, Direito administrativo; Celso Antônio Bandeira de Mello, Curso de direito administrativo; "
    "Hely Lopes Meirelles, Direito administrativo brasileiro.",
    SRC_A,
]
