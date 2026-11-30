# -- coding: utf-8 --
"""Direito Constitucional · Eficácia e aplicabilidade das normas constitucionais — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:eficacia-e-aplicabilidade-das-normas-constitucio"
TOPIC_PM = "PMPE26_TEN:eficacia-e-aplicabilidade-das-normas-constitucio"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-eficacia-02", "DC", TOPIC, "aprofundado",
    "Eficácia e aplicabilidade das normas constitucionais", "Direito Constitucional · Aplicabilidade das normas",
    "constitucional_eficacia_aprofundado", "Constitucional_Eficacia_Aplicabilidade_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Aplicabilidade das normas",
    ["Eficácia e", "aplicabilidade"],
    ["Normas de eficácia plena, contida e limitada (José Afonso da Silva), outras classificações",
     "e o art. 5º, § 1º, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos", "vigência, validade, eficácia jurídica e social"),
     ("02", "Eficácia plena", "aplicabilidade direta, imediata e integral"),
     ("03", "Eficácia contida", "direta, imediata, mas possivelmente não integral"),
     ("04", "Eficácia limitada", "institutivas e programáticas"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Eficácia e aplicabilidade das normas constitucionais — Direito Constitucional",
    "Base: Constituição Federal de 1988, doutrina de José Afonso da Silva e jurisprudência do STF.", 120)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "A banca dá um **artigo da Constituição** e pergunta a eficácia, ou descreve a característica (“depende de lei para produzir efeitos”, "
         "“pode ser restringida por lei”) e pede o tipo. Domine os **três tipos de José Afonso da Silva**, os **exemplos clássicos** de cada um "
         "e a ideia de que **toda** norma constitucional tem alguma eficácia."),

    h2("1. Conceitos de base"),
    tb(["Conceito", "Significado"], [0.26, 0.74], [
        ("Vigência", "A norma existe e está em vigor (foi promulgada e publicada)."),
        ("Validade", "A norma está de acordo com a norma superior."),
        ("Eficácia jurídica", "**Aptidão** para produzir efeitos jurídicos. É dela que trata a classificação."),
        ("Eficácia social (efetividade)", "A norma é **cumprida de fato** na sociedade."),
        ("Aplicabilidade", "Possibilidade de a norma ser aplicada aos casos concretos. Para José Afonso da Silva, eficácia e aplicabilidade são as duas faces da mesma moeda."),
    ]),
    key("Ideia central",
        "**Não existe norma constitucional sem eficácia.** Todas têm, no mínimo, **eficácia jurídica**: revogam as normas anteriores "
        "incompatíveis, impedem a edição de normas contrárias (eficácia **negativa**), servem de parâmetro de controle de constitucionalidade e "
        "orientam a interpretação."),
    nt("A teoria clássica norte-americana dividia as normas em **autoexecutáveis** (self-executing) e **não autoexecutáveis** (not self-executing). "
       "Rui Barbosa trouxe essa divisão ao Brasil. José Afonso da Silva a superou com a classificação tríplice, hoje a mais cobrada."),

    h2("2. A classificação de José Afonso da Silva"),
    tb(["Tipo", "Aplicabilidade", "Lei", "Exemplos"], [0.18, 0.28, 0.24, 0.3], [
        ("**Eficácia plena**", "**Direta, imediata e integral**", "Não precisa de lei e **não pode ser restringida** por lei",
         "Arts. 1º, 2º, 14, § 2º, 17, § 4º, 21, 22, 44, 46, § 1º, 69, 76"),
        ("**Eficácia contida** (restringível, redutível, prospectiva)", "**Direta, imediata**, mas **possivelmente não integral**",
         "Produz todos os efeitos desde já, mas **lei pode restringir** (contê-la)", "Art. 5º, **XIII** (liberdade de profissão), XV, LVIII; art. 95, parágrafo único, IV"),
        ("**Eficácia limitada**", "**Indireta, mediata e reduzida** (diferida)", "**Depende de lei** (ou de outra providência) para produzir todos os efeitos",
         "Arts. 7º, XI e XXVII; 37, VII; 88; 196; 205; 215"),
    ]),

    h2("3. Normas de eficácia plena"),
    bl("Produzem **todos os seus efeitos** desde a entrada em vigor da Constituição, sem precisar de lei.",
       "A lei não pode restringir o seu alcance.",
       "Em geral, são normas que **proíbem**, **conferem isenções** ou **prerrogativas**, ou estruturam órgãos e competências.",
       "Exemplos: “São Poderes da União, independentes e harmônicos entre si...” (art. 2º); “Os estrangeiros não podem alistar-se como "
       "eleitores...” (art. 14, § 2º); “É vedada a utilização pelos partidos políticos de organização paramilitar” (art. 17, § 4º); as "
       "competências da União (art. 21); o Senado compõe-se de três senadores por Estado (art. 46, § 1º)."),

    h2("4. Normas de eficácia contida"),
    p("Têm aplicabilidade **imediata**: o direito pode ser exercido desde já. Mas a própria Constituição autoriza que o legislador (ou outra "
      "circunstância) **restrinja** o seu alcance. Enquanto não vier a lei restritiva, o direito é exercido **plenamente**."),
    key("Exemplo clássico: art. 5º, XIII",
        "“É livre o exercício de qualquer trabalho, ofício ou profissão, **atendidas as qualificações profissionais que a lei estabelecer**.” "
        "Qualquer pessoa pode exercer a profissão até que a lei exija qualificação. Ex.: o Estatuto da OAB exige aprovação no Exame de Ordem "
        "para advogar (STF, RE 603.583)."),
    bl("A restrição pode vir de **lei** (art. 5º, XIII), de **conceitos ético-jurídicos** consagrados (ordem pública, bons costumes, "
       "segurança nacional) ou de **outras normas constitucionais** (ex.: as restrições a direitos no estado de defesa e de sítio).",
       "Outros exemplos: art. 5º, **XV** (livre locomoção em tempo de paz, “nos termos da lei”); art. 5º, **LVIII** (o civilmente "
       "identificado não será submetido a identificação criminal, “salvo nas hipóteses previstas em lei”); art. 5º, XXIV (desapropriação).",
       "Expressões que indicam eficácia contida: “**salvo** nas hipóteses previstas em lei”, “**nos termos da lei**” quando o direito já "
       "existe, “**atendidas as qualificações** que a lei estabelecer”."),
    trap("Pegadinha: contida × limitada",
         "Nas duas aparece a lei. A diferença está no **momento**: na **contida**, o direito vale **desde já** e a lei vem **restringir**; na "
         "**limitada**, o direito **só se completa depois** da lei, que vem **ampliar** (dar efeitos). Pergunte: sem a lei, eu já posso exercer "
         "o direito? Se sim, contida; se não, limitada."),

    h2("5. Normas de eficácia limitada"),
    p("Não produzem, com a simples entrada em vigor, todos os efeitos que pretendem, porque o legislador constituinte deixou para o "
      "legislador ordinário (ou outro órgão) a tarefa de completá-las. Dividem-se em **dois grupos**:"),
    tb(["Grupo", "Conceito", "Exemplos"], [0.26, 0.42, 0.32], [
        ("**Princípio institutivo (organizativo)**", "Traçam a estrutura de órgãos, entidades ou institutos, para que a lei os organize. Podem ser "
         "**impositivas** (o legislador é obrigado a editar a lei) ou **facultativas** (permissivas).",
         "Art. 33 (a lei disporá sobre os Territórios); art. 88 (criação de Ministérios); art. 18, § 3º; art. 125, § 3º (Justiça Militar estadual)"),
        ("**Princípio programático**", "Estabelecem **programas, metas e fins** a serem cumpridos pelo Estado. Típicas das constituições **dirigentes**.",
         "Art. 196 (saúde, direito de todos e dever do Estado); art. 205 (educação); art. 215 (cultura); art. 217 (desporto); art. 3º (objetivos)"),
    ]),
    bl("Mesmo as limitadas têm **eficácia jurídica mínima**: revogam leis anteriores incompatíveis, impedem leis contrárias e são "
       "parâmetro de controle.",
       "As programáticas **vinculam** o legislador e o administrador: o STF entende que não são “promessas constitucionais inconsequentes” "
       "(RE 271.286, sobre o direito à saúde).",
       "A omissão do legislador em regulamentar norma de eficácia limitada pode ser combatida por **mandado de injunção** (art. 5º, LXXI) e "
       "por **ação direta de inconstitucionalidade por omissão** (art. 103, § 2º)."),
    key("Exemplo que cai muito: greve do servidor (art. 37, VII)",
        "“O direito de greve será exercido nos termos e nos limites definidos em **lei específica**.” É norma de eficácia **limitada**. "
        "Diante da omissão do Congresso, o STF, nos MI 670, 708 e 712, mandou aplicar aos servidores, no que couber, a **Lei 7.783/1989** "
        "(lei de greve da iniciativa privada). Atenção: os **policiais** e os demais servidores que atuam diretamente na segurança pública "
        "**não podem fazer greve** (STF, ARE 654.432), e aos **militares** a greve é proibida pela própria Constituição (art. 142, § 3º, IV)."),

    h2("6. O art. 5º, § 1º"),
    p("“As normas definidoras dos direitos e garantias fundamentais têm **aplicação imediata**.” A regra impõe que os direitos fundamentais "
      "sejam aplicados na **maior medida possível**, mesmo sem lei. Não significa que todos sejam de eficácia plena: há direitos fundamentais "
      "de eficácia limitada (ex.: art. 7º, XI, participação nos lucros), mas cabe ao Judiciário extrair deles o máximo de efeito."),

    h2("7. Outras classificações"),
    tb(["Autor", "Classificação"], [0.24, 0.76], [
        ("**Maria Helena Diniz**", "Eficácia **absoluta** (supereficazes: não podem ser alteradas nem por emenda, como as cláusulas pétreas); "
         "**plena**; **relativa restringível** (= contida); **relativa complementável** ou dependente de complementação (= limitada)."),
        ("**Michel Temer**", "Eficácia **redutível** ou restringível (= contida)."),
        ("**Celso Ribeiro Bastos e Carlos Ayres Britto**", "Normas de **aplicação** (irregulamentáveis ou regulamentáveis) e normas de **integração** "
         "(completáveis ou restringíveis)."),
        ("**Uadi Lammêgo Bulos**", "Normas de eficácia **exaurida** (esvaída): já cumpriram o seu papel, como muitas do ADCT (ex.: art. 3º, revisão)."),
    ]),

    h2("8. Como o Cebraspe cobra"),
    bl("**Identificar o tipo** a partir do artigo: art. 5º, XIII = contida; art. 37, VII = limitada; art. 196 = limitada programática; "
       "art. 2º = plena.",
       "**Características**: plena (direta, imediata, integral); contida (direta, imediata, possivelmente não integral); limitada (indireta, "
       "mediata, reduzida).",
       "**Eficácia mínima**: “norma de eficácia limitada não produz nenhum efeito” é **errado**.",
       "**Enquanto não editada a lei**: contida produz efeitos plenos; limitada não produz todos os efeitos.",
       "**Remédios contra omissão**: mandado de injunção e ADO."),
]

QUIZ = quiz([
    ("C", "Segundo José Afonso da Silva, as normas constitucionais de eficácia plena têm aplicabilidade direta, imediata e integral.",
     "Produzem todos os efeitos desde a entrada em vigor e não podem ser restringidas por lei."),
    ("E", "As normas de eficácia contida dependem da edição de lei para que possam produzir efeitos.",
     "As normas de eficácia contida produzem efeitos imediatamente; a lei, se vier, restringe o seu alcance. Quem depende de lei é a limitada."),
    ("C", "A norma segundo a qual é livre o exercício de qualquer trabalho, ofício ou profissão, atendidas as qualificações profissionais que a lei estabelecer, é exemplo de norma de eficácia contida.",
     "Art. 5º, XIII: o direito vale desde já, e a lei pode restringi-lo ao exigir qualificações."),
    ("E", "O direito de greve dos servidores públicos civis, previsto no art. 37, VII, da Constituição, é norma de eficácia plena.",
     "É norma de eficácia limitada, pois depende de lei específica. O STF supriu a omissão no julgamento de mandados de injunção."),
    ("C", "As normas programáticas são espécie de normas de eficácia limitada e estabelecem programas a serem cumpridos pelo Estado.",
     "Ex.: arts. 196 (saúde), 205 (educação) e 215 (cultura)."),
    ("E", "As normas de eficácia limitada, enquanto não regulamentadas, não produzem nenhum efeito jurídico.",
     "Toda norma constitucional tem eficácia jurídica mínima: revoga normas incompatíveis, impede normas contrárias e serve de parâmetro de controle."),
    ("C", "As normas de princípio institutivo traçam esquemas gerais de estruturação de órgãos, entidades ou institutos, cuja organização definitiva cabe à lei.",
     "São normas de eficácia limitada, como a que prevê a lei sobre a organização dos Territórios (art. 33)."),
    ("E", "As normas de eficácia contida têm aplicabilidade indireta e mediata.",
     "A contida tem aplicabilidade direta e imediata, mas possivelmente não integral. Indireta e mediata é a limitada."),
    ("C", "A omissão legislativa em regulamentar norma constitucional de eficácia limitada pode ser combatida por meio do mandado de injunção e da ação direta de inconstitucionalidade por omissão.",
     "Art. 5º, LXXI, e art. 103, § 2º."),
    ("E", "Por força do art. 5º, § 1º, da Constituição, todas as normas definidoras de direitos fundamentais são de eficácia plena.",
     "O § 1º determina aplicação imediata, mas há direitos fundamentais de eficácia limitada. A regra impõe que se extraia deles o máximo de efeito."),

    ("C", "A norma constitucional que estabelece que o Senado Federal compõe-se de três senadores por estado e pelo Distrito Federal é de eficácia plena.",
     "Não depende de lei nem pode ser restringida (art. 46, § 1º)."),
    ("E", "Enquanto não editada a lei restritiva, a norma de eficácia contida tem aplicabilidade reduzida e o direito nela previsto não pode ser exercido.",
     "Sem a lei restritiva, a norma de eficácia contida produz todos os seus efeitos e o direito é exercido plenamente."),
    ("C", "Na classificação de Maria Helena Diniz, as normas de eficácia absoluta são aquelas que não podem ser alteradas nem mesmo por emenda constitucional.",
     "São as supereficazes, como as cláusulas pétreas."),
    ("E", "As normas programáticas não vinculam o legislador nem o administrador, pois são meras recomendações sem conteúdo jurídico.",
     "Segundo o STF, as normas programáticas não são promessas inconsequentes: vinculam os Poderes Públicos e têm eficácia jurídica."),
    ("C", "A norma segundo a qual o civilmente identificado não será submetido a identificação criminal, salvo nas hipóteses previstas em lei, é exemplo de norma de eficácia contida.",
     "Art. 5º, LVIII: o direito vale desde já, e a lei pode prever exceções (Lei 12.037/2009)."),
    ("E", "O direito à saúde, previsto no art. 196 da Constituição, é exemplo de norma de eficácia contida.",
     "É norma de eficácia limitada de princípio programático."),
    ("C", "A conclusão de que eficácia jurídica e eficácia social não se confundem decorre do fato de que uma norma apta a produzir efeitos pode não ser efetivamente cumprida na sociedade.",
     "Eficácia jurídica é aptidão; eficácia social (efetividade) é cumprimento real."),
    ("E", "Segundo o STF, os policiais civis, por serem servidores públicos civis, podem exercer o direito de greve nos termos da Lei 7.783/1989.",
     "O STF (ARE 654.432) vedou o exercício do direito de greve aos policiais e aos demais servidores que atuam diretamente na segurança pública."),
    ("C", "As normas de eficácia exaurida, na classificação de Uadi Lammêgo Bulos, são aquelas que já cumpriram sua função e não produzem mais efeitos, como diversas normas do ADCT.",
     "Ex.: a revisão constitucional do art. 3º do ADCT."),
    ("E", "Por terem aplicabilidade imediata, as normas de eficácia contida não admitem nenhuma espécie de restrição.",
     "Admitem restrição por lei, por conceitos ético-jurídicos (ordem pública, bons costumes) ou por outras normas constitucionais."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 2º, 5º (XIII, XV, LVIII, LXXI e § 1º), 33, 37, VII, 46, 103, § 2º, 142, § 3º, IV, 196, 205 e 215.",
    "Supremo Tribunal Federal: MI 670, 708 e 712 (greve de servidores); ARE 654.432 (greve de policiais); RE 603.583 (Exame de Ordem); RE 271.286 (direito à saúde).",
    "Doutrina: José Afonso da Silva, Aplicabilidade das normas constitucionais; Maria Helena Diniz, Norma constitucional e seus efeitos; "
    "Pedro Lenza, Direito constitucional.",
    SRC_A,
]
