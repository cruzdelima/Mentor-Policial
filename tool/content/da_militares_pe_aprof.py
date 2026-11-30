# -- coding: utf-8 --
"""Direito Administrativo · Estatuto dos Militares de PE (Lei 6.783/1974) — MATERIAL APROFUNDADO.

Serve a dois tópicos exclusivos: DA do CFO PMPE 2026 e INST do CFO CBMPE 2026."""
from common import *

TOPIC = "PMPE26_TEN:estatuto-dos-policiais-militares-de-pernambuco-l"
TOPIC_BM = "CBMPE26_TEN:estatuto-dos-militares-de-pe-lei-6-783-74"

MATERIAL = material(
    "da-militares-pe-02", "DA", TOPIC, "aprofundado",
    "Estatuto dos Militares de Pernambuco (Lei 6.783/1974)", "Direito Administrativo · Legislação de Pernambuco",
    "administrativo_militares_pe_aprofundado", "Administrativo_Estatuto_Militares_PE_APROFUNDADO.pdf",
    "Legislação de PE  ·  Lei 6.783/1974",
    ["Estatuto dos Militares", "de Pernambuco"],
    ["Lei estadual 6.783/1974 até a LC 460/2021: hierarquia, deveres, direitos, prerrogativas,",
     "agregação e exclusão, com 20 questões no estilo Cebraspe."],
    [("01", "Generalidades", "situações do militar, carreira, hierarquia, disciplina e círculos"),
     ("02", "Obrigações e deveres", "valor, ética, compromisso, comando e violação dos deveres"),
     ("03", "Direitos e prerrogativas", "recursos, promoção, afastamentos, licenças e prisão"),
     ("04", "Situações especiais", "agregação, reversão, excedente, ausente, desaparecido e extraviado"),
     ("05", "Exclusão e tempo de serviço", "reserva, reforma, demissão, licenciamento e deserção"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Estatuto dos Militares de PE (Lei 6.783/1974) — CFO PMPE e CFO CBMPE",
    "Base: Lei estadual 6.783/1974, com as alterações até a LC 460/2021; Constituição Federal, arts. 14, § 8º, 42 e 142.", 120)
MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("Como estudar este material",
         "O Estatuto de 1974 foi alterado muitas vezes e hoje se chama **Estatuto dos Militares do Estado de Pernambuco** (LC 460/2021), servindo "
         "aos policiais e aos bombeiros militares. Concentre-se no que é estável e muito cobrado: **hierarquia e disciplina**, **posto x "
         "graduação**, **praças especiais**, **deveres e ética**, **Conselho de Justificação x Conselho de Disciplina**, **prerrogativas**, "
         "**agregação** e as **formas de exclusão** do serviço ativo (demissão só para **oficiais**; licenciamento só para **praças**). As "
         "regras de transição de inatividade (pós-2021) são muito detalhadas e raramente cobradas em profundidade."),

    h2("1. Generalidades"),
    bl("A Polícia Militar, **subordinada ao Governador**, é instituição **permanente**, **força auxiliar e reserva do Exército** (art. 2º; CF, art. "
       "144, § 6º).",
       "Os militares estaduais constituem uma **categoria especial de servidores públicos estaduais** (art. 3º; CF, art. 42).",
       "A **carreira** policial-militar é **privativa do pessoal da ativa**, começa com o ingresso e obedece à sequência de graus hierárquicos. "
       "Segundo o Estatuto, a carreira de **Oficial** é privativa de **brasileiro nato** (art. 5º, § 2º).",
       "O ingresso é facultado a todos os brasileiros, **sem distinção de raça ou crença religiosa**, mediante **inclusão, matrícula ou nomeação** "
       "(art. 10).",
       "O militar da **reserva remunerada** pode ser **convocado** para o serviço ativo, em caráter **transitório** e com **aceitação voluntária**, "
       "por ato do Governador (art. 6º)."),
    tb(["Situação (art. 3º)", "Quem está nela"], [0.28, 0.72], [
        ("**Ativa**", "Militares de **carreira**; incluídos voluntariamente, durante o prazo a que se obrigaram; componentes da **reserva remunerada "
         "convocados**; **alunos** de órgãos de formação"),
        ("**Reserva remunerada**", "Inatividade com remuneração do Estado, mas **ainda sujeitos a convocação**"),
        ("**Reformados**", "Inatividade com remuneração, **dispensados definitivamente** do serviço ativo"),
    ]),
    key("Hierarquia e disciplina (art. 12)",
        "São a **base institucional** da Polícia Militar; a **autoridade e a responsabilidade crescem com o grau hierárquico**. **Hierarquia** é "
        "a ordenação da autoridade em níveis diferentes, **por postos ou graduações**; dentro do mesmo posto ou graduação, **pela antiguidade**. "
        "**Disciplina** é a rigorosa observância e o acatamento integral das leis, regulamentos e normas, traduzida no perfeito cumprimento do "
        "dever. Ambas devem ser mantidas **em todas as circunstâncias da vida**, entre militares da **ativa, da reserva e reformados**."),
    tb(["Conceito", "Regra do Estatuto"], [0.3, 0.7], [
        ("**Posto**", "Grau hierárquico do **oficial**, conferido por ato do **Governador** (art. 14, § 1º)"),
        ("**Graduação**", "Grau hierárquico da **praça**, conferido por ato do **Comandante-Geral** (art. 14, § 2º)"),
        ("**Praças especiais**", "**Aspirantes a Oficial** e **Alunos-Oficiais** (art. 14, § 3º)"),
        ("Precedência das praças especiais", "O **Aspirante** é superior a **todas as demais praças**; o **Aluno-Oficial** é superior ao **Subtenente** (art. 16)"),
        ("Declaração de Aspirante", "Os Alunos-Oficiais são declarados Aspirantes pelo **Comandante-Geral** (art. 18)"),
        ("**Círculos hierárquicos**", "Âmbitos de convivência entre militares da mesma categoria, para desenvolver a **camaradagem** sem prejuízo do respeito"),
        ("**Antiguidade**", "Conta da data de assinatura do ato de promoção, nomeação, declaração ou inclusão; em igualdade de posto, o da **ativa** tem "
         "precedência sobre o da **inatividade**"),
    ]),
    bl("Escala dos oficiais: Coronel, Tenente-Coronel e Major (**oficiais superiores**), Capitão (**intermediário**), 1º e 2º Tenentes "
       "(**subalternos**). Praças: Subtenente, 1º, 2º e 3º Sargentos, Cabo e Soldado.",
       "O militar da reserva ou reformado que usar o posto ou a graduação deve **mencionar essa situação**.",
       "**Cargo** policial-militar é o que só pode ser exercido por militar **em serviço ativo**; **função** é o exercício das obrigações inerentes "
       "ao cargo. Consideram-se **vagos** também os cargos de militares **falecidos, extraviados ou desertores** (art. 21)."),

    h2("2. Obrigações e deveres"),
    bl("**Valor policial-militar** (art. 26): sentimento de servir à comunidade, mesmo com **risco da própria vida**; civismo e culto às tradições; "
       "fé na missão; **espírito de corpo**; amor à profissão; aprimoramento técnico-profissional.",
       "**Ética** (art. 27), entre outros preceitos: amar a verdade; exercer as funções com autoridade, eficiência e probidade; respeitar a "
       "**dignidade da pessoa humana**; ser justo e imparcial com subordinados; acatar as **autoridades civis**; proceder de maneira ilibada na vida "
       "pública e particular; conduzir-se, mesmo fora do serviço ou na inatividade, sem prejudicar a disciplina; **não usar o posto ou a graduação** "
       "para obter facilidades pessoais.",
       "O militar da **inatividade** deve abster-se de usar as designações hierárquicas em atividades **político-partidárias**, comerciais e "
       "industriais, entre outras.",
       "Ao militar **da ativa** é **vedado comerciar** ou participar da administração ou gerência de sociedade, **exceto como acionista ou quotista** "
       "(art. 28). Pode administrar os **próprios bens**. O Comandante-Geral pode exigir informação sobre a **origem dos bens** (art. 29).",
       "**Deveres** (art. 30): dedicação integral e fidelidade à instituição, mesmo com sacrifício da vida; **culto aos símbolos nacionais**; "
       "**probidade e lealdade**; **disciplina e respeito à hierarquia**; rigoroso cumprimento das ordens; **tratar o subordinado com dignidade e "
       "urbanidade**.",
       "Todo militar presta **compromisso de honra**, solene, na presença de tropa (arts. 31 e 32); há compromissos próprios do **Aspirante** e do "
       "oficial promovido ao primeiro posto."),
    tb(["Comando e subordinação", "Regra"], [0.3, 0.7], [
        ("**Comando**", "Soma de **autoridade, deveres e responsabilidades** de quem conduz homens ou dirige uma organização; é **vinculado ao grau "
         "hierárquico** e constitui **prerrogativa impessoal** (art. 33)"),
        ("**Subordinação**", "**Não afeta a dignidade pessoal**; decorre exclusivamente da estrutura hierarquizada (art. 34)"),
        ("Oficiais", "Preparados para o **comando, a chefia e a direção**"),
        ("Subtenentes e sargentos", "**Auxiliam e complementam** as atividades dos oficiais; podem atuar no policiamento ostensivo"),
        ("Cabos e soldados", "São essencialmente os **elementos de execução** (art. 37)"),
        ("Responsabilidade", "O militar responde **integralmente** pelas decisões, ordens e atos que praticar (art. 39)"),
    ]),
    key("Violação das obrigações (arts. 40 a 48)",
        "A violação dos deveres constitui **crime** ou **transgressão disciplinar**. A violação da ética é **tanto mais grave quanto mais elevado o "
        "grau hierárquico** de quem a comete. No **concurso de crime militar e transgressão**, aplica-se **somente a pena do crime**. O militar que se "
        "tornar incompatível com o cargo pode ser **afastado** pelo Governador, pelo Comandante-Geral ou pelos comandantes, ficando privado de "
        "qualquer função até a solução do caso. São **proibidas manifestações coletivas** sobre atos de superiores ou de caráter reivindicatório. "
        "O **Regulamento Disciplinar** especifica as transgressões, e as penas de **detenção ou prisão** disciplinar **não podem ultrapassar 30 "
        "dias**. Nos crimes militares, aplica-se o **Código Penal Militar**, e o Estatuto atribui ao **Tribunal de Justiça de PE** a competência para "
        "julgar os militares."),
    tb(["Conselho de Justificação (art. 47)", "Conselho de Disciplina (art. 48)"], [0.5, 0.5], [
        ("Para o **oficial** presumivelmente incapaz de permanecer na ativa", "Para o **Aspirante** e as **praças com estabilidade** assegurada"),
        ("Afastamento das funções **automático ou a critério** do Comandante-Geral", "Afastamento das atividades **obrigatório**"),
        ("Julgamento pelo **Tribunal de Justiça de PE**", "Julgamento em **última instância** pelo **Comandante-Geral**"),
        ("Alcança também oficiais da **reserva e reformados**", "Alcança também praças da **reserva e reformadas**"),
    ]),

    h2("3. Direitos e prerrogativas"),
    bl("**Direitos** (art. 49): **garantia da patente**, quando oficial; e, nas condições da lei, a **estabilidade da praça com 10 anos** de efetivo "
       "serviço, o uso das designações hierárquicas, a remuneração, a **promoção**, a transferência para a reserva a pedido, férias e licenças, "
       "a demissão e o licenciamento voluntários e o **porte de arma**.",
       "O militar que se julgar prejudicado por ato de superior pode recorrer ou pedir **reconsideração**, apresentar **queixa** ou **representação** "
       "(art. 50). O direito de recorrer prescreve em **15 dias corridos** nos atos de **quota compulsória** ou **Quadro de Acesso** e em **120 dias "
       "corridos** nos demais casos. Reconsideração, queixa e representação **não podem ser coletivas**. O militar da ativa que for ao **Judiciário** "
       "deve **comunicar antecipadamente** ao superior.",
       "O **soldo** é **irredutível** e **não está sujeito a penhora, sequestro ou arresto**, salvo casos legais (art. 54). É proibido **acumular "
       "remuneração de inatividade**, com exceções (mandato eletivo, magistério, cargo em comissão).",
       "**Promoção**: acesso **seletivo, gradual e sucessivo**, pelos critérios de **antiguidade e merecimento**; excepcionalmente, em **ressarcimento "
       "de preterição**, por **bravura** (independe de vaga) e **post mortem** (art. 59)."),
    tb(["Afastamento ou licença", "Regra"], [0.32, 0.68], [
        ("**Férias**", "Anuais e **obrigatórias**; só são interrompidas por segurança nacional, ordem pública, extrema necessidade ou passagem à "
         "inatividade. Não gozadas por esses motivos, contam **em dobro** na passagem para a inatividade"),
        ("**Núpcias** e **luto**", "**8 dias** cada"),
        ("**Instalação**", "**Até 10 dias**"),
        ("**Trânsito**", "**Até 30 dias**"),
        ("**Licença especial**", "**6 meses** por **decênio** de efetivo serviço; pode ser parcelada em 2 ou 3 meses por ano civil; **não interrompe** a "
         "contagem do tempo de serviço"),
        ("**Licença para interesse particular**", "Para quem tem **mais de 10 anos** de efetivo serviço; **sem remuneração** e **sem contagem** de tempo; "
         "concedida pelo **Secretário de Defesa Social**, ouvido o Comandante-Geral"),
        ("Outras licenças", "Para tratamento de saúde **de pessoa da família** e de saúde **própria**"),
    ]),
    key("Prerrogativas (arts. 68 a 70)",
        "Uso de títulos, **uniformes**, distintivos e insígnias; honras e sinais de respeito; cumprimento de **pena de prisão ou detenção somente em "
        "organização militar** cujo comandante tenha **precedência hierárquica** sobre o preso; **foro especial** nos crimes militares. Por "
        "**autoridade policial**, o militar só pode ser preso em **flagrante delito**, e deve ser **entregue imediatamente** à autoridade militar mais "
        "próxima, ficando na delegacia só o tempo da lavratura do auto. Os militares da ativa em funções militares são **dispensados do júri** e do "
        "**serviço na Justiça Eleitoral**."),
    bl("Os **uniformes** são privativos dos militares; é proibido usá-los em manifestações **político-partidárias**, no estrangeiro sem relação com "
       "a missão e, na **inatividade**, salvo em solenidades militares e cerimônias autorizadas.",
       "**Sistema de Proteção Social (LC 460/2021)**: assegura remuneração, inatividade e **pensão militar** dos militares da **PMPE e do CBMPE**. "
       "Tem caráter **contributivo** e filiação **obrigatória**; ativos, inativos e pensionistas contribuem com **10,5%**; a gestão da inatividade e "
       "das pensões cabe à **FUNAPE**. Princípios de destaque: **integralidade** e **paridade**."),
    trap("Pegadinha: militar candidato",
         "O Estatuto fala em **5 anos** de serviço para distinguir o militar que é excluído do que é agregado ao se candidatar. Prevalece, porém, a "
         "**Constituição** (art. 14, § 8º, c/c art. 42, § 1º): com **menos de 10 anos**, o militar **afasta-se** da atividade; com **mais de 10**, é "
         "**agregado** e, se eleito, passa à **inatividade** no ato da diplomação."),

    h2("4. Situações especiais"),
    key("Agregação (arts. 75 a 77)",
        "É a situação do militar da ativa que **deixa de ocupar vaga** e permanece **sem número** na escala hierárquica; a agregação **não abre vaga**, "
        "nem para promoção. Ocorre, entre outros casos, quando o militar é nomeado para cargo considerado militar fora dos quadros, **aguarda reserva "
        "de ofício**, é julgado **incapaz temporariamente** após **1 ano** de tratamento, ultrapassa **1 ano** de licença para saúde própria, **6 "
        "meses** de licença para interesse particular ou para saúde de familiar, é considerado **extraviado**, é **condenado** a pena restritiva de "
        "liberdade **superior a 6 meses**, passa à disposição de **outro órgão** para função civil, assume **cargo civil temporário** ou se candidata "
        "a **cargo eletivo**. Fica **adido** à organização designada, com a abreviatura **Ag**, e só concorre à promoção por **antiguidade**. A "
        "agregação se faz por ato do **Governador** ou da autoridade delegada."),
    tb(["Situação", "Conceito"], [0.26, 0.74], [
        ("**Reversão**", "Retorno do **agregado** ao quadro, tão logo cesse o motivo da agregação (art. 78)"),
        ("**Excedente**", "Situação **transitória e automática** de quem, por exemplo, foi promovido por **bravura sem vaga** ou ultrapassa o efetivo por "
         "ressarcimento de preterição; ocupa a primeira vaga que surgir (abreviatura **Excd**) e é considerado em efetivo serviço"),
        ("**Ausente**", "Quem, por **mais de 24 horas consecutivas**, falta à sua organização sem comunicar motivo ou se ausenta sem licença"),
        ("**Desertor**", "Definido pela **legislação penal militar**"),
        ("**Desaparecido**", "Militar da ativa com paradeiro ignorado por **mais de 8 dias**, em serviço, viagem, operação ou calamidade, **sem indício "
         "de deserção**"),
        ("**Extraviado**", "Desaparecido por **mais de 30 dias**"),
    ]),

    h2("5. Exclusão do serviço ativo e tempo de serviço"),
    bl("O desligamento ou a **exclusão do serviço ativo** decorre de (art. 85): **reserva remunerada**, **reforma**, **demissão**, **perda do posto e "
       "da patente**, **licenciamento**, **exclusão a bem da disciplina**, **deserção**, **falecimento** e **extravio**.",
       "A ida para a reserva ou a reforma **não isenta** o militar de indenizar prejuízos à Fazenda ou a terceiros.",
       "**Reserva remunerada**: **a pedido** ou **de ofício**. Para quem ingressou a partir de **2022**, a reserva a pedido com proventos integrais "
       "exige **35 anos de serviço**, sendo **30 de atividade militar**. Não se concede a pedido a quem responde a **inquérito ou processo** ou "
       "cumpre **pena**.",
       "**Reforma**: sempre **de ofício**; o reformado fica **definitivamente dispensado** do serviço ativo. O militar com **incapacidade definitiva** "
       "para a atividade-fim decorrente de deficiência pode ser **readaptado** em atividade administrativa; a reforma ocorre quando a readaptação "
       "não for possível."),
    tb(["Forma de exclusão", "Quem e como"], [0.3, 0.7], [
        ("**Demissão**", "**Só oficiais**, a pedido ou de ofício. A pedido, **sem indenização** com **mais de 5 anos** de oficialato e **com indenização** "
         "das despesas de formação com menos de 5"),
        ("**Perda do posto e da patente**", "Oficial declarado **indigno ou incompatível** com o oficialato pelo **Tribunal de Justiça de PE**; hipóteses: "
         "condenação a pena restritiva de liberdade **superior a 2 anos**, culpa em **Conselho de Justificação**, perda da **nacionalidade**. Resulta "
         "em demissão de ofício **sem remuneração**"),
        ("**Licenciamento**", "**Só praças**, a pedido ou de ofício (conclusão de tempo, conveniência do serviço ou a bem da disciplina)"),
        ("**Exclusão a bem da disciplina**", "Praças: sem estabilidade, se condenadas a pena **superior a 2 anos**; Aspirantes e praças estáveis, também se "
         "culpadas em **Conselho de Disciplina**. Ato do **Comandante-Geral**; acarreta **perda do grau hierárquico**"),
        ("**Deserção**", "Oficial é **demitido** e praça estável é **excluída** após **1 ano de agregação**, sem captura ou apresentação; a praça **sem "
         "estabilidade** é excluída **automaticamente**"),
        ("**Extravio**", "Desligamento **6 meses** após a agregação; em naufrágio, catástrofe ou calamidade, equipara-se a **falecimento**"),
    ]),
    bl("O oficial empossado em **cargo público permanente** estranho à carreira (que não seja de magistério) é **demitido de ofício** e vai para a "
       "**reserva**; a praça, no mesmo caso, é **licenciada de ofício**.",
       "**Tempo de efetivo serviço** é contado **dia a dia**, da inclusão ao desligamento; **anos de serviço** somam a ele acréscimos, como tempo de "
       "serviço público anterior e **licença especial não gozada, contada em dobro**.",
       "**Não se computa**, para efeito algum, o tempo de **licença para interesse particular**, o passado como **desertor**, o de cumprimento de "
       "**pena de suspensão** e o de **pena restritiva de liberdade** sem suspensão condicional.",
       "**Recompensas**: prêmios de honra ao mérito, condecorações, elogios e **dispensa do serviço**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Base institucional**: hierarquia e disciplina; autoridade e responsabilidade **crescem** com o grau.",
       "**Posto** (oficial) pelo **Governador**; **graduação** (praça) pelo **Comandante-Geral**; Aspirante e Aluno-Oficial são **praças especiais**.",
       "**Concurso** de crime militar e transgressão: só a pena do **crime**; prisão disciplinar até **30 dias**.",
       "**Justificação** (oficial, TJPE) x **Disciplina** (Aspirante e praça estável, Comandante-Geral).",
       "**Prerrogativa**: preso por autoridade policial só em **flagrante**, entregue de imediato à autoridade militar.",
       "**Agregação** não abre vaga; **ausente** após 24 h; desaparecido após **8 dias**; extraviado após **30 dias**.",
       "**Demissão**: só oficiais; **licenciamento**: só praças."),
]

QUIZ = quiz([
    ("C", "A hierarquia e a disciplina são a base institucional da Polícia Militar, e a autoridade e a responsabilidade crescem com o grau hierárquico.",
     "Art. 12."),
    ("E", "Dentro de um mesmo posto ou graduação, a hierarquia é definida pela idade do militar.",
     "Dentro do mesmo posto ou graduação, pela antiguidade no posto ou na graduação (art. 12, § 1º)."),
    ("C", "A disciplina e o respeito à hierarquia devem ser mantidos entre militares da ativa, da reserva remunerada e reformados.",
     "Art. 12, § 3º."),
    ("E", "O posto é o grau hierárquico da praça, conferido por ato do Comandante-Geral.",
     "Posto é do oficial, por ato do Governador; graduação é da praça, por ato do Comandante-Geral (art. 14)."),
    ("C", "Os Aspirantes a Oficial e os Alunos-Oficiais são denominados praças especiais.",
     "Art. 14, § 3º."),
    ("E", "O Aluno-Oficial é hierarquicamente inferior ao Subtenente.",
     "É superior ao Subtenente; o Aspirante é superior a todas as demais praças (art. 16)."),
    ("C", "Ao militar da ativa é vedado comerciar, mas ele pode participar de sociedade como acionista ou quotista.",
     "Art. 28."),
    ("E", "A violação dos preceitos da ética é tanto menos grave quanto mais elevado for o grau hierárquico de quem a cometer.",
     "É tanto mais grave quanto mais elevado o grau (art. 40, § 1º)."),
    ("C", "No concurso de crime militar e transgressão disciplinar, aplica-se somente a pena relativa ao crime.",
     "Art. 40, § 2º."),
    ("E", "As penas disciplinares de detenção ou prisão podem chegar a sessenta dias, conforme o Regulamento Disciplinar.",
     "Não podem ultrapassar trinta dias (art. 46, § 1º)."),
    ("C", "O oficial presumivelmente incapaz de permanecer na ativa será submetido a Conselho de Justificação, cujos processos são julgados pelo Tribunal de Justiça de Pernambuco.",
     "Art. 47."),
    ("E", "Compete ao Tribunal de Justiça julgar, em última instância, os processos oriundos dos Conselhos de Disciplina.",
     "Compete ao Comandante-Geral (art. 48, § 2º)."),
    ("C", "O pedido de reconsideração, a queixa e a representação não podem ser feitos coletivamente.",
     "Art. 50, § 2º."),
    ("E", "O militar pode ser preso por autoridade policial civil em qualquer hipótese, devendo ser apresentado à autoridade militar em até 24 horas.",
     "Só em flagrante delito, e deve ser entregue imediatamente à autoridade militar mais próxima (art. 69)."),
    ("C", "A promoção por bravura é efetivada independentemente da existência de vaga.",
     "Art. 59, § 3º; o militar fica como excedente até surgir a vaga."),
    ("E", "A agregação abre vaga no quadro, permitindo a promoção de outro militar.",
     "A agregação não abre vaga, inclusive para efeito de promoção (art. 75)."),
    ("C", "É considerado ausente o militar que, por mais de vinte e quatro horas consecutivas, deixar de comparecer à sua organização sem comunicar o motivo.",
     "Art. 81."),
    ("E", "O militar desaparecido por mais de oito dias é oficialmente considerado extraviado.",
     "Desaparecido é o de paradeiro ignorado por mais de oito dias; extraviado, o desaparecido por mais de trinta dias (arts. 83 e 84)."),
    ("C", "A demissão é aplicada exclusivamente aos oficiais, enquanto o licenciamento se aplica somente às praças.",
     "Arts. 103 e 109."),
    ("E", "O tempo passado em licença para tratar de interesse particular é computado como tempo de efetivo serviço.",
     "Não é computável para efeito algum (art. 122, § 3º)."),
], 20)

SOURCES = [
    "Lei estadual 6.783/1974 (PE), arts. 1º a 59, 61 a 74-AD, 75 a 132, com as alterações até a LC 460/2021.",
    "Constituição Federal de 1988, arts. 14, § 8º, 42 e 144, § 6º.",
    SRC_A,
]
