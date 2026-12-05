# -- coding: utf-8 --
"""Direito Administrativo · Lei 8.112/1990 (servidores públicos federais) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DA-05"

MATERIAL = material(
    "da-8112-02", "DA", TOPIC, "aprofundado",
    "Lei 8.112/1990: regime jurídico dos servidores federais", "Direito Administrativo · Servidores públicos",
    "administrativo_lei_8112_aprofundado", "Administrativo_Lei_8112_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Lei 8.112/1990",
    ["Lei 8.112/1990:", "servidores federais"],
    ["Provimento, posse, exercício, estágio e estabilidade, vacância e deslocamentos, direitos e vantagens, licenças e concessões,",
     "regime disciplinar, penalidades, prescrição, sindicância e PAD, com 20 questões no estilo Cebraspe."],
    [("01", "Provimento e investidura", "formas de provimento, posse, exercício, estágio"),
     ("02", "Vacância e deslocamentos", "remoção, redistribuição, substituição"),
     ("03", "Direitos e vantagens", "remuneração, indenizações, férias, licenças e concessões"),
     ("04", "Regime disciplinar", "deveres, proibições, acumulação e responsabilidades"),
     ("05", "Penalidades e processo", "art. 127, prescrição, sindicância, PAD e rito sumário"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 8.112/1990 (Regime jurídico dos servidores públicos civis da União) — Direito Administrativo",
    "Base: CF, arts. 37 a 41; Lei 8.112/1990 (texto em vigor); Súmula Vinculante 5; jurisprudência do STF e do STJ.", 170)

THEORY = [
    exam("Como estudar este material",
         "O policial rodoviário federal é servidor público federal regido pela Lei 8.112/1990, e o Cebraspe cobra a lei com **prazos** e **listas**: "
         "posse em **30 dias**, exercício em **15**, sindicância em **30 + 30**, PAD em **60 + 60**, prescrição de **5 anos, 2 anos e 180 dias**. Faça "
         "uma tabela com os prazos e revise-a toda semana."),

    h2("1. Provimento e investidura"),
    p("**Cargo público** é o conjunto de atribuições e responsabilidades cometidas a um servidor, criado por **lei**, com denominação própria e vencimento "
      "pago pelos cofres públicos (art. 3º). A investidura em cargo efetivo depende de **concurso público** (validade de até **2 anos**, prorrogável uma "
      "vez por igual período)."),
    tb(["Forma de provimento (art. 8º)", "O que é"], [0.24, 0.76], [
        ("**Nomeação**", "Única forma de provimento **originário**: em caráter efetivo (concurso) ou em comissão"),
        ("**Promoção**", "Ascensão dentro da mesma carreira"),
        ("**Readaptação**", "Investidura em cargo **compatível** com a **limitação física ou mental** sofrida, verificada em inspeção médica"),
        ("**Reversão**", "**Retorno do aposentado**: por invalidez, quando cessados os motivos; ou no interesse da Administração, a pedido, se a aposentadoria "
         "foi voluntária há menos de 5 anos e o servidor era estável"),
        ("**Aproveitamento**", "Retorno do servidor em **disponibilidade** a cargo de atribuições e vencimentos compatíveis"),
        ("**Reintegração**", "Reinvestidura do servidor **estável** quando **invalidada a demissão** por decisão administrativa ou judicial, com ressarcimento "
         "de todas as vantagens"),
        ("**Recondução**", "Retorno do servidor **estável** ao cargo anterior por **inabilitação em estágio probatório** de outro cargo ou por **reintegração** "
         "do anterior ocupante"),
    ]),
    bl("**Posse** (art. 13): em até **30 dias** da publicação do ato de provimento; pode ser por **procuração específica**. Sem posse no prazo, o ato de "
       "provimento é **tornado sem efeito**. Só há posse nos casos de provimento por **nomeação**.",
       "**Exercício** (art. 15): em até **15 dias** da posse. Sem exercício no prazo, o servidor é **exonerado** (de ofício).",
       "**Estágio probatório** (art. 20): o texto da lei fala em 24 meses, mas, após a EC 19/1998, prevalece o entendimento (STF e STJ) de que coincide com "
       "o prazo de **3 anos** para a **estabilidade** (CF, art. 41). Avaliam-se assiduidade, disciplina, capacidade de iniciativa, produtividade e "
       "responsabilidade.",
       "**Estabilidade**: após **3 anos** de efetivo exercício e **avaliação especial de desempenho**. O estável só perde o cargo por **sentença judicial "
       "transitada em julgado**, **processo administrativo** com ampla defesa, **avaliação periódica de desempenho** (na forma de lei complementar) ou "
       "**excesso de despesa** com pessoal (CF, art. 169).",
       "**Requisitos básicos** (art. 5º): nacionalidade brasileira, gozo dos direitos políticos, quitação eleitoral e militar, nível de escolaridade "
       "exigido, idade mínima de **18 anos** e aptidão física e mental. Até **20%** das vagas podem ser reservadas a pessoas com deficiência."),

    h2("2. Vacância e deslocamentos"),
    bl("**Vacância** (art. 33): exoneração, demissão, promoção, readaptação, aposentadoria, posse em outro cargo **inacumulável** e falecimento.",
       "**Exoneração** não é punição: a pedido ou de ofício (não satisfeitas as condições do estágio ou não entrar em exercício no prazo). **Demissão** é "
       "**penalidade**.",
       "**Remoção** (art. 36): deslocamento do servidor, a pedido ou de ofício, no âmbito do **mesmo quadro**, com ou sem mudança de sede. A pedido, "
       "**independentemente do interesse da Administração**, para acompanhar **cônjuge** servidor deslocado no interesse da Administração, por motivo de "
       "**saúde** (própria, do cônjuge ou dependente, com junta médica) ou em virtude de **processo seletivo** (concurso de remoção).",
       "**Redistribuição** (art. 37): deslocamento do **cargo** (ocupado ou vago) para outro órgão ou entidade do **mesmo Poder**, com prévia apreciação do "
       "órgão central do SIPEC.",
       "**Substituição** (art. 38): os titulares de cargos em comissão e funções de direção ou chefia têm substitutos, que recebem a retribuição pelo "
       "exercício nos afastamentos superiores a **30 dias** consecutivos."),

    h2("3. Direitos e vantagens"),
    bl("**Vencimento** é a retribuição pecuniária pelo exercício do cargo, fixada em lei; **remuneração** é o vencimento acrescido das **vantagens "
       "permanentes**. O vencimento é **irredutível** e nenhum servidor recebe remuneração **inferior ao salário mínimo**.",
       "**Indenizações** (não se incorporam): **ajuda de custo** (mudança de sede no interesse do serviço), **diárias** (afastamento eventual da sede), "
       "**transporte** (uso de meio próprio a serviço) e **auxílio-moradia**.",
       "**Gratificações e adicionais**: retribuição pelo exercício de função de direção, chefia e assessoramento; gratificação natalina; adicionais de "
       "insalubridade, periculosidade ou atividades penosas (não acumuláveis entre insalubridade e periculosidade: o servidor opta); serviço extraordinário "
       "(**50%**, até **2 horas** por jornada); adicional **noturno** (das **22 h às 5 h**, com acréscimo de **25%** e hora de 52 min 30 s); adicional de "
       "**férias** (1/3).",
       "**Férias** (art. 77): **30 dias** por ano, acumuláveis até **2 períodos** por necessidade do serviço; o primeiro período exige **12 meses** de "
       "exercício; podem ser parceladas em até **3 etapas**, a pedido; é **vedado** levar à conta de férias qualquer falta ao serviço.",
       "**Licenças** (art. 81): por motivo de **doença em pessoa da família**; por **afastamento do cônjuge**; para o **serviço militar**; para **atividade "
       "política**; para **capacitação** (até **3 meses** a cada **quinquênio**, com remuneração, não acumuláveis); para **tratar de interesses "
       "particulares** (até **3 anos** consecutivos, ao servidor efetivo que **não esteja em estágio probatório**, **sem remuneração**, a critério da "
       "Administração); para **mandato classista**.",
       "**Concessões** (art. 97): ausência sem prejuízo de **1 dia** para **doação de sangue**; **2 dias** para **alistamento** ou recadastramento eleitoral; "
       "**8 dias consecutivos** por **casamento** ou **falecimento** do cônjuge, companheiro, pais, madrasta ou padrasto, filhos, enteados, menor sob guarda "
       "ou tutela e irmãos.",
       "**Direito de petição** (arts. 104 a 115): requerimento à autoridade; pedido de **reconsideração** (não pode ser renovado) e **recurso**, em **30 dias**; "
       "prescreve em **5 anos** o direito de requerer quanto a atos de demissão, cassação ou que afetem interesse patrimonial; em **120 dias** nos demais "
       "casos."),

    h2("4. Regime disciplinar"),
    bl("**Deveres** (art. 116): zelo e dedicação; **lealdade** às instituições; observar as normas; cumprir ordens superiores, **exceto quando "
       "manifestamente ilegais**; atender com presteza; **levar ao conhecimento** da autoridade superior as irregularidades de que tiver ciência (ou de "
       "outra autoridade, se houver envolvimento da superior); guardar **sigilo**; manter conduta compatível com a moralidade; ser **assíduo e pontual**; "
       "tratar as pessoas com urbanidade; representar contra ilegalidade, omissão ou abuso de poder.",
       "**Proibições** (art. 117), entre outras: ausentar-se do serviço sem autorização; retirar documento da repartição; recusar fé a documentos públicos; "
       "opor resistência ao andamento de processo; promover **manifestação de apreço ou desapreço** no recinto; cometer a pessoa estranha atribuição que "
       "seja sua; coagir subordinados a filiarem-se a partido; manter sob sua chefia **cônjuge ou parente até o 2º grau** (nepotismo); **valer-se do cargo** "
       "para lograr proveito; participar de **gerência ou administração de sociedade privada** (pode ser **acionista, cotista ou comanditário**); atuar como "
       "**procurador** junto a repartições públicas (salvo benefícios de parentes até o 2º grau e de cônjuge); receber **propina**, comissão ou presente; "
       "praticar **usura**; proceder de forma desidiosa; utilizar pessoal ou recursos da repartição em serviços particulares.",
       "**Acumulação** (art. 118): vedada, salvo as exceções constitucionais (dois de professor; um de professor com outro técnico ou científico; dois de "
       "profissional de saúde regulamentada), com **compatibilidade de horários**.",
       "**Responsabilidades** (arts. 121 a 126): **civil, penal e administrativa**, que podem cumular-se e são **independentes**. A responsabilidade "
       "administrativa é **afastada** no caso de **absolvição criminal** que negue a **existência do fato** ou a **autoria** (art. 126); absolvição por falta "
       "de provas **não** afasta.",
       "Nenhum servidor pode ser responsabilizado civil, penal ou administrativamente por dar ciência à autoridade de informação sobre crime ou improbidade "
       "(art. 126-A)."),

    h2("5. Penalidades e processo disciplinar"),
    tb(["Penalidade (art. 127)", "Quando cabe"], [0.26, 0.74], [
        ("**Advertência**", "Por escrito: violação de proibições dos incisos I a VIII e XIX do art. 117 e inobservância de dever funcional que não justifique "
         "penalidade mais grave"),
        ("**Suspensão**", "Até **90 dias**: reincidência em faltas punidas com advertência e demais violações que não tipifiquem demissão. Recusa injustificada a "
         "inspeção médica: até **15 dias**. Pode ser convertida em **multa** de **50%** por dia de vencimento, obrigado o servidor a permanecer em serviço"),
        ("**Demissão** (art. 132)", "Crime contra a administração; **abandono de cargo** (ausência intencional por mais de **30 dias consecutivos**); "
         "**inassiduidade habitual** (falta sem causa por **60 dias interpolados** em **12 meses**); improbidade; incontinência pública e conduta escandalosa; "
         "insubordinação grave; ofensa física em serviço, salvo legítima defesa; aplicação irregular de dinheiro público; revelação de segredo; lesão aos "
         "cofres; corrupção; acumulação ilegal; violação dos incisos IX a XVI do art. 117"),
        ("**Cassação de aposentadoria ou disponibilidade**", "Inativo que praticou, na atividade, falta punível com demissão"),
        ("**Destituição de cargo em comissão** ou função comissionada", "Não ocupante de cargo efetivo que pratica falta sujeita a suspensão ou demissão"),
    ]),
    bl("**Prescrição** da ação disciplinar (art. 142): **5 anos** (demissão, cassação, destituição); **2 anos** (suspensão); **180 dias** (advertência). Conta-se "
       "da data em que o fato se tornou **conhecido**. A abertura de sindicância ou PAD **interrompe** a prescrição até a decisão final (o STJ limita a "
       "interrupção a 140 dias, prazo máximo do PAD). Se a infração também for **crime**, aplicam-se os prazos da lei penal.",
       "**Cancelamento** dos registros: advertência após **3 anos**, suspensão após **5 anos** de efetivo exercício sem nova infração, sem efeito retroativo.",
       "**Sindicância** (art. 145): prazo de **30 dias**, prorrogável por igual período. Pode resultar em **arquivamento**, **advertência** ou **suspensão de "
       "até 30 dias**, ou na **instauração de PAD**.",
       "**PAD** (arts. 148 a 182): obrigatório para **suspensão por mais de 30 dias**, demissão, cassação e destituição. Conduzido por **comissão de 3 servidores "
       "estáveis**, presidida por ocupante de cargo efetivo superior ou de mesmo nível, ou com escolaridade igual ou superior à do indiciado. Prazo de **60 "
       "dias**, prorrogável por **igual período**. Fases: **instauração** (portaria), **inquérito administrativo** (instrução, **defesa** e **relatório**) e "
       "**julgamento** (em **20 dias**).",
       "**Afastamento preventivo** (art. 147): até **60 dias**, prorrogável por igual prazo, **com remuneração**, para que o servidor não influa na apuração.",
       "**Defesa escrita**: **10 dias** (um indiciado); **20 dias** (dois ou mais, prazo comum); **15 dias** se citado por **edital**. A **Súmula Vinculante 5** "
       "afirma que a falta de defesa técnica por **advogado** no PAD **não** ofende a Constituição.",
       "**Rito sumário** (art. 133 e 140): para **acumulação ilegal**, **abandono de cargo** e **inassiduidade habitual**; prazo de **30 dias**, prorrogável por "
       "até **15**. Na acumulação, o servidor pode **optar** até o último dia da defesa, configurando-se a boa-fé e convertendo-se em exoneração do outro cargo.",
       "**Revisão** (art. 174): a qualquer tempo, a pedido ou de ofício, quando surgirem fatos novos que justifiquem a inocência ou a inadequação da pena. "
       "Da revisão **não** pode resultar **agravamento** da penalidade."),

    h2("6. Como o Cebraspe cobra"),
    bl("Posse 30 dias (sem efeito); exercício 15 dias (exoneração); estabilidade 3 anos.",
       "Reintegração (demissão anulada) x recondução (inabilitação ou reintegração do anterior).",
       "Licença para interesses particulares: estável, até 3 anos, sem remuneração; capacitação: 3 meses por quinquênio.",
       "Suspensão até 90 dias, conversível em multa de 50%; demissão: abandono (30 dias) e inassiduidade (60 dias em 12 meses).",
       "Prescrição 5 anos, 2 anos e 180 dias; sindicância 30 + 30; PAD 60 + 60; SV 5."),
]

QUIZ = quiz([
    ("C", "A nomeação é a única forma de provimento originário prevista na Lei 8.112/1990.", "As demais são derivadas."),
    ("E", "A recondução é o retorno do servidor aposentado por invalidez, quando cessados os motivos da aposentadoria.", "Isso é reversão."),
    ("C", "A reintegração é a reinvestidura do servidor estável no cargo anteriormente ocupado, quando invalidada sua demissão, com ressarcimento de "
     "todas as vantagens.", "Art. 28."),
    ("E", "A posse deverá ocorrer no prazo de 15 dias contados da publicação do ato de provimento.", "30 dias; 15 é para o exercício."),
    ("C", "Será tornado sem efeito o ato de provimento se a posse não ocorrer no prazo legal.", "Art. 13, § 6º."),
    ("E", "O servidor empossado que não entrar em exercício no prazo legal terá o ato de nomeação tornado sem efeito.", "Será exonerado (art. 15, § 2º)."),
    ("C", "A remoção é o deslocamento do servidor, a pedido ou de ofício, no âmbito do mesmo quadro, com ou sem mudança de sede.", "Art. 36."),
    ("E", "A redistribuição é o deslocamento do servidor para outro órgão de Poder diverso.", "Do cargo, no âmbito do mesmo Poder."),
    ("C", "A licença para tratar de interesses particulares pode ser concedida ao servidor efetivo que não esteja em estágio probatório, sem "
     "remuneração, pelo prazo de até 3 anos consecutivos.", "Art. 91."),
    ("E", "O servidor poderá ausentar-se do serviço por 8 dias consecutivos, sem prejuízo, para doação de sangue.", "1 dia; 8 dias: casamento ou luto."),
    ("C", "As férias podem ser acumuladas até o máximo de dois períodos, no caso de necessidade do serviço.", "Art. 77."),
    ("E", "O servidor está obrigado a cumprir quaisquer ordens superiores, inclusive as manifestamente ilegais.", "Exceto as manifestamente ilegais."),
    ("C", "É permitido ao servidor participar de sociedade privada na qualidade de acionista, cotista ou comanditário.", "Art. 117, X."),
    ("E", "A absolvição criminal por insuficiência de provas afasta a responsabilidade administrativa do servidor.", "Só a que nega o fato ou a autoria."),
    ("C", "A pena de suspensão não pode exceder 90 dias e pode ser convertida em multa de 50% por dia de vencimento.", "Art. 130."),
    ("E", "Configura abandono de cargo a ausência intencional do servidor ao serviço por mais de 15 dias consecutivos.", "Mais de 30 dias."),
    ("C", "A inassiduidade habitual corresponde à falta ao serviço, sem causa justificada, por 60 dias interpoladamente, durante o período de 12 meses.",
     "Art. 139."),
    ("E", "A ação disciplinar prescreve em 2 anos quanto às infrações puníveis com demissão.", "5 anos; 2 é para suspensão."),
    ("C", "O processo disciplinar será conduzido por comissão composta de três servidores estáveis.", "Art. 149."),
    ("E", "Segundo a Súmula Vinculante 5, a falta de defesa técnica por advogado no processo administrativo disciplinar ofende a Constituição.",
     "Não ofende."),
], 20)

SOURCES = ["CF, arts. 37 a 41 e 169; Lei 8.112/1990, arts. 3º a 182; Súmula Vinculante 5; STF e STJ (estágio probatório de 3 anos; interrupção da prescrição).",
           SRC_A]
