# -- coding: utf-8 --
"""Direitos Humanos · Estatuto da Pessoa Idosa (Lei 10.741/2003) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:estatuto-da-pessoa-idosa-lei-10-741-2003"

MATERIAL = material(
    "dh-idosa-02", "DH", TOPIC, "aprofundado",
    "Estatuto da Pessoa Idosa (Lei 10.741/2003)", "Direitos Humanos · Proteção específica",
    "direitos_humanos_pessoa_idosa_aprofundado", "Direitos_Humanos_Estatuto_Pessoa_Idosa_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Lei 10.741/2003",
    ["Estatuto da", "Pessoa Idosa"],
    ["Lei 10.741/2003, com as Leis 13.466/2017 e 14.423/2022: prioridade, direitos fundamentais,",
     "proteção e crimes, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e prioridade", "60 anos, prioridade e prioridade especial dos 80+"),
     ("02", "Direitos fundamentais", "alimentos, saúde, educação, trabalho e assistência"),
     ("03", "Transporte e moradia", "gratuidades, vagas e reservas"),
     ("04", "Proteção e Justiça", "medidas de proteção, Ministério Público e prioridade processual"),
     ("05", "Crimes", "ação penal, procedimento e principais tipos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Estatuto da Pessoa Idosa (Lei 10.741/2003) — Direitos Humanos",
    "Base: Lei 10.741/2003, com as alterações das Leis 13.466/2017 e 14.423/2022; CF, art. 230.", 100)

THEORY = [
    exam("Como estudar este material",
         "É lei cheia de **números**: **60** anos (pessoa idosa), **65** (gratuidade no transporte urbano e BPC), **80** (prioridade especial), "
         "**10%** de assentos, **2 vagas** gratuitas no interestadual, **50%** de desconto, **3%** das moradias, **5%** das vagas de "
         "estacionamento. Na parte penal, decore: **ação pública incondicionada** e o procedimento da **Lei 9.099** para crimes com pena máxima "
         "**até 4 anos**."),

    h2("1. Conceito e prioridade"),
    bl("O Estatuto regula os direitos das pessoas com idade **igual ou superior a 60 anos** (art. 1º). A **Lei 14.423/2022** trocou as expressões "
       "“idoso” e “idosos” por **“pessoa idosa”** e “pessoas idosas”.",
       "É obrigação da **família, da comunidade, da sociedade e do Poder Público** assegurar à pessoa idosa, com **absoluta prioridade**, a "
       "efetivação do direito à vida, saúde, alimentação, educação, cultura, esporte, lazer, trabalho, cidadania, liberdade, dignidade, respeito "
       "e convivência familiar e comunitária (art. 3º).",
       "A garantia de prioridade compreende, entre outros: **atendimento preferencial imediato e individualizado** em órgãos públicos e privados "
       "prestadores de serviços; preferência na formulação de **políticas públicas**; destinação privilegiada de **recursos**; priorização do "
       "atendimento pela **própria família**, em detrimento do atendimento asilar; e prioridade no recebimento da **restituição do Imposto de "
       "Renda**.",
       "Nenhuma pessoa idosa será objeto de **negligência, discriminação, violência, crueldade ou opressão**, e todo atentado a seus direitos será "
       "punido (art. 4º). Todo cidadão tem o **dever de comunicar** à autoridade qualquer violação de que tenha conhecimento (art. 6º)."),
    key("Prioridade especial dos maiores de 80 anos (Lei 13.466/2017)",
        "Dentre as pessoas idosas, é assegurada **prioridade especial** aos **maiores de 80 anos**, atendendo-se às suas necessidades **sempre "
        "preferencialmente** em relação às demais pessoas idosas (art. 3º, § 2º). A regra vale também na **saúde** (exceto emergências) e na "
        "**tramitação processual** (art. 71, § 5º)."),

    h2("2. Direitos fundamentais"),
    bl("O **envelhecimento** é direito **personalíssimo**, e sua proteção é direito social (art. 8º).",
       "**Alimentos** (arts. 11 a 14): a obrigação é **solidária**, podendo a pessoa idosa **optar** entre os prestadores. As **transações** sobre "
       "alimentos podem ser celebradas perante o **Promotor de Justiça** ou o **Defensor Público**, que as **referendarão**, e passam a ter efeito "
       "de **título executivo extrajudicial**. Se a pessoa idosa ou seus familiares não tiverem condições, cabe ao **Poder Público** prover o "
       "sustento, no âmbito da **assistência social**.",
       "**Saúde** (arts. 15 a 19): atenção integral pelo **SUS**; fornecimento **gratuito de medicamentos**, especialmente os de uso continuado; é "
       "**vedada a discriminação** nos **planos de saúde** pela cobrança de **valores diferenciados em razão da idade**; a pessoa idosa internada "
       "ou em observação tem direito a **acompanhante**. Os casos de suspeita ou confirmação de **violência** contra pessoa idosa são de "
       "**notificação compulsória** pelos serviços de saúde.",
       "**Cultura e lazer** (art. 23): **desconto de pelo menos 50%** nos ingressos para eventos artísticos, culturais, esportivos e de lazer, e "
       "acesso preferencial.",
       "**Trabalho** (art. 27): é **vedada a discriminação** e a fixação de **limite máximo de idade** em concursos, **ressalvados** os casos em "
       "que a **natureza do cargo** o exigir. O **primeiro critério de desempate** em concurso público é a **idade**, dando-se preferência ao de "
       "**idade mais elevada**.",
       "**Assistência social** (art. 34): à pessoa idosa a partir de **65 anos** que não tenha meios de prover sua subsistência nem de tê-la "
       "provida pela família é assegurado o **benefício mensal de 1 salário mínimo** (**BPC**, da LOAS)."),

    h2("3. Transporte e moradia"),
    tb(["Direito", "Regra do Estatuto"], [0.32, 0.68], [
        ("**Transporte urbano e semiurbano** (art. 39)", "**Gratuidade** aos **maiores de 65 anos**, mediante apresentação de documento de identidade; "
         "**10% dos assentos** reservados e identificados. Para pessoas entre **60 e 65**, a lei local pode conceder a gratuidade"),
        ("**Transporte interestadual** (art. 40)", "**2 vagas gratuitas** por veículo para pessoas idosas com **renda igual ou inferior a 2 salários "
         "mínimos**; acima disso, **desconto de, no mínimo, 50%** no valor das passagens para os demais idosos nessa faixa de renda"),
        ("**Estacionamento** (art. 41)", "**5% das vagas** nos estacionamentos públicos e privados, posicionadas para maior comodidade"),
        ("**Embarque**", "Prioridade no **embarque** no sistema de transporte coletivo (art. 42)"),
        ("**Moradia** (art. 38)", "Nos programas habitacionais públicos ou subsidiados, reserva de pelo menos **3% das unidades** residenciais; "
         "implantação de equipamentos urbanos comunitários; eliminação de **barreiras arquitetônicas**"),
    ]),
    bl("As **entidades de longa permanência** (ILPI) que abrigam pessoas idosas devem firmar **contrato de prestação de serviços** e podem cobrar "
       "participação no custeio de até **70%** do benefício previdenciário ou assistencial recebido (art. 35)."),

    h2("4. Medidas de proteção e acesso à Justiça"),
    bl("As **medidas de proteção** são aplicáveis sempre que os direitos forem ameaçados ou violados por **ação ou omissão da sociedade ou do "
       "Estado**, por **falta, omissão ou abuso** da família, curador ou entidade, ou em razão da **condição pessoal** da pessoa idosa (art. 43).",
       "Podem ser determinadas pelo **Ministério Público** ou pelo **Poder Judiciário**, entre elas: encaminhamento à **família** ou curador, "
       "orientação e acompanhamento temporários, **requisição de tratamento** de saúde, inclusão em programa de **tratamento de dependentes** de "
       "álcool ou drogas, **abrigo** em entidade e **abrigo temporário** (art. 45).",
       "O **Ministério Público** instaura **inquérito civil** e **ação civil pública**, promove a ação de **alimentos**, a de **interdição** "
       "quando cabível e atua como **substituto processual** da pessoa idosa em situação de risco (art. 74).",
       "**Prioridade processual** (art. 71): na tramitação de processos e na execução de atos judiciais em que figure como parte ou interveniente "
       "pessoa com **60 anos ou mais**, mediante prova da idade; a prioridade **não cessa com a morte** do beneficiado e se estende ao **cônjuge "
       "ou companheiro** sobrevivente com **60 anos ou mais**. Vale também em **processos administrativos**, bancos e na Defensoria Pública.",
       "Fiscalização das entidades: **Conselhos da Pessoa Idosa**, **Ministério Público** e **Vigilância Sanitária** (art. 52)."),

    h2("5. Crimes"),
    key("Regras gerais",
        "Os crimes do Estatuto são de **ação penal pública incondicionada**, **não** se aplicando as **imunidades** dos arts. **181 e 182 do "
        "Código Penal** (que isentam ou condicionam a punição de crimes patrimoniais entre parentes) (art. 95). Aos crimes cuja **pena máxima "
        "não ultrapasse 4 anos**, aplica-se o **procedimento** da **Lei 9.099/1995** (art. 94). O STF (ADI 3.096) entendeu que se aplica **apenas o "
        "rito célere**, e **não** os benefícios despenalizadores, como a transação penal."),
    tb(["Crime", "Conduta e pena"], [0.3, 0.7], [
        ("**Discriminação** (art. 96)", "Discriminar a pessoa idosa, impedindo ou dificultando seu acesso a operações bancárias, transporte, contratar "
         "ou exercer direitos por motivo de idade: **reclusão de 6 meses a 1 ano** e multa"),
        ("**Omissão de socorro** (art. 97)", "Deixar de prestar assistência à pessoa idosa em situação de iminente perigo: **detenção de 6 meses a 1 ano** "
         "e multa (aumenta se resulta lesão grave e triplica se resulta morte)"),
        ("**Abandono** (art. 98)", "Abandonar a pessoa idosa em **hospitais, casas de saúde, entidades de longa permanência** ou congêneres, ou não "
         "prover suas necessidades básicas, quando obrigado por lei: **detenção de 6 meses a 3 anos** e multa"),
        ("**Maus-tratos / exposição a perigo** (art. 99)", "Expor a perigo a integridade e a saúde da pessoa idosa, privando-a de alimentos e cuidados "
         "ou sujeitando-a a trabalho excessivo: **detenção de 2 meses a 1 ano**; com **lesão grave**, reclusão de 1 a 4 anos; com **morte**, "
         "reclusão de 4 a 12 anos"),
        ("**Apropriação** (art. 102)", "Apropriar-se de ou desviar **bens, proventos, pensão** ou qualquer rendimento da pessoa idosa: **reclusão de 1 a "
         "4 anos** e multa"),
        ("**Retenção de cartão** (art. 104)", "Reter o **cartão magnético** de conta bancária ou documento da pessoa idosa para assegurar recebimento "
         "ou ressarcimento de dívida: **detenção de 6 meses a 2 anos** e multa"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Idades**: 60 (pessoa idosa), **65** (transporte urbano gratuito e BPC), **80** (prioridade especial).",
       "**Alimentos**: obrigação **solidária**; transação referendada pelo **MP ou Defensoria** = título executivo **extrajudicial**.",
       "**Planos de saúde**: vedada a cobrança diferenciada **por idade**.",
       "**Concurso**: vedado limite de idade (salvo natureza do cargo); desempate pela **idade mais elevada**.",
       "**Transporte**: 10% dos assentos; interestadual, **2 vagas** gratuitas e **50%** de desconto (renda até 2 SM).",
       "**Crimes**: ação **pública incondicionada**; rito da Lei 9.099 até **4 anos**, **sem** benefícios despenalizadores."),
]

QUIZ = quiz([
    ("C", "O Estatuto da Pessoa Idosa destina-se a regular os direitos assegurados às pessoas com idade igual ou superior a sessenta anos.",
     "Art. 1º."),
    ("E", "A prioridade especial do Estatuto é assegurada às pessoas idosas maiores de setenta anos.",
     "É assegurada aos maiores de oitenta anos (art. 3º, § 2º)."),
    ("C", "A garantia de prioridade inclui o atendimento preferencial imediato e individualizado junto aos órgãos públicos e privados prestadores de serviços à população.",
     "Art. 3º, § 1º, I."),
    ("E", "A obrigação alimentar em favor da pessoa idosa é subsidiária, devendo ser cobrada primeiro do parente mais próximo.",
     "É solidária, e a pessoa idosa pode optar entre os prestadores (art. 12)."),
    ("C", "A transação relativa a alimentos celebrada perante o Promotor de Justiça ou o Defensor Público, e por eles referendada, tem efeito de título executivo extrajudicial.",
     "Art. 13."),
    ("E", "Os planos de saúde podem cobrar valores diferenciados em razão da idade da pessoa idosa, desde que previstos em contrato.",
     "É vedada a discriminação por cobrança diferenciada em razão da idade (art. 15, § 3º)."),
    ("C", "Os casos de suspeita ou confirmação de violência contra pessoa idosa são objeto de notificação compulsória pelos serviços de saúde.",
     "Art. 19."),
    ("E", "O Estatuto assegura à pessoa idosa desconto de vinte e cinco por cento nos ingressos para eventos culturais e esportivos.",
     "O desconto é de pelo menos 50% (art. 23)."),
    ("C", "O primeiro critério de desempate em concurso público é a idade, dando-se preferência ao de idade mais elevada.",
     "Art. 27, parágrafo único."),
    ("E", "É permitida a fixação de limite máximo de idade em qualquer concurso público, a critério da Administração.",
     "É vedada, ressalvados os casos em que a natureza do cargo o exigir (art. 27)."),
    ("C", "À pessoa idosa a partir de sessenta e cinco anos, sem meios de subsistência, é assegurado benefício mensal de um salário mínimo.",
     "Art. 34 (BPC)."),
    ("E", "A gratuidade dos transportes coletivos urbanos é assegurada a todas as pessoas com mais de sessenta anos, por força do Estatuto.",
     "O Estatuto garante aos maiores de 65; entre 60 e 65, a gratuidade depende da lei local (art. 39)."),
    ("C", "No transporte coletivo interestadual, reservam-se duas vagas gratuitas por veículo para pessoas idosas com renda igual ou inferior a dois salários mínimos.",
     "Art. 40, I."),
    ("E", "O Estatuto assegura à pessoa idosa dez por cento das vagas nos estacionamentos públicos e privados.",
     "São 5% das vagas (art. 41)."),
    ("C", "Nos programas habitacionais públicos ou subsidiados, a pessoa idosa goza de prioridade, com reserva de pelo menos três por cento das unidades residenciais.",
     "Art. 38, I."),
    ("E", "As medidas de proteção à pessoa idosa só podem ser determinadas pelo Poder Judiciário.",
     "Podem ser determinadas pelo Ministério Público ou pelo Poder Judiciário (art. 45)."),
    ("C", "A prioridade na tramitação processual não cessa com a morte do beneficiado, estendendo-se ao cônjuge ou companheiro sobrevivente com sessenta anos ou mais.",
     "Art. 71, § 2º."),
    ("E", "Os crimes definidos no Estatuto da Pessoa Idosa são, em regra, de ação penal pública condicionada à representação.",
     "São de ação penal pública incondicionada (art. 95)."),
    ("C", "Aos crimes do Estatuto cuja pena máxima não ultrapasse quatro anos aplica-se o procedimento da Lei 9.099/1995, sem os benefícios despenalizadores, segundo o STF.",
     "Art. 94; ADI 3.096."),
    ("E", "Aos crimes patrimoniais do Estatuto praticados por filho contra pai idoso aplica-se a imunidade do art. 181 do Código Penal.",
     "O art. 95 afasta os arts. 181 e 182 do CP."),
], 20)

SOURCES = [
    "Lei 10.741/2003 (Estatuto da Pessoa Idosa), com as Leis 13.466/2017 e 14.423/2022.",
    "Constituição Federal, art. 230; STF, ADI 3.096.",
    SRC_A,
]
