# -- coding: utf-8 --
"""Legislação Institucional · Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023) — MATERIAL APROFUNDADO.

Atende ao tópico de catálogo INST-02 (CFO CBMPE) e ao tópico exclusivo de Direitos Humanos do CFO PMPE."""
from common import *

TOPIC = "INST-02"
TOPIC_PM = "PMPE26_TEN:lei-organica-nacional-das-pms-e-cbms-lei-14-751"

MATERIAL = material(
    "inst-lei-organica-02", "INST", TOPIC, "aprofundado",
    "Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023)", "Legislação Institucional · Polícias e Bombeiros Militares",
    "institucional_lei_organica_aprofundado", "Institucional_Lei_Organica_PM_BM_APROFUNDADO.pdf",
    "Legislação Institucional  ·  Lei 14.751/2023",
    ["Lei Orgânica Nacional", "das PMs e dos CBMs"],
    ["Lei 14.751/2023, com os vetos derrubados em 2024: princípios, competências,",
     "ingresso, quadros e garantias, com 20 questões no estilo Cebraspe."],
    [("01", "Natureza e princípios", "instituições militares, subordinação, princípios e diretrizes"),
     ("02", "Competências", "o que cabe às polícias militares e aos corpos de bombeiros"),
     ("03", "Organização e comando", "estrutura básica, Comandante-Geral e corregedoria"),
     ("04", "Pessoal", "hierarquia, ingresso, quadros, ensino e promoção"),
     ("05", "Garantias e vedações", "direitos, prisão, candidatura, convocação e datas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023) — CFO CBMPE e CFO PMPE",
    "Base: Lei 14.751/2023, com as partes vetadas promulgadas em 13/6/2024; Constituição Federal, arts. 22, XXI, 42 e 144.", 100)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "A Lei 14.751/2023 é a **Lei Orgânica Nacional** das polícias militares e dos corpos de bombeiros militares, editada pela União com base "
         "no art. 22, XXI, da Constituição (**normas gerais**). Ela substituiu a maior parte do **Decreto-Lei 667/1969**. Foi sancionada com "
         "**vetos**, e parte deles foi **derrubada** pelo Congresso (promulgação em 13/6/2024). A banca cobra a **letra da lei**: natureza, "
         "**princípios**, **competências**, requisitos de **ingresso**, **quadros**, **garantias** e as regras do **Comandante-Geral**."),

    h2("1. Natureza, subordinação e princípios"),
    bl("As PMs e os CBMs dos Estados, do DF e dos Territórios são instituições **militares, permanentes, exclusivas e típicas de Estado**, "
       "essenciais à **Justiça Militar**, **forças auxiliares e reserva do Exército**, organizadas com base na **hierarquia e na disciplina** "
       "(art. 2º).",
       "Às **PMs** cabe, para proteção dos direitos fundamentais, a **preservação da ordem pública**, a **polícia ostensiva** e a **polícia "
       "judiciária militar**. Aos **CBMs** cabem a **defesa civil**, a prevenção e o combate a incêndio, as ações de **busca, salvamento e "
       "resgate**, a **perícia administrativa de incêndio e explosão** e a polícia judiciária militar.",
       "São também **indispensáveis à ordem pública**, **vinculadas ao sistema estadual de segurança pública** e integrantes do **Susp**, da "
       "**Defesa Nacional**, do **Sinpdec** e do **Sisnama**.",
       "São **subordinadas aos Governadores** (art. 7º). A lei de organização de cada corporação é de **iniciativa privativa do Governador**."),
    tb(["Princípios básicos (art. 3º)", ""], [0.5, 0.5], [
        ("I – **Hierarquia**", "VII – **Moralidade**"),
        ("II – **Disciplina**", "VIII – **Eficiência**"),
        ("III – **Proteção, promoção e respeito aos direitos humanos**", "IX – **Efetividade**"),
        ("IV – **Legalidade**", "X – **Razoabilidade e proporcionalidade**"),
        ("V – **Impessoalidade**", "XI – **Universalidade** na prestação do serviço"),
        ("VI – **Publicidade**, com transparência e prestação de contas", "XII – **Participação e interação comunitária**"),
    ]),
    bl("Entre as **diretrizes** (art. 4º): atendimento **permanente** ao cidadão; planejamento estratégico e sistêmico; **integração** com a "
       "comunidade e demais órgãos; distribuição do efetivo **proporcional à população**; **uso racional da força** e uso progressivo dos meios; "
       "capacitação continuada; base de dados **unificada** por Estado; programas **baseados em evidências**; **livre convencimento técnico-jurídico** "
       "do oficial na polícia judiciária militar; e edição de **atos normativos** no âmbito de suas atribuições."),

    h2("2. Competências"),
    tb(["Polícias militares (art. 5º)", "Corpos de bombeiros militares (art. 6º)"], [0.5, 0.5], [
        ("Planejar, coordenar, dirigir e executar a **preservação da ordem pública**, a **polícia ostensiva** e a **polícia judiciária militar**",
         "Planejar e executar **prevenção e extinção de incêndio**, **perícia administrativa** de incêndio, **busca, salvamento e resgate** e "
         "atendimento de emergências"),
        ("Prevenir e reprimir **crimes militares** e cumprir mandados em investigações militares", "Editar normas de **segurança contra incêndio**; "
         "**fiscalizar e licenciar** edificações e locais de eventos"),
        ("**Policiamento rodoviário e de trânsito** e fiscalização delegada de trânsito", "Fiscalizar o transporte de **produtos perigosos**; pareceres "
         "sobre desastres e riscos estruturais"),
        ("**Polícia ambiental**: lavrar autos de infração, aplicar sanções e fazer educação ambiental", "Atuar na **defesa civil** estadual e nacional; "
         "prevenção de **incêndios florestais**"),
        ("Inteligência, correição, **recrutamento e formação** em sistema de ensino próprio", "Credenciar e fiscalizar **empresas e brigadas** de "
         "segurança contra incêndio"),
        ("**Custódia** de militares presos; **polícia comunitária**", "Custódia de militares presos; educação preventiva"),
    ]),
    bl("Os integrantes das PMs são autoridades de polícia **administrativa, ostensiva, de preservação da ordem pública e judiciária militar**; os dos "
       "CBMs, de polícia **administrativa e judiciária militar**.",
       "As funções constitucionais de cada corporação só podem ser exercidas por **seus militares**, salvo convênios autorizados em lei.",
       "A **perícia administrativa** do CBM é feita depois da **liberação do local** pela perícia criminal, salvo se esta não puder comparecer.",
       "Nos Estados em que o corpo de bombeiros integra a polícia militar, as competências do CBM são exercidas pelo **CBM orgânico** da PM."),

    h2("3. Organização e Comandante-Geral"),
    tb(["Estrutura básica preferencial (art. 10)", "Função"], [0.32, 0.68], [
        ("**Direção**", "Direção-geral e direção setorial (inteligência, pessoal, saúde, ensino, pesquisa, logística, orçamento)"),
        ("**Assessoramento**", "Assessoria técnica e pareceres"),
        ("**Apoio**", "Funções administrativas"),
        ("**Execução**", "Atividades-fim operacionais; podem existir órgãos **especializados** com atuação em todo o Estado"),
        ("**Correição**", "A **corregedoria**: disciplina, infrações penais e acompanhamento de medidas judiciais contra integrantes"),
    ]),
    key("Comandante-Geral",
        "As corporações são comandadas por **oficial da ativa do último posto** do **Quadro de Oficiais de Estado-Maior (QOEM)**, nomeado por "
        "**ato do Governador**, que deve ter o **Curso de Comando e Estado-Maior**. Pode permanecer, a critério do Governador, durante o mandato "
        "de quem o nomeou. Deve apresentar **plano de comando** em até **60 dias** da posse, com metas, indicadores e participação da comunidade, "
        "e publicar **relatório anual** (denúncias e sanções, ocorrências, letalidade e vitimização, orçamento). O **coronel** nomeado Comandante-"
        "Geral tem **precedência e honras de general de brigada** enquanto no cargo (dispositivo vetado e **mantido** pelo Congresso)."),

    h2("4. Pessoal: hierarquia, ingresso e quadros"),
    tb(["Círculo (art. 12)", "Postos e graduações"], [0.3, 0.7], [
        ("Oficiais superiores", "Coronel, tenente-coronel e major"),
        ("Oficial intermediário", "Capitão"),
        ("Oficiais subalternos", "Primeiro-tenente e segundo-tenente"),
        ("Praças especiais", "**Aspirante a oficial**, **cadete** e **aluno-oficial**"),
        ("Praças", "Subtenente, 1º, 2º e 3º sargentos, **aluno-sargento**, cabo, soldado e **aluno-soldado**"),
    ]),
    tb(["Requisitos de ingresso (art. 13)", ""], [0.5, 0.5], [
        ("Ser **brasileiro**", "Aprovação em **concurso público** de provas ou de provas e títulos"),
        ("Quitação com obrigações **militares e eleitorais**", "**Idoneidade moral** e procedimento social apurados em investigação"),
        ("Gozo dos **direitos políticos**", "Aptidão **física e psicológica**"),
        ("Sem antecedentes penais dolosos **incompatíveis**", "Exame de **saúde** e **toxicológico** de larga janela de detecção"),
        ("**Nível superior** comprovado na admissão, incorporação ou formatura", "Sem **tatuagem visível** de conteúdo discriminatório, violento, "
         "obsceno, ligado a drogas ilícitas ou a terrorismo"),
    ]),
    bl("A exigência de **nível superior** deve ser implantada em até **6 anos** (art. 39). Idade, altura e outros requisitos ficam para a **lei do "
       "ente federado**.",
       "A progressão é **seletiva, gradual e sucessiva**, por **antiguidade e merecimento** (este com critérios objetivos); admitem-se promoções por "
       "**bravura**, **post mortem**, na transferência para a inatividade e em **ressarcimento de preterição** (art. 14)."),
    tb(["Quadro (art. 15)", "Características"], [0.22, 0.78], [
        ("**QOEM**", "Oficiais de Estado-Maior (comando e direção superior); exige **bacharelado em Direito** nas PMs (nos CBMs, a lei do ente pode "
         "admitir outra graduação) e **curso de formação de oficiais**; **sem limite de idade** para o concurso (veto derrubado)"),
        ("**QOE**", "Oficiais especialistas, oriundos das praças; promoção **até tenente-coronel**"),
        ("**QOS**", "Oficiais de **saúde**"),
        ("**QORR / QPRR**", "Oficiais e praças da **reserva e reformados**"),
        ("**QP**", "Praças com nível superior ou curso de formação reconhecido como superior; progressão **até subtenente**"),
    ]),
    nt("O **tempo de atividade militar** e os cursos na instituição contam como **título** nos concursos e processos internos. Podem ser criados "
       "quadros **temporários** (QOT e QPT). O ensino é feito em **instituição militar** própria; CFO, CAO e **CCEM** são cursos exigidos para a "
       "promoção de oficiais."),

    h2("5. Garantias, vedações e outras regras"),
    bl("**Garantias** (art. 18), entre outras: uso de títulos, **uniformes** e insígnias; **identidade militar com livre porte de arma** e fé "
       "pública em todo o país; prisão provisória ou cumprimento de pena em **unidade prisional militar** ou especial; **assistência jurídica** "
       "por fato ligado à função; assistência **médica, psicológica e social**; perda do posto e da patente **só por julgamento** de "
       "indignidade ou incompatibilidade; julgamento dos crimes militares pela **Justiça Militar**; permanência mínima de **1 ano** na unidade; "
       "**estabilidade após 3 anos** de efetivo serviço; **equipamentos de proteção individual**; **regime disciplinar** por código de ética, "
       "com **devido processo legal**; e **seguro** ou indenização por vitimização em serviço (veto derrubado).",
       "O militar só é **preso** por ordem escrita de **autoridade judiciária** ou em **flagrante**, com comunicação imediata ao comando.",
       "**Vedações** (art. 19): participar de **gerência** de sociedade comercial (permitido como cotista, acionista ou comanditário) e divulgar "
       "**imagem de custodiado** sem autorização judicial.",
       "**Militar candidato** (art. 22): com **menos de 10 anos** de serviço, é **afastado**; com **mais de 10**, é **agregado** e, se eleito, passa "
       "à **reserva remunerada** na diplomação.",
       "A **União** pode **convocar** ou **mobilizar** as corporações em intervenção federal, estado de defesa ou de sítio e em caso de guerra "
       "(arts. 24 e 25). A **IGPM/BM**, do Comando do Exército, controla a condição de força auxiliar (art. 28).",
       "Atuação **ostensiva e identificada** por uniforme, armamento e viatura, ressalvadas as atividades sigilosas (art. 33).",
       "Denominações exclusivas (“brigada militar”, “corpo de bombeiros” etc.) e **datas nacionais**: **21 de abril** (PMs) e **2 de "
       "julho** (CBMs) (art. 35).",
       "Criam-se os **Conselhos Nacionais de Comandantes-Gerais** (CNCGPM e CNCGBM), compostos pelos comandantes-gerais (art. 37).",
       "A lei revogou a maior parte do **Decreto-Lei 667/1969** (art. 43) e entrou em vigor na **data da publicação**."),
    trap("Pegadinha: o que foi vetado",
         "Foram **vetados** e **não restabelecidos**, entre outros, as **ouvidorias** e a **cota feminina** nos concursos. Já a **ausência de "
         "limite de idade** no concurso do QOEM, o **seguro** por vitimização e as **honras de general** do Comandante-Geral foram vetados e "
         "**restabelecidos** pelo Congresso."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Natureza**: militares, permanentes, exclusivas e típicas de Estado; forças auxiliares e reserva do Exército; **subordinadas aos "
       "Governadores**.",
       "**Princípios**: doze, a começar por **hierarquia e disciplina** e com os **direitos humanos** expressos.",
       "**Ingresso**: brasileiro, concurso, **nível superior** e **toxicológico**; idade e altura ficam para a lei local.",
       "**QOEM**: bacharel em **Direito** nas PMs; Comandante-Geral do **QOEM**, último posto, com **CCEM**.",
       "**Garantias**: porte de arma, prisão só por ordem judicial ou flagrante, **estabilidade em 3 anos**.",
       "**Candidato**: menos de 10 anos, afastado; mais de 10, agregado."),
]

