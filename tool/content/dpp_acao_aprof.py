# -- coding: utf-8 --
"""Direito Processual Penal · Ação penal — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-03"

MATERIAL = material(
    "dpp-acao-02", "DPP", TOPIC, "aprofundado",
    "Ação penal", "Direito Processual Penal · Ação penal",
    "dpp_acao_penal_aprofundado", "DPP_Acao_Penal_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 24 a 62",
    ["Ação", "penal"],
    ["Espécies, princípios, representação e requisição, denúncia e queixa, prazos, decadência (com a Lei 15.438/2026),",
     "renúncia, perdão e perempção, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Espécies", "pública incondicionada, condicionada e privada"),
     ("02", "Princípios", "obrigatoriedade, indisponibilidade, oportunidade, indivisibilidade"),
     ("03", "Representação e requisição", "forma, prazo, retratação e a regra da Maria da Penha"),
     ("04", "Denúncia e queixa", "requisitos, prazos e rejeição"),
     ("05", "Extinção na ação privada", "decadência, renúncia, perdão e perempção"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ação penal — Direito Processual Penal",
    "Base: CPP, arts. 24 a 62 e 395 (com a Lei 15.438/2026); CP, arts. 100 a 106; Lei 11.340/2006, art. 16; súmulas do STF e do STJ.", 120)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a **espécie** de ação de cada crime, os **prazos** (denúncia 5 e 15 dias; decadência 6 meses, agora **12** na violência "
         "doméstica contra a mulher) e as diferenças entre **renúncia, perdão e perempção**. Faça uma tabela comparativa e revise até ficar automático."),

    h2("1. Espécies"),
    tb(["Espécie", "Titular e peça", "Exemplos"], [0.24, 0.36, 0.4], [
        ("**Pública incondicionada** (regra)", "**MP**, por **denúncia**, sem depender de ninguém", "Homicídio, roubo, tráfico, crimes contra a "
         "dignidade sexual (Lei 13.718/2018), lesão leve em violência doméstica contra a mulher (Súm. 542 do STJ), estelionato (Lei 15.397/2026)"),
        ("**Pública condicionada à representação**", "MP, mas depende da **representação** do ofendido", "Ameaça (regra), lesão corporal leve e "
         "culposa (Lei 9.099/1995, art. 88), perigo de contágio venéreo"),
        ("**Pública condicionada à requisição** do Ministro da Justiça", "MP, mas depende da **requisição**", "Crime contra a honra do Presidente da "
         "República ou de chefe de governo estrangeiro; crimes de estrangeiro contra brasileiro fora do país"),
        ("**Privada exclusiva**", "**Ofendido** (ou representante), por **queixa**", "Crimes contra a honra (regra), dano simples, esbulho sem violência"),
        ("**Privada personalíssima**", "Só o ofendido; não há sucessão", "Induzimento a erro essencial no casamento (CP, art. 236)"),
        ("**Privada subsidiária da pública**", "Ofendido, quando o MP **não** age no prazo (CF, art. 5º, LIX; CPP, art. 29)", "Qualquer crime de ação "
         "pública, havendo **inércia** do MP"),
    ]),
    bl("A ação é **pública** salvo quando a lei declara privativa do ofendido (CP, art. 100). Quando a lei silencia, é **incondicionada**.",
       "Crime contra a honra de **servidor público** em razão das funções: legitimidade **concorrente** do ofendido (queixa) e do MP mediante "
       "representação (Súmula 714 do STF).",
       "A ação privada **subsidiária** só cabe se o MP ficar **inerte**. Se o MP pediu arquivamento ou requisitou diligências, **não** há inércia."),

    h2("2. Princípios"),
    tb(["Ação pública", "Ação privada"], [0.5, 0.5], [
        ("**Obrigatoriedade**: presentes os requisitos, o MP **deve** denunciar (mitigada pela transação penal e pelo ANPP)",
         "**Oportunidade** (conveniência): o ofendido decide se propõe"),
        ("**Indisponibilidade**: o MP **não pode desistir** da ação (art. 42) nem do recurso interposto (art. 576)",
         "**Disponibilidade**: pode desistir (perdão, perempção)"),
        ("**Oficialidade** e **autoritariedade**: órgão oficial", "Titular: o particular"),
        ("**Divisibilidade** (STF): o MP pode denunciar alguns e prosseguir investigando outros",
         "**Indivisibilidade** (art. 48): a queixa contra um obriga ao processo de todos; o MP velará por ela"),
    ]),

    h2("3. Representação e requisição"),
    bl("**Representação**: manifestação de vontade do ofendido de ver o autor processado. **Não exige forma** (basta o registro da ocorrência demonstrando "
       "a vontade). Pode ser feita ao juiz, ao MP ou à autoridade policial (art. 39).",
       "**Prazo decadencial** (art. 38): **6 meses** a contar do dia em que o ofendido **soube quem é o autor**. Desde a **Lei 15.438/2026**, nos crimes "
       "de **violência doméstica e familiar contra a mulher**, o prazo é de **12 meses** (CP, art. 103, parágrafo único; CPP, art. 38, § 2º). O prazo é "
       "**penal**: conta-se o dia do começo e não se prorroga.",
       "**Retratação** (art. 25): possível **até o oferecimento da denúncia**. Depois, a representação é irretratável.",
       "**Maria da Penha** (Lei 11.340/2006, art. 16): a renúncia à representação só é admitida **perante o juiz**, em **audiência** designada para esse "
       "fim, **antes do recebimento** da denúncia e ouvido o MP.",
       "Menor de 18 anos ou incapaz: representa o representante legal; se colidirem interesses, curador especial (art. 33). Morto o ofendido, o direito "
       "passa ao **cônjuge, ascendente, descendente ou irmão** (CADI, art. 24, § 1º).",
       "**Requisição do Ministro da Justiça**: ato político, **sem prazo decadencial** (pode ser feita até a extinção da punibilidade) e que **não "
       "vincula** o MP."),

    h2("4. Denúncia e queixa"),
    bl("**Requisitos** (art. 41): exposição do fato criminoso com todas as circunstâncias, qualificação do acusado (ou esclarecimentos pelos quais se "
       "possa identificá-lo), classificação do crime e, quando necessário, o rol de testemunhas.",
       "**Prazo da denúncia** (art. 46): **5 dias** se o réu estiver **preso** e **15 dias** se **solto**, contados do recebimento do IP pelo MP. Se o MP "
       "dispensar o inquérito, o prazo conta da data em que receber as peças de informação.",
       "**Queixa**: exige **procuração com poderes especiais**, com menção ao fato criminoso (art. 44). O prazo é o **decadencial** de 6 meses (ou 12).",
       "**Aditamento da queixa** pelo MP: em 3 dias (art. 46, § 2º).",
       "**Rejeição** (art. 395): inépcia manifesta, falta de **pressuposto processual** ou de **condição da ação**, ou falta de **justa causa**.",
       "**Condições da ação**: legitimidade, interesse e possibilidade jurídica (doutrina tradicional) e **justa causa** (lastro probatório mínimo)."),

    h2("5. Extinção da punibilidade na ação privada"),
    tb(["Instituto", "Quando", "Características"], [0.18, 0.22, 0.6], [
        ("**Decadência**", "Antes da queixa", "Perda do direito pelo decurso do prazo (6 meses; 12 na violência doméstica contra a mulher)"),
        ("**Renúncia**", "**Antes** da queixa", "**Unilateral** (não precisa de aceitação); expressa ou **tácita** (ato incompatível, como convidar o autor para "
         "ser padrinho); a renúncia em favor de um **aproveita a todos** (art. 49). Receber indenização do dano **não** implica renúncia, salvo nos "
         "Juizados (Lei 9.099/1995, art. 74, parágrafo único)"),
        ("**Perdão**", "**Depois** de iniciada a ação, até o trânsito", "**Bilateral**: precisa ser **aceito** (silêncio em 3 dias = aceitação); concedido a "
         "um, aproveita a todos, mas **não produz efeito** em relação a quem o **recusar** (art. 51)"),
        ("**Perempção**", "Durante a ação", "Sanção à **negligência** do querelante (art. 60): deixar de dar andamento por **30 dias** seguidos; não "
         "habilitação dos sucessores em **60 dias** após a morte; não comparecer a ato a que deva estar presente; não pedir a **condenação** nas "
         "alegações finais; extinção da pessoa jurídica sem sucessor"),
    ]),
    trap("Pegadinha",
         "Renúncia e perdão só existem na ação **privada** (exclusiva ou personalíssima). Na **subsidiária**, se o querelante for negligente, o **MP "
         "retoma** a ação como parte principal (art. 29): não há perempção nem perdão que extingam a punibilidade."),

    h2("6. Como o Cebraspe cobra"),
    bl("Espécie de ação de cada crime e a regra do silêncio da lei (incondicionada).",
       "Prazos: denúncia 5 e 15; decadência 6 ou 12 meses; perempção 30 e 60 dias.",
       "Retratação até o oferecimento; na Maria da Penha, só em audiência perante o juiz.",
       "Renúncia unilateral e anterior; perdão bilateral e posterior.",
       "Subsidiária só com inércia do MP."),
]

QUIZ = quiz([
    ("C", "Quando a lei não dispõe sobre a espécie de ação penal, esta será pública incondicionada.", "CP, art. 100."),
    ("E", "O prazo para oferecimento da denúncia contra réu preso é de 15 dias.", "5 dias preso; 15 solto (art. 46)."),
    ("C", "A representação é retratável até o oferecimento da denúncia.", "Art. 25."),
    ("E", "A representação exige forma solene, devendo ser lavrada em termo próprio perante o juiz.", "Dispensa formalidade."),
    ("C", "Nos crimes de violência doméstica e familiar contra a mulher, o prazo decadencial para a representação passou a ser de 12 meses.",
     "Lei 15.438/2026."),
    ("E", "Na Lei Maria da Penha, a retratação da representação pode ser feita na delegacia, até o oferecimento da denúncia.",
     "Só perante o juiz, em audiência, antes do recebimento (art. 16)."),
    ("C", "A lesão corporal resultante de violência doméstica contra a mulher é processada mediante ação penal pública incondicionada.", "Súmula 542 do STJ."),
    ("E", "O Ministério Público pode desistir da ação penal pública já proposta, se entender que não há provas suficientes.", "Indisponibilidade (art. 42)."),
    ("C", "A ação penal privada subsidiária da pública somente é cabível quando há inércia do Ministério Público.", "Art. 29."),
    ("E", "O pedido de arquivamento formulado pelo MP autoriza o ofendido a propor ação penal privada subsidiária.", "Não há inércia."),
    ("C", "A renúncia ao direito de queixa em relação a um dos autores do crime a todos se estenderá.", "Art. 49."),
    ("E", "O perdão do ofendido independe de aceitação do querelado para extinguir a punibilidade.", "É bilateral."),
    ("C", "Dá-se a perempção quando o querelante deixa de promover o andamento do processo durante 30 dias seguidos.", "Art. 60, I."),
    ("E", "A requisição do Ministro da Justiça está sujeita ao prazo decadencial de 6 meses e vincula o Ministério Público.", "Sem prazo; não vincula."),
    ("C", "Nos crimes contra a honra de servidor público em razão de suas funções, é concorrente a legitimidade do ofendido e do MP, mediante "
     "representação.", "Súmula 714 do STF."),
    ("E", "A ação penal privada é regida pelo princípio da divisibilidade, podendo o querelante escolher contra qual dos autores oferecer queixa.",
     "Indivisibilidade (art. 48)."),
    ("C", "A denúncia será rejeitada quando faltar justa causa para o exercício da ação penal.", "Art. 395, III."),
    ("E", "Os crimes contra a dignidade sexual de vítima maior e capaz são de ação penal pública condicionada à representação.",
     "Incondicionada desde a Lei 13.718/2018."),
    ("C", "Morto o ofendido, o direito de representação passa ao cônjuge, ascendente, descendente ou irmão.", "Art. 24, § 1º."),
    ("E", "Na ação privada subsidiária da pública, a negligência do querelante gera perempção e extinção da punibilidade.",
     "O MP retoma a ação como parte principal."),
], 20)

SOURCES = ["CPP, arts. 24 a 62, 395 e 576 (com a Lei 15.438/2026); CP, arts. 100 a 106; Lei 9.099/1995, arts. 74 e 88; Lei 11.340/2006, art. 16; "
           "Lei 13.718/2018; Súmulas 714 do STF e 542 do STJ.", SRC_A]
