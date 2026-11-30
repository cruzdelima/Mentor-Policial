# -- coding: utf-8 --
"""Direito Constitucional · ECA, Estatuto da Juventude e Lei Maria da Penha — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:eca-estatuto-da-juventude-e-lei-maria-da-penha"
TOPIC_PM = "PMPE26_TEN:eca-estatuto-da-juventude-e-lei-maria-da-penha"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-eca-mulher-02", "DC", TOPIC, "aprofundado",
    "ECA, Estatuto da Juventude e Lei Maria da Penha", "Direito Constitucional · Família, criança, jovem e mulher",
    "constitucional_eca_juventude_mulher_aprofundado", "Constitucional_ECA_Juventude_Maria_da_Penha_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Criança, jovem e mulher",
    ["ECA, Juventude e", "Maria da Penha"],
    ["Estatuto da Criança e do Adolescente, Estatuto da Juventude e Lei Maria da Penha, com foco",
     "na atuação policial, com 20 questões no estilo Cebraspe."],
    [("01", "ECA", "conceitos, direitos, ato infracional e apreensão"),
     ("02", "Medidas socioeducativas", "internação, prazos e Conselho Tutelar"),
     ("03", "Estatuto da Juventude", "jovens de 15 a 29 anos e seus direitos"),
     ("04", "Lei Maria da Penha", "formas de violência, atuação policial e medidas protetivas"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: ECA (Lei 8.069/1990), Estatuto da Juventude (Lei 12.852/2013) e Lei Maria da Penha (Lei 11.340/2006) — Direito Constitucional",
    "Base: Leis 8.069/1990, 12.852/2013 e 11.340/2006, Constituição Federal (arts. 226 a 228) e súmulas do STJ.", 180)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "São três leis numa só linha do edital. A banca cobra **idades**, **prazos** e o que **a polícia deve fazer**: apreensão de "
         "adolescente, afastamento do agressor do lar, medidas protetivas. Decore as tabelas de números e as súmulas do STJ sobre a Lei Maria "
         "da Penha."),

    h2("1. Base constitucional"),
    bl("**Art. 226, § 8º, da CF**: o Estado assegurará a assistência à família e criará mecanismos para **coibir a violência no âmbito de "
       "suas relações** — fundamento da Lei Maria da Penha.",
       "**Art. 227**: **prioridade absoluta** à criança, ao adolescente e ao **jovem**, dever da família, da sociedade e do Estado — fundamento "
       "do ECA e do Estatuto da Juventude (EC 65/2010).",
       "**Art. 228**: são penalmente **inimputáveis os menores de dezoito anos**, sujeitos às normas da legislação especial (o ECA)."),

    h2("2. ECA (Lei 8.069/1990): conceitos e direitos"),
    tb(["Conceito", "Regra"], [0.3, 0.7], [
        ("**Criança**", "Pessoa até **12 anos incompletos** (art. 2º)"),
        ("**Adolescente**", "Pessoa entre **12 e 18 anos** de idade"),
        ("Aplicação excepcional", "O ECA aplica-se, nos casos expressos em lei, às pessoas entre **18 e 21 anos** (ex.: cumprimento de internação)"),
        ("Doutrina adotada", "**Proteção integral**: criança e adolescente como **sujeitos de direitos**, em condição peculiar de desenvolvimento"),
        ("Castigo físico (art. 18-A)", "Direito de ser educado **sem castigo físico ou tratamento cruel ou degradante** (Lei 13.010/2014, “Lei Menino Bernardo”)"),
        ("Comunicação obrigatória (art. 13)", "Casos de **suspeita ou confirmação** de castigo físico, tratamento cruel ou degradante e **maus-tratos** são "
         "obrigatoriamente comunicados ao **Conselho Tutelar**"),
    ]),
    key("Conselho Tutelar (arts. 131 e 132)",
        "Órgão **permanente e autônomo, não jurisdicional**, encarregado pela sociedade de zelar pelos direitos da criança e do adolescente. Em "
        "cada Município (e em cada Região Administrativa do DF) haverá **no mínimo um** Conselho Tutelar, composto de **cinco membros**, "
        "escolhidos pela **população local** para mandato de **quatro anos**, permitida a **recondução por novos processos de escolha**."),

    h2("3. ECA: ato infracional e atuação policial"),
    bl("**Ato infracional** é a conduta descrita como **crime ou contravenção penal** (art. 103). Considera-se a idade do adolescente **na data "
       "do fato** (art. 104, parágrafo único).",
       "**Criança** que pratica ato infracional recebe **medidas de proteção** (art. 101), aplicadas pelo **Conselho Tutelar** ou pelo juiz; "
       "**não** recebe medida socioeducativa (art. 105).",
       "**Adolescente** recebe **medidas socioeducativas** (art. 112), aplicadas pelo **juiz**."),
    key("Apreensão do adolescente (arts. 106 a 108 e 172 a 178)",
        "Nenhum adolescente será privado de sua liberdade senão em **flagrante de ato infracional** ou por **ordem escrita e fundamentada da "
        "autoridade judiciária** competente (art. 106). A apreensão e o local onde está recolhido serão **incontinenti comunicados** à autoridade "
        "judiciária competente e à **família** do apreendido ou à pessoa por ele indicada (art. 107). O adolescente apreendido em flagrante é "
        "encaminhado à **autoridade policial competente** — havendo **repartição policial especializada**, a ela (art. 172)."),
    bl("Ato infracional com **violência ou grave ameaça**: a autoridade policial lavra **auto de apreensão** (art. 173).",
       "É **proibido** conduzir ou transportar adolescente em **compartimento fechado de veículo policial**, em condições atentatórias à sua "
       "dignidade ou que impliquem risco à sua integridade física ou mental (art. 178).",
       "**Internação provisória** (antes da sentença): prazo **máximo de 45 dias** (art. 108).",
       "Crimes do ECA ligados à atuação policial: **privar** a criança ou o adolescente de liberdade fora do flagrante ou sem ordem escrita "
       "(art. 230); deixar a autoridade policial de **comunicar imediatamente** a apreensão ao juiz e à família (art. 231); submeter criança ou "
       "adolescente a **vexame ou constrangimento** (art. 232).",
       "**Corrupção de menores** (art. 244-B): corromper ou facilitar a corrupção de menor de 18 anos, com ele praticando infração penal ou "
       "induzindo-o a praticá-la — reclusão de 1 a 4 anos. É crime **formal** (Súmula 500 do STJ)."),

    h2("4. Medidas socioeducativas (art. 112)"),
    tb(["Medida", "Regra"], [0.3, 0.7], [
        ("Advertência", "Admoestação verbal, reduzida a termo e assinada"),
        ("Obrigação de reparar o dano", "Restituição, ressarcimento ou compensação do prejuízo"),
        ("Prestação de serviços à comunidade", "Por período **não excedente a 6 meses**, jornada **máxima de 8 horas semanais**"),
        ("Liberdade assistida", "Prazo **mínimo de 6 meses**, podendo ser prorrogada, revogada ou substituída"),
        ("Semiliberdade", "Desde o início ou como transição para o meio aberto; não comporta prazo determinado"),
        ("Internação", "Privação de liberdade sujeita aos princípios de **brevidade**, **excepcionalidade** e respeito à condição peculiar de pessoa em desenvolvimento"),
    ]),
    key("Internação: números (arts. 121 e 122)",
        "Sem prazo determinado; **reavaliação no máximo a cada 6 meses**; **nunca mais de 3 anos**; **liberação compulsória aos 21 anos**. "
        "Só cabe quando: I – ato infracional cometido mediante **grave ameaça ou violência a pessoa**; II – **reiteração** no cometimento de "
        "outras infrações graves; III – **descumprimento reiterado e injustificável** de medida anterior (internação-sanção de até **3 meses**)."),
    nt("Súmula 492 do STJ: o ato infracional análogo ao **tráfico de drogas**, por si só, **não conduz obrigatoriamente** à internação."),

    h2("5. Estatuto da Juventude (Lei 12.852/2013)"),
    bl("**Jovens** são as pessoas com idade **entre 15 e 29 anos** (art. 1º, § 1º).",
       "Aos **adolescentes de 15 a 18 anos** aplica-se o **ECA** e, **excepcionalmente**, o Estatuto da Juventude, quando não conflitar com as "
       "normas de proteção integral (art. 1º, § 2º).",
       "O Estatuto cria o **Sistema Nacional de Juventude (SINAJUVE)** e prevê **Conselhos de Juventude**, órgãos **permanentes e autônomos, "
       "não jurisdicionais**.",
       "Princípios: autonomia e emancipação dos jovens; participação social e política; reconhecimento do jovem como **sujeito de direitos "
       "universais, geracionais e singulares**; respeito à identidade e à diversidade; vida segura, cultura da paz e não discriminação; "
       "diálogo entre as gerações."),
    tb(["Direito", "Regra que cai"], [0.3, 0.7], [
        ("Meia-entrada", "Estudantes e **jovens de baixa renda** têm direito a **meia-entrada** em eventos artístico-culturais e esportivos (limitada a "
         "**40%** dos ingressos, pela Lei 12.933/2013)"),
        ("Transporte interestadual", "Reserva de **2 vagas gratuitas** por veículo para jovens de baixa renda e de **2 vagas com desconto de no mínimo 50%**, "
         "usadas depois de esgotadas as gratuitas"),
        ("Segurança pública e acesso à justiça", "Direito de viver em ambiente seguro, sem violência; prioridade para jovens em situação de **risco e "
         "vulnerabilidade** e **egressos do sistema prisional**; acesso à Defensoria Pública"),
        ("Outros", "Cidadania e participação; educação; profissionalização, trabalho e renda; diversidade e igualdade; saúde; cultura; comunicação; "
         "desporto e lazer; território e mobilidade; sustentabilidade e meio ambiente"),
    ]),
    nt("Baixa renda, para esses benefícios, é a família inscrita no **CadÚnico** com renda mensal de até **dois salários mínimos** "
       "(Decreto 8.537/2015). A comprovação se faz pela **ID Jovem**."),

    h2("6. Lei Maria da Penha (Lei 11.340/2006): conceitos"),
    key("Violência doméstica e familiar contra a mulher (art. 5º)",
        "Qualquer ação ou omissão **baseada no gênero** que lhe cause morte, lesão, sofrimento físico, sexual ou psicológico e dano moral ou "
        "patrimonial: I – no âmbito da **unidade doméstica** (inclusive pessoas esporadicamente agregadas); II – no âmbito da **família**; III – "
        "em qualquer **relação íntima de afeto**, na qual o agressor conviva ou tenha convivido com a ofendida, **independentemente de "
        "coabitação**. As relações pessoais enunciadas **independem de orientação sexual**."),
    tb(["Forma (art. 7º)", "Exemplos"], [0.22, 0.78], [
        ("**Física**", "Ofensa à integridade ou saúde corporal"),
        ("**Psicológica**", "Dano emocional, diminuição da autoestima, ameaça, constrangimento, humilhação, manipulação, isolamento, vigilância constante, "
         "perseguição, chantagem, violação da intimidade. É também **crime** (art. 147-B do CP, Lei 14.188/2021)"),
        ("**Sexual**", "Constranger a presenciar, manter ou participar de relação sexual não desejada; impedir o uso de método contraceptivo; forçar casamento, gravidez, aborto"),
        ("**Patrimonial**", "Retenção, subtração, destruição de objetos, documentos, instrumentos de trabalho, bens e recursos econômicos"),
        ("**Moral**", "**Calúnia, difamação ou injúria**"),
    ]),
    bl("Súmula 600 do STJ: para a configuração da violência doméstica, **não se exige coabitação** entre autor e vítima.",
       "O sujeito **passivo** é a **mulher**; o **ativo** pode ser homem ou mulher. O STJ aplica a lei à **mulher trans** (REsp 1.977.124).",
       "A lei também se aplica à violência contra filha, mãe, irmã, empregada doméstica, desde que **baseada no gênero** no contexto doméstico, "
       "familiar ou afetivo."),

    h2("7. Maria da Penha: atuação policial"),
    bl("**Atendimento policial e pericial especializado, ininterrupto**, prestado **preferencialmente por servidoras do sexo feminino** "
       "(art. 10-A).",
       "A autoridade policial deve (art. 11): garantir **proteção policial** quando necessário; encaminhar a ofendida ao hospital e ao IML; "
       "fornecer **transporte** para abrigo ou local seguro, quando houver risco de vida; **acompanhar** a ofendida para retirar seus pertences; "
       "informá-la dos seus direitos.",
       "Registrada a ocorrência, a autoridade policial deve remeter, no prazo de **48 horas**, expediente apartado ao juiz com o **pedido de "
       "medidas protetivas** (art. 12, III). O juiz decide em **48 horas** (art. 18)."),
    key("Afastamento imediato do agressor do lar (art. 12-C)",
        "Verificada a existência de **risco atual ou iminente à vida ou à integridade física ou psicológica** da mulher ou de seus dependentes, o "
        "agressor será **imediatamente afastado** do lar, domicílio ou local de convivência: I – pela **autoridade judicial**; II – pelo "
        "**delegado de polícia**, quando o Município **não for sede de comarca**; III – pelo **policial**, quando o Município não for sede de "
        "comarca e **não houver delegado disponível** no momento da denúncia. Nos casos II e III, o **juiz** será comunicado em **24 horas** e "
        "decidirá, em igual prazo, sobre a manutenção ou a revogação da medida, dando ciência ao MP."),
    nt("Nos casos de risco à integridade da ofendida ou à efetividade da medida protetiva, **não será concedida liberdade provisória** ao preso "
       "(art. 12-C, § 2º)."),

    h2("8. Maria da Penha: medidas protetivas e regras penais"),
    bl("Medidas que obrigam o agressor (art. 22): **suspensão da posse ou restrição do porte de armas**; **afastamento do lar**; **proibição de "
       "aproximação** e de **contato** com a ofendida, familiares e testemunhas; proibição de frequentar determinados lugares; restrição ou "
       "suspensão de visitas aos dependentes; **alimentos** provisórios; comparecimento a programas de recuperação; acompanhamento psicossocial.",
       "As medidas protetivas são concedidas em **juízo de cognição sumária**, a partir do depoimento da ofendida, **independentemente da "
       "tipificação penal**, do ajuizamento de ação, da existência de inquérito ou de boletim de ocorrência, e vigoram **enquanto persistir o "
       "risco** (art. 19, §§ 4º a 6º, Lei 14.550/2023).",
       "**Descumprir** decisão judicial que defere medida protetiva é **crime** (art. 24-A), com pena de **reclusão de 2 a 5 anos e multa** "
       "(Lei 14.994/2024). Na prisão em flagrante, **só o juiz** pode conceder fiança.",
       "**Renúncia à representação** (nos crimes de ação pública condicionada, como a ameaça): só **perante o juiz**, em **audiência "
       "especialmente designada**, antes do recebimento da denúncia, ouvido o MP (art. 16).",
       "É vedada a aplicação de pena de **cesta básica**, prestação pecuniária ou pagamento isolado de multa (art. 17).",
       "**Não se aplica a Lei 9.099/1995** aos crimes praticados com violência doméstica e familiar contra a mulher, independentemente da pena "
       "(art. 41)."),
    tb(["Súmula do STJ", "Conteúdo"], [0.2, 0.8], [
        ("536", "**Suspensão condicional do processo** e **transação penal** não se aplicam aos delitos da Lei Maria da Penha"),
        ("542", "A ação penal no crime de **lesão corporal** resultante de violência doméstica contra a mulher é **pública incondicionada**"),
        ("588", "Crime ou contravenção com **violência ou grave ameaça** no ambiente doméstico impossibilita a **substituição** da pena por restritiva de direitos"),
        ("589", "É **inaplicável o princípio da insignificância** nos crimes ou contravenções contra a mulher no âmbito das relações domésticas"),
        ("600", "Não se exige **coabitação**"),
    ]),

    h2("9. Como o Cebraspe cobra"),
    bl("**Idades**: criança até 12 incompletos; adolescente 12 a 18; jovem 15 a 29; ECA até 21 excepcionalmente.",
       "**Apreensão**: só flagrante ou ordem judicial escrita; comunicação imediata ao juiz e à família; sem compartimento fechado.",
       "**Internação**: 45 dias provisória; reavaliação a cada 6 meses; máximo 3 anos; liberação aos 21.",
       "**Conselho Tutelar**: 5 membros, 4 anos, recondução permitida.",
       "**Maria da Penha**: cinco formas de violência; sem coabitação; afastamento do lar pelo delegado ou policial (24 h); medidas protetivas "
       "sem inquérito; Lei 9.099 afastada; súmulas 536, 542, 588, 589 e 600."),
]

QUIZ = quiz([
    ("C", "Para o ECA, considera-se criança a pessoa até doze anos de idade incompletos, e adolescente aquela entre doze e dezoito anos de idade.",
     "Art. 2º da Lei 8.069/1990."),
    ("E", "Nenhum adolescente será privado de sua liberdade senão em flagrante de ato infracional ou por ordem escrita e fundamentada da autoridade policial competente.",
     "A ordem escrita e fundamentada deve ser da autoridade judiciária competente (art. 106)."),
    ("C", "A apreensão de qualquer adolescente e o local onde se encontra recolhido devem ser incontinenti comunicados à autoridade judiciária competente e à família do apreendido ou à pessoa por ele indicada.",
     "Art. 107. Deixar de fazer a comunicação é crime (art. 231)."),
    ("E", "À criança que pratica ato infracional aplicam-se as medidas socioeducativas, inclusive a internação.",
     "À criança aplicam-se apenas medidas de proteção (art. 105)."),
    ("C", "A internação, antes da sentença, pode ser determinada pelo prazo máximo de quarenta e cinco dias.",
     "Art. 108."),
    ("E", "O período máximo de internação do adolescente é de cinco anos, e a liberação será compulsória aos vinte e quatro anos de idade.",
     "O máximo é de três anos, e a liberação compulsória ocorre aos 21 anos (art. 121, §§ 3º e 5º)."),
    ("C", "É proibido conduzir ou transportar adolescente em compartimento fechado de veículo policial em condições atentatórias à sua dignidade ou que impliquem risco à sua integridade física ou mental.",
     "Art. 178 do ECA."),
    ("E", "O Conselho Tutelar é órgão jurisdicional, composto de três membros nomeados pelo juiz da infância e da juventude.",
     "É órgão permanente, autônomo e não jurisdicional, com cinco membros escolhidos pela população local para mandato de quatro anos."),
    ("C", "Segundo o Estatuto da Juventude, são consideradas jovens as pessoas com idade entre quinze e vinte e nove anos.",
     "Art. 1º, § 1º, da Lei 12.852/2013."),
    ("E", "Aos adolescentes com idade entre quinze e dezoito anos aplica-se exclusivamente o Estatuto da Juventude, afastado o ECA.",
     "Aplica-se o ECA e, excepcionalmente, o Estatuto da Juventude, quando não conflitar com as normas de proteção integral (art. 1º, § 2º)."),

    ("C", "A violência moral, nos termos da Lei Maria da Penha, é entendida como qualquer conduta que configure calúnia, difamação ou injúria.",
     "Art. 7º, V, da Lei 11.340/2006."),
    ("E", "A configuração da violência doméstica e familiar contra a mulher em relação íntima de afeto exige a coabitação entre o agressor e a vítima.",
     "A lei dispensa a coabitação (art. 5º, III), e a Súmula 600 do STJ confirma o entendimento."),
    ("C", "Verificado risco atual ou iminente à vida ou à integridade física ou psicológica da mulher, o agressor pode ser imediatamente afastado do lar pelo policial, quando o município não for sede de comarca e não houver delegado disponível no momento da denúncia.",
     "Art. 12-C, III. O juiz deve ser comunicado em 24 horas."),
    ("E", "Afastado o agressor do lar pelo delegado de polícia, o juiz deverá ser comunicado no prazo de setenta e duas horas.",
     "O juiz é comunicado em 24 horas e decide, em igual prazo, sobre a manutenção ou revogação da medida (art. 12-C, § 1º)."),
    ("C", "As medidas protetivas de urgência podem ser concedidas independentemente da tipificação penal da violência, do ajuizamento de ação penal ou cível, da existência de inquérito policial ou do registro de boletim de ocorrência.",
     "Art. 19, § 5º, incluído pela Lei 14.550/2023."),
    ("E", "Aos crimes praticados com violência doméstica e familiar contra a mulher aplica-se a Lei 9.099/1995 quando a pena máxima não for superior a dois anos.",
     "O art. 41 afasta a Lei 9.099/1995 independentemente da pena prevista."),
    ("C", "Segundo o STJ, a ação penal nos crimes de lesão corporal resultante de violência doméstica contra a mulher é pública incondicionada.",
     "Súmula 542 do STJ."),
    ("E", "A renúncia à representação da ofendida, nos crimes da Lei Maria da Penha sujeitos à representação, pode ser feita perante a autoridade policial, a qualquer tempo.",
     "Só é admitida perante o juiz, em audiência especialmente designada, antes do recebimento da denúncia e ouvido o MP (art. 16)."),
    ("C", "O atendimento policial à mulher em situação de violência doméstica deve ser especializado e ininterrupto, prestado preferencialmente por servidoras do sexo feminino.",
     "Art. 10-A da Lei Maria da Penha."),
    ("E", "O princípio da insignificância é aplicável às contravenções penais praticadas contra a mulher no âmbito das relações domésticas, desde que ausente violência física.",
     "Súmula 589 do STJ: é inaplicável o princípio da insignificância nos crimes ou contravenções contra a mulher no âmbito das relações domésticas."),
], 20)

SOURCES = [
    "Lei 8.069/1990 (ECA), arts. 2º, 13, 18-A, 101 a 108, 112 a 122, 131, 132, 172 a 178, 230 a 232 e 244-B.",
    "Lei 12.852/2013 (Estatuto da Juventude); Lei 12.933/2013 (meia-entrada); Decreto 8.537/2015.",
    "Lei 11.340/2006 (Maria da Penha), arts. 5º, 7º, 10-A, 11, 12, 12-C, 16 a 19, 22, 24-A e 41, com as Leis 13.827/2019, 14.188/2021, "
    "14.550/2023 e 14.994/2024; Código Penal, art. 147-B.",
    "Superior Tribunal de Justiça: Súmulas 492, 500, 536, 542, 588, 589 e 600; REsp 1.977.124.",
    "Constituição Federal de 1988, arts. 226, § 8º, 227 e 228.",
    SRC_A,
]