QUIZ = quiz([
    ("C", "As polícias militares e os corpos de bombeiros militares são instituições militares permanentes, exclusivas e típicas de Estado, forças auxiliares e reserva do Exército.",
     "Art. 2º."),
    ("E", "Segundo a Lei 14.751/2023, as polícias militares subordinam-se diretamente ao Ministério da Justiça e Segurança Pública.",
     "Subordinam-se aos Governadores (art. 7º)."),
    ("C", "A proteção, a promoção e o respeito aos direitos humanos constam expressamente entre os princípios básicos das PMs e dos CBMs.",
     "Art. 3º, III."),
    ("E", "A eficiência não figura entre os princípios básicos da Lei Orgânica Nacional.",
     "Figura no art. 3º, ao lado de legalidade, impessoalidade, publicidade e moralidade."),
    ("C", "Às polícias militares compete a polícia judiciária militar, além da preservação da ordem pública e da polícia ostensiva.",
     "Arts. 2º, § 1º, e 5º."),
    ("E", "A perícia administrativa de incêndio pelo CBM deve ser realizada antes da perícia criminal, para preservar os vestígios.",
     "É realizada após a liberação do local pela perícia criminal, salvo se esta não puder comparecer (art. 6º, § 5º)."),
    ("C", "A corregedoria integra a estrutura básica preferencial das corporações, como órgão de correição.",
     "Art. 10, V."),
    ("E", "O Comandante-Geral pode ser escolhido entre oficiais da reserva remunerada de qualquer quadro.",
     "Deve ser oficial da ativa do último posto do QOEM (art. 2º e art. 29)."),
    ("C", "O Comandante-Geral deve apresentar plano de comando em até sessenta dias da posse.",
     "Art. 29, § 2º."),
    ("E", "Cadete e aluno-oficial são graduações do círculo das praças comuns.",
     "São praças especiais, ao lado do aspirante a oficial (art. 12)."),
    ("C", "Entre os requisitos de ingresso estão a aprovação em exame toxicológico de larga janela de detecção e a escolaridade de nível superior.",
     "Art. 13, VIII e IX."),
    ("E", "A Lei 14.751/2023 fixa a idade máxima de 30 anos para ingresso nas corporações.",
     "A lei nacional não fixa idade; o tema fica com a lei do ente federado. Para o QOEM, há regra de ausência de limite de idade (art. 15, § 2º)."),
    ("C", "O ingresso no Quadro de Oficiais de Estado-Maior das polícias militares exige bacharelado em Direito.",
     "Art. 15, I."),
    ("E", "O Quadro de Oficiais Especialistas, formado por oficiais oriundos das praças, permite promoção até coronel.",
     "Até tenente-coronel (art. 15, II)."),
    ("C", "A progressão hierárquica é seletiva, gradual e sucessiva, admitindo-se promoção por bravura e post mortem.",
     "Art. 14."),
    ("E", "A Lei Orgânica assegura ao militar estadual estabilidade após dois anos de efetivo serviço.",
     "Após três anos (art. 18)."),
    ("C", "O militar estadual somente será preso por ordem escrita da autoridade judiciária competente ou em flagrante delito.",
     "Art. 18, parágrafo único."),
    ("E", "O militar estadual da ativa pode participar da gerência de sociedade comercial, desde que fora do horário de serviço.",
     "É vedada a gerência; admite-se apenas a participação como cotista, acionista ou comanditário (art. 19)."),
    ("C", "O militar candidato com mais de dez anos de serviço será agregado e, se eleito, passará à reserva remunerada no ato da diplomação.",
     "Art. 22, II."),
    ("E", "A data nacional dos corpos de bombeiros militares é 21 de abril.",
     "21 de abril é a das polícias militares; a dos CBMs é 2 de julho (art. 35)."),
], 20)

SOURCES = [
    "Lei 14.751/2023, Lei Orgânica Nacional das Polícias Militares e dos Corpos de Bombeiros Militares, e promulgação das partes vetadas (DOU de 13/6/2024).",
    "Constituição Federal, arts. 14, § 8º, 22, XXI, 42 e 144, §§ 5º e 6º.",
    SRC_A,
]
