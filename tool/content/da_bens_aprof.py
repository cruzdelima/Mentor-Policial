# -- coding: utf-8 --
"""Direito Administrativo · Bens públicos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DA-14"

MATERIAL = material(
    "da-bens-02", "DA", TOPIC, "aprofundado",
    "Bens públicos", "Direito Administrativo · Bens públicos",
    "administrativo_bens_publicos_aprofundado", "Administrativo_Bens_Publicos_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Bens públicos",
    ["Bens", "públicos"],
    ["Conceito, classificação, afetação e desafetação, regime jurídico, alienação, uso privativo (autorização, permissão e concessão)",
     "e bens da União, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Conceito", "titularidade e bens de estatais"),
     ("02", "Classificação", "uso comum, uso especial e dominicais"),
     ("03", "Regime jurídico", "inalienabilidade, impenhorabilidade, imprescritibilidade"),
     ("04", "Uso por particulares", "autorização, permissão, concessão e cessão"),
     ("05", "Bens da União e dos Estados", "CF, arts. 20 e 26; faixa de fronteira"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Bens públicos — Direito Administrativo",
    "Base: CF, arts. 20, 26, 183 e 191; Código Civil, arts. 98 a 103; Lei 14.133/2021, art. 76; Súmulas 340 do STF e 619 do STJ.", 80)

THEORY = [
    exam("Como estudar este material",
         "Assunto curto e com cobrança previsível: a **classificação** do Código Civil (a rodovia federal é bem de **uso comum do povo**; a viatura da PRF é de "
         "**uso especial**), a **afetação** e a **desafetação**, os atributos do regime (bens públicos **não** são usucapidos) e a diferença entre "
         "**autorização, permissão e concessão de uso**."),

    h2("1. Conceito"),
    p("**Bens públicos** são os do domínio nacional pertencentes às **pessoas jurídicas de direito público interno** (União, Estados, DF, Municípios, "
      "autarquias e fundações públicas); todos os outros são **particulares**, seja qual for a pessoa a que pertencerem (Código Civil, art. 98)."),
    bl("Os bens das **empresas públicas e sociedades de economia mista** são, em regra, **privados**. Mas os bens **afetados à prestação de serviço público** "
       "recebem proteção semelhante (por exemplo, impenhorabilidade dos bens dos Correios, segundo o STF).",
       "Os bens podem ser **móveis ou imóveis**, **corpóreos ou incorpóreos** (marcas, créditos)."),

    h2("2. Classificação (Código Civil, art. 99)"),
    tb(["Espécie", "Conceito", "Exemplos"], [0.2, 0.42, 0.38], [
        ("**Uso comum do povo**", "Destinados ao uso **indistinto** de todos", "**Rios, mares, estradas e rodovias**, ruas, praças, praias"),
        ("**Uso especial**", "Destinados a **serviço ou estabelecimento** da Administração, inclusive das autarquias", "**Edifícios de repartições**, postos da "
         "PRF, viaturas, escolas e hospitais públicos, terras indígenas"),
        ("**Dominicais** (dominiais)", "Constituem o **patrimônio** das pessoas jurídicas de direito público, como objeto de direito **pessoal ou real**, sem "
         "destinação pública específica", "**Terras devolutas**, prédios desocupados, terrenos sem uso, créditos"),
    ]),
    bl("**Afetação** é a destinação do bem a uma finalidade pública (uso comum ou especial); **desafetação** é a retirada dessa destinação, tornando-o "
       "**dominical**. Podem ocorrer por **lei**, **ato administrativo** ou **fato** (por exemplo, um prédio que desaba).",
       "Bens de uso comum podem ter uso **gratuito ou retribuído** (pedágio, zona azul), conforme a lei (CC, art. 103)."),

    h2("3. Regime jurídico"),
    tb(["Atributo", "Significado"], [0.26, 0.74], [
        ("**Inalienabilidade** (relativa)", "Bens de **uso comum** e de **uso especial** são **inalienáveis** enquanto conservarem essa qualificação (CC, art. 100). "
         "Os **dominicais** podem ser **alienados**, observadas as exigências da lei (art. 101)"),
        ("**Impenhorabilidade**", "Não se sujeitam a penhora: as dívidas judiciais da Fazenda são pagas por **precatórios** ou **RPV** (CF, art. 100)"),
        ("**Imprescritibilidade**", "**Não** estão sujeitos a **usucapião** (CF, arts. 183, § 3º, e 191, parágrafo único; CC, art. 102; Súmula 340 do STF), "
         "inclusive os **dominicais**"),
        ("**Não onerabilidade**", "Não podem ser dados em **garantia** (penhor, hipoteca, anticrese)"),
    ]),
    bl("**Alienação** (Lei 14.133/2021, art. 76): exige **interesse público** justificado e **avaliação** prévia. Para **imóveis** da administração direta, "
       "autárquica e fundacional, exige **autorização legislativa** e **licitação** na modalidade **leilão** (com dispensas, como doação a outro órgão "
       "público, permuta, venda a outro órgão, legitimação de posse). Para **móveis**, avaliação e **leilão** (com dispensas).",
       "**Ocupação irregular** de bem público por particular é **mera detenção**: não gera posse, não permite usucapião nem **indenização** por benfeitorias "
       "(Súmula 619 do STJ)."),

    h2("4. Uso privativo por particulares"),
    tb(["Instituto", "Natureza", "Características"], [0.22, 0.22, 0.56], [
        ("**Autorização de uso**", "Ato **unilateral, discricionário e precário**", "No **interesse predominante do particular**; sem licitação, em regra (por "
         "exemplo, fechar uma rua para uma festa, instalar um palanque)"),
        ("**Permissão de uso**", "Ato **unilateral, discricionário e precário**", "Com **interesse público** relevante; pode exigir licitação conforme o caso "
         "(banca de jornal, quiosque, feira)"),
        ("**Concessão de uso**", "**Contrato** administrativo", "**Estável**, por prazo determinado, normalmente precedido de **licitação**; não pode ser "
         "revogado livremente (restaurante em aeroporto, lanchonete em repartição)"),
        ("**Concessão de direito real de uso**", "Direito **real**, transmissível", "Para fins específicos de regularização fundiária, urbanização, cultivo "
         "(Decreto-Lei 271/1967)"),
        ("**Cessão de uso**", "Entre entes ou órgãos públicos", "Transferência gratuita da posse para outro órgão ou entidade"),
    ]),

    h2("5. Bens da União e dos Estados"),
    bl("**Bens da União** (CF, art. 20): os que lhe pertencem e os que lhe forem atribuídos; as **terras devolutas indispensáveis** à defesa das fronteiras, "
       "das fortificações, das vias federais de comunicação e à preservação ambiental; os **lagos, rios** e correntes de água em terrenos de seu domínio, ou "
       "que **banhem mais de um Estado** ou sirvam de limite com outros países; as **ilhas** fluviais e lacustres nas zonas limítrofes com outros países e as "
       "ilhas oceânicas e costeiras (ressalvadas as sedes de municípios); os **recursos da plataforma continental** e da **zona econômica exclusiva**; o **mar "
       "territorial**; os **terrenos de marinha** e seus acrescidos; os **potenciais de energia hidráulica**; os **recursos minerais**, inclusive do subsolo; "
       "as **cavidades naturais subterrâneas** e os sítios arqueológicos e pré-históricos; as **terras tradicionalmente ocupadas pelos índios**.",
       "**Faixa de fronteira**: até **150 km** de largura ao longo das fronteiras terrestres, fundamental para a defesa do território; sua ocupação e "
       "utilização são reguladas em lei (CF, art. 20, § 2º).",
       "**Bens dos Estados** (CF, art. 26): águas superficiais ou subterrâneas (ressalvadas as da União); áreas nas ilhas oceânicas e costeiras sob seu "
       "domínio; ilhas fluviais e lacustres não pertencentes à União; **terras devolutas** não compreendidas entre as da União.",
       "As **rodovias federais**, patrulhadas pela PRF, são bens de **uso comum do povo** da União; o **DNIT** é a autarquia que as administra, e a "
       "exploração pode ser **concedida** à iniciativa privada (cobrança de pedágio)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Classificação: rodovia é uso comum; repartição é uso especial; terra devoluta é dominical.",
       "Inalienabilidade relativa: dominicais podem ser alienados, com as exigências legais.",
       "Nenhum bem público, nem o dominical, pode ser usucapido.",
       "Autorização e permissão: unilaterais e precárias; concessão: contrato.",
       "Ocupação irregular: detenção, sem indenização (Súmula 619)."),
]

QUIZ = quiz([
    ("C", "São públicos os bens pertencentes às pessoas jurídicas de direito público interno.", "CC, art. 98."),
    ("E", "Os bens das sociedades de economia mista são, em regra, bens públicos.", "São privados, em regra."),
    ("C", "As rodovias federais são bens públicos de uso comum do povo.", "CC, art. 99, I."),
    ("E", "O edifício onde funciona uma delegacia da PRF é bem dominical.", "É bem de uso especial."),
    ("C", "As terras devolutas não afetadas a fim público são exemplo de bens dominicais.", "Patrimônio disponível."),
    ("E", "Os bens de uso especial podem ser alienados livremente, desde que haja avaliação prévia.",
     "São inalienáveis enquanto afetados; exigem desafetação."),
    ("C", "A desafetação transforma o bem de uso comum ou especial em bem dominical.", "Retira a destinação pública."),
    ("E", "Os bens públicos dominicais podem ser adquiridos por usucapião.", "Nenhum bem público é usucapível."),
    ("C", "Os bens públicos são impenhoráveis, sendo os débitos judiciais da Fazenda pagos por precatório ou requisição de pequeno valor.", "CF, art. 100."),
    ("E", "Os bens públicos podem ser dados em hipoteca para garantir empréstimos do ente público.", "Não onerabilidade."),
    ("C", "A alienação de imóveis da administração direta exige, em regra, autorização legislativa, avaliação prévia e licitação na modalidade leilão.",
     "Lei 14.133/2021, art. 76."),
    ("E", "A ocupação irregular de bem público gera direito à indenização pelas benfeitorias realizadas de boa-fé.", "Súmula 619 do STJ."),
    ("C", "A autorização de uso de bem público é ato unilateral, discricionário e precário.", "Interesse predominante do particular."),
    ("E", "A permissão de uso de bem público tem natureza contratual e não pode ser revogada antes do prazo.", "Ato unilateral e precário."),
    ("C", "A concessão de uso de bem público tem natureza contratual.", "Mais estável."),
    ("E", "O uso de bem de uso comum do povo é sempre gratuito.", "Pode ser retribuído (CC, art. 103)."),
    ("C", "Os rios que banham mais de um Estado são bens da União.", "CF, art. 20, III."),
    ("E", "Os recursos minerais do subsolo pertencem ao proprietário do solo.", "São bens da União (CF, art. 20, IX)."),
    ("C", "A faixa de até 150 km ao longo das fronteiras terrestres é considerada fundamental para a defesa do território nacional.", "CF, art. 20, § 2º."),
    ("E", "As terras devolutas pertencem, em sua totalidade, à União.", "Só as indispensáveis às finalidades do art. 20; as demais, aos Estados."),
], 20)

SOURCES = ["CF, arts. 20, 26, 100, 183 e 191; Código Civil, arts. 98 a 103; Lei 14.133/2021, art. 76; Decreto-Lei 271/1967; Súmulas 340 do STF e 619 do STJ.",
           SRC_A]
