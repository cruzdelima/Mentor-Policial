# -- coding: utf-8 --
"""Direito Administrativo · Agentes públicos — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-agentes-02", "DA", "DA-04", "aprofundado",
    "Agentes públicos: conceito, classificação e regime", "Direito Administrativo · Agentes públicos",
    "administrativo_agentes_aprofundado", "Administrativo_Agentes_Publicos_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Agentes públicos",
    ["Agentes", "públicos"],
    ["Classificação dos agentes, cargo, emprego e função, concurso público, estabilidade, acumulação,",
     "teto e processo administrativo disciplinar, com 20 questões no estilo Cebraspe."],
    [("01", "Classificação", "agentes políticos, servidores, militares e particulares"),
     ("02", "Concurso público", "art. 37, II a IV, e cargos em comissão"),
     ("03", "Regras constitucionais", "estabilidade, acumulação, teto e aposentadoria"),
     ("04", "PAD", "sindicância, processo disciplinar e súmulas"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Agentes públicos: conceito, classificação, concurso, PAD e disposições constitucionais — Direito Administrativo",
    "Base: Constituição Federal (arts. 37 a 42), súmulas do STF e do STJ e doutrina.", 150)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **números** (validade do concurso, prazo da estabilidade, idade da compulsória), **quem pode ocupar** cargo em comissão "
         "e função de confiança, as **hipóteses de acumulação** e as **súmulas do PAD**. Os estatutos estaduais (Lei 6.123/1968 e Lei 6.783/1974, "
         "no edital do PMPE) têm materiais próprios."),

    h2("1. Conceito e classificação"),
    p("**Agente público** é toda pessoa física que exerce, ainda que **transitoriamente** ou **sem remuneração**, por eleição, nomeação, "
      "designação, contratação ou qualquer outra forma de investidura ou vínculo, mandato, cargo, emprego ou função pública (conceito amplo "
      "usado, por exemplo, na Lei de Improbidade, art. 2º)."),
    tb(["Espécie", "Quem são", "Vínculo"], [0.24, 0.46, 0.3], [
        ("**Agentes políticos**", "Chefes do Executivo e seus auxiliares imediatos (ministros, secretários), parlamentares; para parte da doutrina, "
         "magistrados e membros do MP", "Constitucional; mandato ou cargo"),
        ("**Servidores estatutários**", "Ocupantes de **cargo público** efetivo ou em comissão", "**Estatuto** (lei), não contrato"),
        ("**Empregados públicos**", "Ocupantes de **emprego público**, em regra nas estatais", "**CLT** (contrato de trabalho)"),
        ("**Temporários**", "Contratados por tempo determinado para necessidade **temporária** de **excepcional** interesse público (art. 37, IX)", "Regime especial (lei de cada ente)"),
        ("**Militares**", "Forças Armadas (art. 142) e militares dos Estados: **PM e CBM** (art. 42)", "Estatuto próprio"),
        ("**Particulares em colaboração**", "**Designados** (jurados, mesários), **voluntários**, **delegados** (concessionários, cartorários) e **credenciados**", "Variado"),
    ]),
    tb(["Conceito", "O que é"], [0.2, 0.8], [
        ("Cargo", "Conjunto de atribuições e responsabilidades na estrutura organizacional, **criado por lei**, com denominação própria, ocupado por servidor estatutário"),
        ("Emprego", "Núcleo de encargos ocupado por empregado sob **regime contratual** (CLT)"),
        ("Função", "Atribuição ou conjunto de atribuições sem cargo ou emprego correspondente (ex.: função de confiança, função temporária)"),
    ]),

    h2("2. Acesso: concurso público (art. 37, I a IV e VIII)"),
    bl("Cargos, empregos e funções são acessíveis aos **brasileiros** que preencham os requisitos da lei e aos **estrangeiros, na forma da lei** (I).",
       "A investidura em **cargo ou emprego** depende de **aprovação prévia em concurso** de provas ou de provas e títulos, ressalvadas as "
       "nomeações para **cargo em comissão** declarado em lei de livre nomeação e exoneração (II).",
       "O concurso tem **validade de até dois anos**, **prorrogável uma vez, por igual período** (III).",
       "Durante o prazo improrrogável do edital, o aprovado será **convocado com prioridade** sobre novos concursados (IV).",
       "A lei reservará percentual de cargos e empregos para **pessoas com deficiência** (VIII)."),
    key("Função de confiança × cargo em comissão (art. 37, V)",
        "As **funções de confiança** são exercidas **exclusivamente por servidores ocupantes de cargo efetivo**; os **cargos em comissão** são "
        "preenchidos por servidores de carreira nos casos, condições e **percentuais mínimos** previstos em lei. Ambos destinam-se **apenas às "
        "atribuições de direção, chefia e assessoramento**."),
    tb(["Súmula", "Conteúdo"], [0.2, 0.8], [
        ("**SV 43**", "É inconstitucional toda modalidade de provimento que propicie ao servidor investir-se, **sem prévia aprovação em concurso** "
         "destinado ao seu provimento, em cargo que não integra a carreira na qual anteriormente investido (veda a **ascensão** e a **transposição**)"),
        ("**SV 44**", "Só por **lei** se pode sujeitar a **exame psicotécnico** a habilitação de candidato a cargo público"),
        ("**Súmula 683 do STF**", "O **limite de idade** para inscrição em concurso só se legitima quando puder ser justificado pela natureza das atribuições do cargo"),
        ("**Tema 161 (STF)**", "O aprovado **dentro do número de vagas** do edital tem **direito subjetivo à nomeação**"),
    ]),
    nt("O candidato aprovado **fora** das vagas tem mera expectativa, salvo preterição arbitrária e imotivada (STF, Tema 784). Tatuagem só "
       "impede o ingresso quando seu conteúdo violar valores constitucionais (STF, Tema 838)."),

    h2("3. Estabilidade e institutos correlatos (art. 41)"),
    bl("São **estáveis após três anos de efetivo exercício** os servidores nomeados para cargo de provimento **efetivo** em virtude de concurso.",
       "Condição obrigatória: **avaliação especial de desempenho** por comissão instituída para essa finalidade (§ 4º).",
       "O servidor estável só perde o cargo: I – em virtude de **sentença judicial transitada em julgado**; II – mediante **processo "
       "administrativo** em que lhe seja assegurada **ampla defesa**; III – mediante **procedimento de avaliação periódica de desempenho**, na "
       "forma de **lei complementar**. E também por **excesso de despesa com pessoal** (art. 169, § 4º).",
       "Empregados públicos e ocupantes só de cargo em comissão **não** adquirem estabilidade do art. 41."),
    tb(["Instituto", "Conceito"], [0.22, 0.78], [
        ("**Reintegração**", "Invalidada por sentença a demissão do estável, ele é **reintegrado**; o eventual ocupante da vaga, se estável, é reconduzido ao cargo de origem, sem indenização, aproveitado em outro cargo ou posto em disponibilidade (§ 2º)"),
        ("**Disponibilidade**", "Extinto o cargo ou declarada a sua desnecessidade, o estável fica em disponibilidade, com **remuneração proporcional ao tempo de serviço**, até seu adequado aproveitamento (§ 3º)"),
        ("**Aproveitamento**", "Retorno à atividade do servidor em disponibilidade"),
        ("**Recondução**", "Retorno do estável ao cargo anteriormente ocupado (por inabilitação em estágio probatório de outro cargo ou reintegração do anterior ocupante)"),
    ]),
    trap("Pegadinha: estágio probatório × estabilidade",
         "A estabilidade é adquirida em **três anos** (EC 19/1998) e exige **avaliação especial de desempenho**. A banca escreve “dois anos” "
         "(regra antiga) ou diz que a estabilidade é “no cargo”: ela é **no serviço público**, não no cargo."),

    h2("4. Acumulação, teto e outras regras"),
    key("Acumulação remunerada (art. 37, XVI)",
        "É **vedada**, **exceto**, quando houver **compatibilidade de horários**: a) a de **dois cargos de professor**; b) a de **um cargo de "
        "professor com outro técnico ou científico**; c) a de **dois cargos ou empregos privativos de profissionais de saúde**, com profissões "
        "regulamentadas. A proibição se estende a empregos e funções e abrange autarquias, fundações, empresas públicas, sociedades de economia "
        "mista, suas subsidiárias e sociedades controladas direta ou indiretamente pelo poder público (XVII)."),
    bl("**Militares dos Estados**: podem acumular cargo de **professor** ou de **profissional de saúde** com o cargo militar, com prevalência da "
       "atividade militar (art. 42, § 3º, na redação da EC 101/2019).",
       "**Teto remuneratório** (art. 37, XI): o subsídio dos **Ministros do STF** é o teto geral. Nos **Estados**, o subteto é, no **Executivo**, o "
       "subsídio do **Governador**; no Legislativo, o dos Deputados Estaduais; no Judiciário, o dos **Desembargadores** do TJ (limitado a 90,25% "
       "do subsídio dos Ministros do STF), aplicável também a MP, Procuradores e Defensores.",
       "**Aposentadoria compulsória** aos **75 anos** (art. 40, § 1º, II, com a LC 152/2015).",
       "**Direito de greve** do servidor civil: nos termos de **lei específica** (art. 37, VII); vedado a policiais (STF) e a militares (art. 142, § 3º, IV).",
       "**Sindicalização** do servidor civil: livre (art. 37, VI); vedada aos militares.",
       "**Desvio de função** não gera direito ao reenquadramento, mas dá direito às **diferenças salariais** (Súmula 378 do STJ)."),

    h2("5. Processo administrativo disciplinar (noções gerais)"),
    bl("A Administração tem o **dever** de apurar irregularidades de que tiver ciência (poder-dever disciplinar).",
       "Instrumentos: **sindicância** (pode ser investigativa ou punitiva, para penas leves) e **processo administrativo disciplinar (PAD)**, "
       "obrigatório para as penas mais graves (demissão, cassação de aposentadoria, suspensão longa), com **contraditório e ampla defesa** "
       "(art. 5º, LV).",
       "As instâncias **penal, civil e administrativa** são **independentes**. A absolvição penal só repercute na esfera administrativa quando "
       "negar a **existência do fato** ou a **autoria**; a absolvição por falta de provas não impede a punição disciplinar."),
    tb(["Súmula", "Conteúdo"], [0.2, 0.8], [
        ("**SV 5**", "A falta de **defesa técnica por advogado** no processo administrativo disciplinar **não ofende** a Constituição"),
        ("**SV 21**", "É inconstitucional exigir **depósito ou arrolamento prévio** de dinheiro ou bens para admissibilidade de **recurso administrativo**"),
        ("**Súmula 591 do STJ**", "É permitida a **prova emprestada** no PAD, desde que autorizada pelo juízo competente e respeitados o contraditório e a ampla defesa"),
        ("**Súmula 611 do STJ**", "Desde que devidamente motivada e com amparo em investigação ou sindicância, é permitida a instauração de PAD com base em **denúncia anônima**"),
        ("**Súmula 641 do STJ**", "A **portaria de instauração** do PAD **dispensa a exposição detalhada dos fatos** a serem apurados"),
        ("**Súmula 665 do STJ**", "O controle jurisdicional do PAD restringe-se ao exame da **regularidade do procedimento** e da **legalidade** do ato, não alcançando o mérito"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Classificação**: estatutário (cargo, estatuto) × empregado (emprego, CLT) × temporário (art. 37, IX) × particular em colaboração.",
       "**Concurso**: validade até 2 anos, prorrogável uma vez por igual período; prioridade na convocação; aprovado nas vagas tem direito à nomeação.",
       "**Confiança × comissão**: função só para efetivos; ambos só para direção, chefia e assessoramento.",
       "**Estabilidade**: 3 anos + avaliação especial; perda nas hipóteses do art. 41, § 1º.",
       "**Acumulação**: professor + professor; professor + técnico/científico; saúde + saúde.",
       "**PAD**: SV 5, SV 21, Súmulas 591, 611 e 641 do STJ; independência das instâncias."),
]

QUIZ = quiz([
    ("C", "Considera-se agente público quem exerce, ainda que transitoriamente ou sem remuneração, mandato, cargo, emprego ou função pública.",
     "Conceito amplo, adotado, por exemplo, na Lei de Improbidade."),
    ("E", "Os empregados públicos das empresas estatais são regidos por estatuto próprio, e não pela CLT.",
     "Empregados públicos ocupam emprego e são regidos pela CLT."),
    ("C", "O prazo de validade do concurso público será de até dois anos, prorrogável uma vez, por igual período.",
     "Art. 37, III."),
    ("E", "As funções de confiança podem ser exercidas por qualquer pessoa, ainda que sem vínculo com a Administração, desde que destinadas a atribuições de direção.",
     "As funções de confiança são exclusivas de servidores ocupantes de cargo efetivo (art. 37, V)."),
    ("C", "Os cargos em comissão e as funções de confiança destinam-se apenas às atribuições de direção, chefia e assessoramento.",
     "Art. 37, V."),
    ("E", "São estáveis, após dois anos de efetivo exercício, os servidores nomeados para cargo de provimento efetivo em virtude de concurso público.",
     "Desde a EC 19/1998, o prazo é de três anos, com avaliação especial de desempenho."),
    ("C", "O servidor público estável poderá perder o cargo mediante procedimento de avaliação periódica de desempenho, na forma de lei complementar, assegurada ampla defesa.",
     "Art. 41, § 1º, III."),
    ("E", "Extinto o cargo, o servidor estável será exonerado, com direito a indenização.",
     "Ficará em disponibilidade, com remuneração proporcional ao tempo de serviço, até seu adequado aproveitamento (art. 41, § 3º)."),
    ("C", "É permitida a acumulação remunerada de um cargo de professor com outro técnico ou científico, desde que haja compatibilidade de horários.",
     "Art. 37, XVI, b."),
    ("E", "É permitida a acumulação remunerada de dois cargos técnicos, desde que haja compatibilidade de horários.",
     "Não há essa hipótese. As exceções são: dois de professor; professor + técnico ou científico; dois de profissionais de saúde."),

    ("C", "A falta de defesa técnica por advogado no processo administrativo disciplinar não ofende a Constituição.",
     "Súmula Vinculante 5."),
    ("E", "É constitucional a exigência de depósito prévio de dinheiro como condição de admissibilidade de recurso administrativo.",
     "Súmula Vinculante 21: é inconstitucional."),
    ("C", "Segundo o STJ, é admitida a instauração de processo administrativo disciplinar com base em denúncia anônima, desde que devidamente motivada e com amparo em investigação ou sindicância.",
     "Súmula 611 do STJ."),
    ("E", "A portaria de instauração do PAD deve conter a exposição detalhada dos fatos a serem apurados, sob pena de nulidade.",
     "Súmula 641 do STJ: a portaria dispensa a exposição detalhada dos fatos."),
    ("C", "A absolvição criminal que negue a existência do fato ou a autoria repercute na esfera administrativa.",
     "Nas demais hipóteses, como a absolvição por falta de provas, as instâncias são independentes."),
    ("E", "A exigência de exame psicotécnico em concurso público pode ser estabelecida apenas no edital, independentemente de previsão legal.",
     "Súmula Vinculante 44: só por lei."),
    ("C", "O candidato aprovado dentro do número de vagas previsto no edital tem direito subjetivo à nomeação, segundo o STF.",
     "Tema 161 da repercussão geral."),
    ("E", "É constitucional a ascensão funcional que permita ao servidor investir-se, sem concurso, em cargo de carreira diversa daquela em que foi investido.",
     "Súmula Vinculante 43: é inconstitucional."),
    ("C", "Os militares dos estados podem acumular o cargo militar com cargo de professor ou de profissional de saúde, com prevalência da atividade militar, nas hipóteses do art. 37, XVI.",
     "Art. 42, § 3º, na redação da EC 101/2019."),
    ("E", "O servidor em desvio de função tem direito ao reenquadramento no cargo cujas atribuições efetivamente exerce.",
     "Súmula 378 do STJ: não há reenquadramento, mas são devidas as diferenças salariais."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, LV, 37, I a XVII, 39 a 42, 142 e 169, § 4º; Lei 8.429/1992, art. 2º; LC 152/2015.",
    "STF: Súmulas Vinculantes 5, 13, 21, 43 e 44; Súmula 683; Temas 161, 784 e 838. STJ: Súmulas 378, 591, 611, 641 e 665.",
    "Doutrina: Di Pietro, Direito administrativo; Carvalho Filho, Manual de direito administrativo.",
    SRC_A,
]
