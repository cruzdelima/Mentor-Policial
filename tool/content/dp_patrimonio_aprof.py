# -- coding: utf-8 --
"""Direito Penal · Crimes contra o patrimônio — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-11"

MATERIAL = material(
    "dp-patrimonio-02", "DP", TOPIC, "aprofundado",
    "Crimes contra o patrimônio", "Direito Penal · Parte Especial",
    "direito_penal_patrimonio_aprofundado", "Direito_Penal_Crimes_Contra_Patrimonio_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 155 a 183-A",
    ["Crimes contra", "o patrimônio"],
    ["Furto, roubo, extorsão, extorsão mediante sequestro, dano, apropriação indébita, estelionato, receptação",
     "e escusas absolutórias, com as penas das Leis 15.358, 15.397 e 15.517 de 2026 e 20 questões no estilo Cebraspe."],
    [("01", "Furto", "simples, privilegiado, qualificado e as novas figuras de 2026"),
     ("02", "Roubo e latrocínio", "caput de 6 a 10 anos, majorantes e súmulas"),
     ("03", "Extorsões", "extorsão, sequestro relâmpago e extorsão mediante sequestro"),
     ("04", "Fraudes e apropriação", "apropriação indébita, estelionato e fraude eletrônica"),
     ("05", "Receptação e imunidades", "receptação, receptação de animal e arts. 181 a 183"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra o patrimônio — Direito Penal",
    "Base: CP, arts. 155 a 183-A, com as Leis 14.967/2024, 15.358/2026, 15.397/2026 e 15.517/2026.", 140)

THEORY = [
    exam("Como estudar este material",
         "Atenção às **mudanças de 2026**. A Lei 15.397/2026 **aumentou as penas**: furto simples **1 a 6 anos**, roubo simples **6 a 10 anos**, latrocínio "
         "**24 a 30 anos**, receptação **2 a 6 anos**, e **revogou o § 5º do art. 171**: o **estelionato voltou a ser de ação pública incondicionada**. A Lei "
         "15.358/2026 criou figuras para **organizações ultraviolentas e milícias**, e a Lei 15.517/2026, o furto e o roubo de **combustíveis**."),

    h2("1. Furto (art. 155)"),
    tb(["Figura", "Pena e conteúdo"], [0.24, 0.76], [
        ("**Simples**", "Subtrair, para si ou para outrem, **coisa alheia móvel**: reclusão de **1 a 6 anos** e multa. Equipara-se a coisa móvel a **energia elétrica** "
         "e outras com valor econômico (§ 3º)"),
        ("**Repouso noturno** (§ 1º)", "Aumento de **1/3**; **não** incide no furto **qualificado** (STJ, Tema 1.087)"),
        ("**Privilegiado** (§ 2º)", "**Primário** e coisa de **pequeno valor** (até um salário mínimo): o juiz pode trocar reclusão por detenção, reduzir de **1/3 a "
         "2/3** ou aplicar só multa. Compatível com qualificadora **objetiva** (**Súmula 511 do STJ**)"),
        ("**Qualificado** (§ 4º)", "Reclusão de **2 a 8 anos**: rompimento de obstáculo; abuso de confiança, **fraude**, escalada ou destreza; **chave falsa**; "
         "**concurso de duas ou mais pessoas**; bens que comprometam **serviços públicos essenciais** (inciso V, 2026)"),
        ("**Explosivo** (§ 4º-A)", "Reclusão de **4 a 10 anos**"),
        ("**Fraude eletrônica** (§ 4º-B)", "Furto mediante fraude por **dispositivo eletrônico ou informático**: **4 a 10 anos**; aumentos para servidor fora do país e "
         "vítima idosa ou vulnerável (§ 4º-C)"),
        ("**§§ 5º a 7º**", "**4 a 10 anos**: **veículo** levado a outro Estado ou ao exterior; **semovente** ou **animal doméstico**; **celular, computador** ou "
         "dispositivo eletrônico; **explosivos** e **arma de fogo**"),
        ("**§§ 8º a 10**", "**Fios e cabos** de energia ou telefonia: **2 a 8 anos**; por integrante de **organização ultraviolenta ou milícia**: **4 a 10**; "
         "**combustíveis** retirados de instalações: **4 a 10** (Lei 15.517/2026)"),
    ]),
    bl("O furto se consuma com a **inversão da posse**, ainda que breve e sem posse mansa e pacífica (STJ, Tema 934).",
       "A causa de aumento do roubo pelo **concurso de agentes** não pode ser aplicada ao furto qualificado (**Súmula 442 do STJ**).",
       "**Furto de uso** (subtrair para usar e devolver logo, intacta) é **atípico**.",
       "**Furto de coisa comum** (art. 156): de condômino, coerdeiro ou sócio; ação **condicionada à representação**."),

    h2("2. Roubo (art. 157)"),
    tb(["Figura", "Pena e conteúdo"], [0.24, 0.76], [
        ("**Próprio** (*caput*)", "Subtrair mediante **grave ameaça ou violência** à pessoa, ou depois de reduzi-la à impossibilidade de resistência: reclusão de **6 a "
         "10 anos** e multa (Lei 15.397/2026)"),
        ("**Impróprio** (§ 1º)", "**Logo depois** de subtraída a coisa, emprega violência ou grave ameaça para assegurar a impunidade ou a detenção"),
        ("**§ 1º-A**", "Contra bens que comprometam **serviços públicos essenciais**: **6 a 12 anos**"),
        ("**Majorantes** (§ 2º)", "**+1/3 até metade**: concurso de duas ou mais pessoas; vítima em **transporte de valores**; **veículo** levado a outro Estado ou ao "
         "exterior; **restrição da liberdade** da vítima; **arma branca**; fios e cabos; **celular ou computador**; **arma de fogo**; combustíveis"),
        ("**§ 2º-A e § 2º-B**", "**+2/3**: **arma de fogo** e destruição de obstáculo com **explosivo**. **Dobro**: arma de fogo de **uso restrito ou proibido**"),
        ("**Lesão grave** (§ 3º, I)", "Reclusão de **7 a 18 anos** e multa"),
        ("**Latrocínio** (§ 3º, II)", "Se resulta **morte**: reclusão de **24 a 30 anos** e multa (Lei 15.397/2026). É **hediondo**"),
        ("**§§ 4º e 5º**", "Por integrante de **organização ultraviolenta ou milícia**: pena em **triplo**; latrocínio nesse contexto: **20 a 40 anos**"),
    ]),
    bl("O roubo se consuma com a **inversão da posse**, mediante violência ou grave ameaça, ainda que por breve tempo e com perseguição imediata (**Súmula "
       "582 do STJ**).",
       "Há **latrocínio consumado** quando o homicídio se consuma, ainda que não se realize a subtração (**Súmula 610 do STF**). Latrocínio é julgado pelo "
       "**juiz singular**, e não pelo júri (**Súmula 603 do STF**).",
       "A **arma de brinquedo** não majora o roubo (serve apenas para a grave ameaça).",
       "Não se aplica a **insignificância** ao roubo (violência ou grave ameaça)."),

    h2("3. Extorsões"),
    tb(["Crime", "Pena e conteúdo"], [0.26, 0.74], [
        ("**Extorsão** (art. 158)", "**Constranger** alguém, mediante violência ou grave ameaça, a **fazer, tolerar ou deixar de fazer** algo, para obter **vantagem "
         "econômica**: reclusão de **4 a 10 anos**. Crime **formal**: consuma-se **independentemente da obtenção** da vantagem (**Súmula 96 do STJ**)"),
        ("**Sequestro relâmpago** (art. 158, § 3º)", "Com **restrição da liberdade** da vítima, necessária para obter a vantagem: **6 a 12 anos**; com lesão grave ou "
         "morte, penas do art. 159, §§ 2º e 3º"),
        ("**Extorsão mediante sequestro** (art. 159)", "Sequestrar pessoa para obter **qualquer vantagem** como condição ou preço do resgate: **8 a 15 anos**; **12 a 20** "
         "se dura **mais de 24 horas**, vítima **menor de 18 ou maior de 60**, ou por associação criminosa; **16 a 24** com lesão grave; **24 a 30** com morte. "
         "**Delação premiada**: o concorrente que denuncia e facilita a libertação tem a pena reduzida de **1/3 a 2/3** (§ 4º)"),
    ]),
    trap("Pegadinha: roubo x extorsão",
         "No **roubo**, o agente **toma** a coisa (a colaboração da vítima é dispensável). Na **extorsão**, a **colaboração da vítima é indispensável** (ex.: só ela "
         "sabe a senha). E na extorsão a vantagem pode ser qualquer **vantagem econômica**, não só coisa móvel."),

    h2("4. Dano, apropriação indébita e estelionato"),
    tb(["Crime", "Pena e conteúdo"], [0.26, 0.74], [
        ("**Dano** (art. 163)", "Destruir, inutilizar ou deteriorar coisa alheia: detenção de **1 a 6 meses**, ou multa; qualificado (violência, explosivo, patrimônio "
         "público, motivo egoístico): **6 meses a 3 anos**. Não há dano culposo no CP"),
        ("**Apropriação indébita** (art. 168)", "Apropriar-se de coisa alheia móvel de que tem a **posse ou detenção**: reclusão de **1 a 4 anos**. O dolo é "
         "**posterior** à posse (no estelionato, a fraude é **anterior**). **+1/3** se recebida em depósito necessário, como tutor ou curador, ou em razão de "
         "ofício, emprego ou profissão"),
        ("**Apropriação indébita previdenciária** (art. 168-A)", "Reclusão de **2 a 5 anos**; o pagamento **antes do início da ação fiscal** extingue a punibilidade"),
        ("**Estelionato** (art. 171)", "Obter **vantagem ilícita** em prejuízo alheio, induzindo ou mantendo alguém em **erro**, mediante artifício, ardil ou fraude: "
         "reclusão de **1 a 5 anos** e multa. Estelionatário **primário** e prejuízo **pequeno**: aplica-se o § 2º do art. 155"),
        ("**Figuras equiparadas** (§ 2º)", "Venda de coisa alheia como própria, alienação fraudulenta, defraudação de penhor, fraude na entrega, **fraude para "
         "recebimento de seguro**, **cheque sem fundos** e, desde 2026, **ceder conta bancária** para movimentar recursos de crime (**conta-laranja**, inciso VII)"),
        ("**Fraude eletrônica** (§ 2º-A)", "Com informações obtidas da vítima ou de terceiro por **redes sociais, telefone, e-mail fraudulento, duplicação de "
         "dispositivo** ou aplicativo: **4 a 8 anos**; **+1/3 a 2/3** se o servidor estiver fora do país (§ 2º-B)"),
        ("**Aumentos**", "**+1/3** contra entidade de direito público ou de assistência (§ 3º); **+1/3 até o dobro** contra **idoso ou vulnerável** (§ 4º)"),
    ]),
    key("Estelionato: ação penal pública incondicionada (2026)",
        "A Lei 13.964/2019 havia tornado o estelionato **condicionado à representação** (§ 5º do art. 171). A **Lei 15.397/2026 revogou o § 5º**: o estelionato "
        "voltou a ser de ação penal **pública incondicionada**, como regra geral do art. 100."),
    bl("No **cheque sem fundos**, não há crime se o cheque é **pago antes do recebimento da denúncia** (**Súmula 554 do STF**, interpretada a contrario sensu).",
       "O falso que se exaure no estelionato é por ele **absorvido** (**Súmula 17 do STJ**)."),

    h2("5. Receptação e disposições gerais"),
    tb(["Crime", "Pena e conteúdo"], [0.26, 0.74], [
        ("**Receptação dolosa** (art. 180)", "Adquirir, receber, transportar, conduzir ou ocultar, em proveito próprio ou alheio, coisa que **sabe** ser produto de crime, "
         "ou influir para que terceiro de boa-fé a adquira: reclusão de **2 a 6 anos** e multa (Lei 15.397/2026)"),
        ("**Qualificada** (§ 1º)", "No exercício de **atividade comercial ou industrial**, coisa que **deve saber** ser produto de crime: **3 a 8 anos**"),
        ("**Culposa** (§ 3º)", "Coisa que **deve presumir-se** obtida por meio criminoso (natureza, desproporção do preço, condição de quem oferece): detenção de **1 mês a "
         "1 ano**, ou multa, ou ambas"),
        ("**Aumentos**", "**Dobro** se os bens forem do patrimônio público ou de concessionária (§ 6º); **+2/3** por organização ultraviolenta ou milícia (§ 8º)"),
        ("**Receptação de animal** (art. 180-A)", "Semovente domesticável de produção ou **animal doméstico**, com fim de produção ou comércio: **3 a 8 anos**"),
    ]),
    bl("A receptação é **autônoma**: é punível ainda que **desconhecido ou isento de pena** o autor do crime anterior (art. 180, § 4º).",
       "**Escusas absolutórias** (art. 181): é **isento de pena** quem comete crime patrimonial contra o **cônjuge**, na constância da sociedade conjugal, ou contra "
       "**ascendente ou descendente**.",
       "**Imunidade relativa** (art. 182): a ação depende de **representação** se o crime é contra cônjuge separado, **irmão**, ou tio ou sobrinho com quem o agente "
       "**coabita**.",
       "As imunidades **não se aplicam** (art. 183): ao **roubo**, à **extorsão** e a crimes com **violência ou grave ameaça**; ao **estranho** que participa; e "
       "quando a vítima tem **60 anos ou mais**.",
       "Aumento de **1/3 até o dobro** nos crimes do Título contra **instituições financeiras** ou empresas de **segurança privada** (art. 183-A, Lei 14.967/2024)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Furto **1 a 6**; qualificado **2 a 8**; celular, veículo para outro Estado, animal, arma: **4 a 10**.",
       "Roubo **6 a 10**; majorantes **1/3 a 1/2**; arma de fogo **+2/3**; restrita: **dobro**; latrocínio **24 a 30**.",
       "Furto e roubo consumam-se com a **inversão da posse** (Súm. 582).",
       "Extorsão é **formal** (Súm. 96); na extorsão, a colaboração da vítima é **indispensável**.",
       "Estelionato: **1 a 5**; fraude eletrônica **4 a 8**; ação **incondicionada** desde 2026.",
       "Receptação **2 a 6**; comercial **3 a 8**.",
       "Imunidades: **não** valem com violência, para estranhos ou vítima com **60 anos ou mais**."),
]

QUIZ = quiz([
    ("C", "Após a Lei 15.397/2026, o furto simples passou a ser punido com reclusão de um a seis anos e multa.", "Art. 155, *caput*."),
    ("E", "O privilégio do furto é incompatível com qualquer qualificadora.", "É compatível com qualificadora de ordem objetiva (Súmula 511 do STJ)."),
    ("C", "O furto de aparelho celular é punido com reclusão de quatro a dez anos e multa.", "Art. 155, § 6º, II (Lei 15.397/2026)."),
    ("E", "É possível aplicar ao furto qualificado pelo concurso de agentes a majorante prevista para o roubo.", "Súmula 442 do STJ."),
    ("C", "A pena do roubo simples é de reclusão de seis a dez anos e multa.", "Art. 157, *caput* (Lei 15.397/2026)."),
    ("E", "O latrocínio é punido com reclusão de vinte a trinta anos.", "A Lei 15.397/2026 elevou a pena para 24 a 30 anos (art. 157, § 3º, II)."),
    ("C", "O emprego de arma de fogo de uso restrito ou proibido no roubo dobra a pena do *caput*.", "Art. 157, § 2º-B."),
    ("E", "O roubo só se consuma quando o agente obtém a posse mansa e pacífica da coisa.", "Súmula 582 do STJ."),
    ("C", "Há crime de latrocínio quando o homicídio se consuma, ainda que não realize o agente a subtração de bens da vítima.", "Súmula 610 do STF."),
    ("E", "O latrocínio é julgado pelo tribunal do júri, por ser crime contra a vida.", "É crime contra o patrimônio, julgado pelo juiz singular (Súmula 603 do STF)."),
    ("C", "O crime de extorsão consuma-se independentemente da obtenção da vantagem indevida.", "Súmula 96 do STJ."),
    ("E", "No sequestro relâmpago, a pena é de quatro a dez anos, igual à da extorsão simples.", "É de 6 a 12 anos (art. 158, § 3º)."),
    ("C", "Na extorsão mediante sequestro cometida em concurso, o concorrente que a denunciar à autoridade, facilitando a libertação do sequestrado, terá a pena reduzida de um a dois terços.",
     "Art. 159, § 4º."),
    ("E", "Na apropriação indébita, o dolo de se apropriar é anterior ao recebimento da coisa.", "É posterior; a fraude anterior caracteriza estelionato."),
    ("C", "Com a revogação do § 5º do art. 171 pela Lei 15.397/2026, o estelionato passou a ser crime de ação penal pública incondicionada.", "Art. 100 do CP."),
    ("E", "A fraude eletrônica no estelionato é punida com reclusão de um a cinco anos.", "De 4 a 8 anos (art. 171, § 2º-A)."),
    ("C", "Ceder conta bancária para movimentar recursos provenientes de atividade criminosa configura figura equiparada ao estelionato.", "Art. 171, § 2º, VII (Lei 15.397/2026)."),
    ("E", "A receptação só é punível se o autor do crime anterior for identificado e condenado.", "É punível ainda que desconhecido ou isento de pena o autor (art. 180, § 4º)."),
    ("C", "É isento de pena quem comete furto, sem violência, em prejuízo do próprio pai, desde que este tenha menos de 60 anos.", "Arts. 181, II, e 183, III."),
    ("E", "As escusas absolutórias aplicam-se ao estranho que participa do crime.", "Art. 183, II."),
], 20)

SOURCES = ["CP, arts. 155 a 183-A, com as Leis 14.967/2024, 15.358/2026, 15.397/2026 e 15.517/2026; Súmulas 554, 603 e 610 do STF; "
           "Súmulas 17, 96, 442, 511 e 582 do STJ; STJ, Temas 934 e 1.087.", SRC_A]
