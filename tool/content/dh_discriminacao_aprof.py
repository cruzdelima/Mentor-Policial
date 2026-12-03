# -- coding: utf-8 --
"""Direitos Humanos · Convenções contra a discriminação racial e contra a mulher — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-07"

MATERIAL = material(
    "dh-discriminacao-02", "DH", TOPIC, "aprofundado",
    "Convenções contra a discriminação racial e contra a mulher", "Direitos Humanos · Proteção específica",
    "direitos_humanos_discriminacao_aprofundado", "Direitos_Humanos_Discriminacao_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Discriminação racial e mulher",
    ["Convenções contra", "a discriminação"],
    ["Convenção contra a Discriminação Racial (1965), Convenção Interamericana contra o Racismo,",
     "CEDAW (1979) e Belém do Pará (1994), com 20 questões no estilo Cebraspe."],
    [("01", "Discriminação racial", "conceito, ações afirmativas e deveres dos Estados"),
     ("02", "CERD e sistema interamericano", "Comitê, petições e a Convenção de 2013 com força de emenda"),
     ("03", "CEDAW", "conceito de discriminação contra a mulher e medidas especiais"),
     ("04", "Comitê CEDAW e Protocolo", "relatórios e petições individuais"),
     ("05", "Belém do Pará", "violência contra a mulher e o caso Maria da Penha"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Convenções contra a discriminação racial e contra a mulher — Direitos Humanos",
    "Base: Decretos 65.810/1969, 10.932/2022, 4.377/2002, 4.316/2002 e 1.973/1996.", 100)

THEORY = [
    exam("Como estudar este material",
         "Quatro tratados, um padrão: cada um **define discriminação**, admite **medidas especiais temporárias** (ações afirmativas) que **não** "
         "são discriminação, impõe **deveres** aos Estados e tem um **órgão de controle**. A banca cobra os **conceitos**, quem fiscaliza e o "
         "**status** de cada um no Brasil (a Convenção Interamericana contra o Racismo tem **força de emenda constitucional**)."),

    h2("1. Convenção sobre a Eliminação de Todas as Formas de Discriminação Racial (ONU, 1965)"),
    bl("Adotada pela ONU em **1965**; promulgada no Brasil pelo **Decreto 65.810/1969**. É um dos primeiros grandes tratados de direitos humanos "
       "da ONU."),
    key("Discriminação racial (art. 1º)",
        "Qualquer **distinção, exclusão, restrição ou preferência** baseada em **raça, cor, descendência ou origem nacional ou étnica** que tenha "
        "por **objetivo ou efeito** anular ou restringir o reconhecimento, gozo ou exercício, em **igualdade de condições**, dos direitos humanos e "
        "liberdades fundamentais nos campos **político, econômico, social, cultural** ou em qualquer outro da vida pública."),
    bl("A Convenção **não se aplica** às distinções que um Estado faz entre **cidadãos e não cidadãos** (art. 1º, 2).",
       "**Não** são discriminação as **medidas especiais** tomadas com o fim exclusivo de assegurar o progresso de grupos raciais ou étnicos, "
       "desde que **não conduzam à manutenção de direitos separados** e **não prossigam** depois de alcançados os objetivos (art. 1º, 4). É o "
       "fundamento das **ações afirmativas** (cotas raciais, declaradas constitucionais pelo STF na ADPF 186).",
       "Os Estados **condenam a segregação racial e o apartheid** (art. 3º).",
       "Os Estados devem declarar **delito punível por lei** a difusão de ideias de superioridade ou ódio racial e a incitação à discriminação, e "
       "**proibir organizações** que a promovam (art. 4º).",
       "Garantia de igualdade perante a lei no gozo de direitos civis, políticos, econômicos, sociais e culturais, e de acesso a **lugares e "
       "serviços destinados ao público** (art. 5º)."),

    h2("2. CERD e Convenção Interamericana contra o Racismo"),
    tb(["Mecanismo", "Regra"], [0.32, 0.68], [
        ("**Comitê para a Eliminação da Discriminação Racial (CERD)**", "**18 peritos** de grande prestígio moral e reconhecida imparcialidade, que atuam a "
         "**título pessoal**, eleitos para **4 anos**"),
        ("**Relatórios**", "Em **1 ano** da entrada em vigor e, depois, a cada **2 anos** (e quando o Comitê pedir)"),
        ("**Comunicações interestatais**", "Previstas no próprio texto"),
        ("**Petições individuais (art. 14)**", "Dependem de **declaração** do Estado; o Brasil a fez em **2002**"),
    ]),
    key("Convenção Interamericana contra o Racismo (2013)",
        "Convenção Interamericana contra o **Racismo, a Discriminação Racial e Formas Correlatas de Intolerância**, adotada na Guatemala em **2013**. "
        "Foi aprovada pelo Congresso pelo **rito do art. 5º, § 3º**, e promulgada pelo **Decreto 10.932/2022**: tem **equivalência de emenda "
        "constitucional**. Define **discriminação racial indireta** (dispositivo aparentemente neutro que gera desvantagem a grupo racial) e "
        "**discriminação múltipla ou agravada**, e obriga os Estados a adotar **ações afirmativas**."),

    h2("3. CEDAW (ONU, 1979)"),
    bl("Convenção sobre a Eliminação de Todas as Formas de Discriminação contra a Mulher, adotada pela ONU em **1979**. O Brasil a assinou com "
       "**reservas** (ligadas ao Código Civil de 1916, sobre família e domicílio), **retiradas em 1994**; o texto integral foi promulgado pelo "
       "**Decreto 4.377/2002**."),
    key("Discriminação contra a mulher (art. 1º)",
        "Toda **distinção, exclusão ou restrição** baseada no **sexo** que tenha por **objeto ou resultado** prejudicar ou anular o reconhecimento, "
        "gozo ou exercício pela mulher, **independentemente de seu estado civil**, com base na **igualdade do homem e da mulher**, dos direitos "
        "humanos e liberdades fundamentais nos campos político, econômico, social, cultural e civil ou em qualquer outro campo."),
    bl("**Medidas especiais de caráter temporário** destinadas a acelerar a **igualdade de fato** entre homens e mulheres **não** são "
       "discriminação; devem cessar quando alcançados os objetivos (art. 4º, 1).",
       "Medidas especiais de **proteção à maternidade** também **não** são discriminação (art. 4º, 2).",
       "Os Estados devem modificar **padrões socioculturais** de conduta baseados na ideia de **inferioridade ou superioridade** de um dos sexos "
       "ou em **funções estereotipadas** (art. 5º), e suprimir o **tráfico de mulheres** e a **exploração da prostituição** (art. 6º).",
       "Igualdade na **vida política** (votar, ser votada, exercer funções públicas), na **educação**, no **emprego** (vedada a demissão por "
       "**gravidez** ou **casamento**), na **saúde**, perante a lei e no **casamento** (arts. 7º a 16).",
       "O casamento de **crianças** não terá efeito legal; deve-se fixar **idade mínima** para o casamento (art. 16, 2)."),

    h2("4. Comitê CEDAW e Protocolo Facultativo"),
    tb(["Mecanismo", "Regra"], [0.3, 0.7], [
        ("**Comitê CEDAW**", "**23 peritos** de elevado conceito moral e competência, a **título pessoal**, mandato de **4 anos**"),
        ("**Relatórios**", "Em **1 ano** da entrada em vigor e, depois, a cada **4 anos**"),
        ("**Protocolo Facultativo** (1999; Decreto 4.316/2002)", "Permite **petições individuais** ou de grupos ao Comitê e **investigações** de violações "
         "graves ou sistemáticas; **não admite reservas**"),
    ]),

    h2("5. Convenção de Belém do Pará (OEA, 1994)"),
    bl("Convenção Interamericana para **Prevenir, Punir e Erradicar a Violência contra a Mulher**, adotada em **Belém do Pará**, em **1994**; "
       "promulgada pelo **Decreto 1.973/1996**.",
       "**Violência contra a mulher** é qualquer ação ou conduta, **baseada no gênero**, que cause **morte, dano ou sofrimento físico, sexual ou "
       "psicológico** à mulher, tanto na esfera **pública** como na **privada** (art. 1º).",
       "Abrange a violência ocorrida na **família** ou unidade doméstica ou em qualquer relação interpessoal; na **comunidade** (estupro, "
       "tráfico, assédio sexual no trabalho); e a **perpetrada ou tolerada pelo Estado** ou seus agentes, onde quer que ocorra (art. 2º).",
       "Toda mulher tem direito a uma **vida livre de violência**, tanto na esfera pública como na privada (art. 3º).",
       "Qualquer pessoa, grupo ou ONG pode apresentar **petição à Comissão Interamericana** denunciando violação dos deveres do Estado (art. 12).",
       "**Caso Maria da Penha** (2001): a Comissão Interamericana responsabilizou o Brasil por **negligência e omissão** diante da violência "
       "doméstica; daí veio a **Lei 11.340/2006**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Raça (1965)**: raça, cor, **descendência**, origem nacional ou étnica; não cobre a distinção entre **cidadãos e estrangeiros**.",
       "**Ações afirmativas**: temporárias, **não** são discriminação, em todas as convenções.",
       "**CERD**: **18** peritos; petição individual por **declaração** (art. 14).",
       "**Racismo (2013)**: força de **emenda constitucional** (Decreto 10.932/2022).",
       "**CEDAW**: **23** peritos; petições pelo **Protocolo**; proteção da **maternidade** não é discriminação.",
       "**Belém do Pará**: violência **física, sexual ou psicológica**, pública ou privada; caso **Maria da Penha**."),
]

QUIZ = quiz([
    ("C", "Pela Convenção de 1965, discriminação racial inclui distinção baseada em descendência ou origem nacional ou étnica.",
     "Art. 1º, 1."),
    ("E", "A Convenção contra a Discriminação Racial aplica-se às distinções que o Estado faz entre cidadãos e não cidadãos.",
     "Não se aplica a essas distinções (art. 1º, 2)."),
    ("C", "Medidas especiais destinadas a assegurar o progresso de grupos raciais não são discriminação, desde que não conduzam à manutenção de direitos separados.",
     "Art. 1º, 4."),
    ("E", "A Convenção de 1965 recomenda que a difusão de ideias de superioridade racial seja tratada apenas na esfera civil.",
     "Deve ser declarada delito punível por lei (art. 4º)."),
    ("C", "O Comitê para a Eliminação da Discriminação Racial é composto de dezoito peritos.",
     "Art. 8º."),
    ("E", "As petições individuais ao CERD independem de declaração do Estado.",
     "Dependem da declaração do art. 14; o Brasil a fez em 2002."),
    ("C", "A Convenção Interamericana contra o Racismo, a Discriminação Racial e Formas Correlatas de Intolerância tem, no Brasil, equivalência de emenda constitucional.",
     "Aprovada pelo rito do art. 5º, § 3º; Decreto 10.932/2022."),
    ("E", "A Convenção Interamericana contra o Racismo não trata de discriminação indireta.",
     "Define expressamente a discriminação racial indireta."),
    ("C", "Pela CEDAW, a discriminação contra a mulher independe do seu estado civil.",
     "Art. 1º."),
    ("E", "Pela CEDAW, as medidas especiais temporárias para acelerar a igualdade de fato configuram discriminação contra os homens.",
     "Não são consideradas discriminação (art. 4º, 1)."),
    ("C", "As medidas especiais de proteção à maternidade não são consideradas discriminatórias.",
     "Art. 4º, 2."),
    ("E", "A CEDAW permite a demissão da mulher em razão de casamento, se prevista em contrato.",
     "Os Estados devem proibir a demissão por gravidez ou casamento (art. 11)."),
    ("C", "Pela CEDAW, o casamento de crianças não terá efeito legal.",
     "Art. 16, 2."),
    ("E", "O Comitê CEDAW é composto de dezoito peritos.",
     "São 23 peritos (art. 17)."),
    ("C", "O Protocolo Facultativo à CEDAW permite petições individuais ao Comitê.",
     "Decreto 4.316/2002."),
    ("E", "O Protocolo Facultativo à CEDAW admite reservas dos Estados.",
     "Não admite reservas."),
    ("C", "Pela Convenção de Belém do Pará, a violência contra a mulher pode ocorrer tanto na esfera pública como na privada.",
     "Art. 1º."),
    ("E", "A Convenção de Belém do Pará abrange apenas a violência física.",
     "Abrange violência física, sexual e psicológica."),
    ("C", "A Convenção de Belém do Pará inclui a violência perpetrada ou tolerada pelo Estado ou seus agentes.",
     "Art. 2º, c."),
    ("E", "No caso Maria da Penha, o Brasil foi condenado pela Corte Interamericana de Direitos Humanos.",
     "A responsabilização foi feita pela Comissão Interamericana, em 2001."),
], 20)

SOURCES = [
    "Convenção Internacional sobre a Eliminação de Todas as Formas de Discriminação Racial (1965), Decreto 65.810/1969.",
    "Convenção Interamericana contra o Racismo, a Discriminação Racial e Formas Correlatas de Intolerância (2013), Decreto 10.932/2022.",
    "CEDAW (1979), Decreto 4.377/2002, e Protocolo Facultativo, Decreto 4.316/2002.",
    "Convenção de Belém do Pará (1994), Decreto 1.973/1996.",
    SRC_A,
]
