# -- coding: utf-8 --
"""Legislação Institucional · Organização Básica do CBMPE (Lei 15.187/2013) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:organizacao-basica-do-cbmpe-lei-15-187-13"

MATERIAL = material(
    "inst-organizacao-cbmpe-02", "INST", TOPIC, "aprofundado",
    "Organização Básica do CBMPE (Lei 15.187/2013)", "Legislação Institucional · CBMPE",
    "institucional_organizacao_cbmpe_aprofundado", "Institucional_Organizacao_CBMPE_APROFUNDADO.pdf",
    "Legislação Institucional  ·  Lei 15.187/2013",
    ["Organização Básica", "do CBMPE"],
    ["Lei estadual 15.187/2013: competências, órgãos de direção, apoio e execução, atribuições,",
     "pessoal e substituições, com 20 questões no estilo Cebraspe."],
    [("01", "Generalidades", "natureza do CBMPE, competências do art. 2º e vinculação"),
     ("02", "Órgãos de direção", "Comando Geral, diretorias setoriais e comandos operacionais"),
     ("03", "Órgãos de apoio", "apoio ao Comando Geral, ao Subcomando, ao pessoal e à logística"),
     ("04", "Órgãos de execução", "grupamentos, CAT, CCO e CRD"),
     ("05", "Atribuições, pessoal e substituições", "Subcomandante, diretores, efetivo e quem substitui quem"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Organização Básica do CBMPE (Lei 15.187/2013) — Legislação Institucional",
    "Base: Lei estadual 15.187/2013 (PE), arts. 1º a 104.", 90)

THEORY = [
    exam("Como estudar este material",
         "É uma lei de **estrutura**: quase tudo é lista de órgãos. A banca cobra **qual órgão faz o quê** (DIM, DIEsp, Dinter, CAT, CCO, "
         "CRD), **a quem cada órgão se subordina** (Comando Geral x Subcomando Geral), a **composição do CPE**, as regras do **Comandante "
         "Geral** e do **Subcomandante** e a ordem das **substituições**. Monte um esquema em árvore enquanto lê."),

    h2("1. Generalidades"),
    bl("O **CBMPE** é instituição **permanente**, **força auxiliar e reserva do Exército**, organizada com base na **hierarquia e "
       "disciplina**; destina-se a realizar serviços específicos de bombeiro militar e atividades de **defesa civil** no Estado, por meio de "
       "suas **Organizações Militares Estaduais (OME)** (art. 1º).",
       "O CBMPE é corporação **integrante da Secretaria de Defesa Social** (art. 3º).",
       "Estrutura geral (art. 4º): **órgãos de direção**, **órgãos de apoio** e **órgãos de execução**."),
    tb(["Competências do CBMPE (art. 2º)", "Em resumo"], [0.32, 0.68], [
        ("Incêndio", "Prevenção e extinção de incêndios, inclusive em **florestas e matas**, para proteção do meio ambiente"),
        ("Salvamento", "Serviços de **resgate, busca e salvamento**"),
        ("Segurança contra incêndio", "**Analisar, exigir e fiscalizar** serviços, projetos e instalações de segurança contra incêndio e pânico; "
         "**coordenar** no Estado a elaboração das normas sobre o tema"),
        ("Atendimento pré-hospitalar", "Socorro e atendimento emergencial pré-hospitalar em acidentes com vítimas ou pessoas em iminente perigo"),
        ("Defesa civil", "Atuar no **Sistema Estadual de Defesa Civil** e na mobilização prevista na legislação federal"),
        ("Poder de polícia", "**Isolar, interditar ou embargar** obras, serviços, habitações e locais sem condições de segurança; **aplicar "
         "penalidades pecuniárias**"),
        ("Cargas perigosas", "Monitorar, **mediante convênio** com a autoridade de trânsito, o transporte de produtos especiais e perigosos"),
        ("Esportes náuticos", "Fiscalizar, controlar, prevenir e restringir a prática em **áreas de risco**"),
        ("Mobilização federal", "Atender à convocação do Governo Federal (guerra externa ou grave perturbação da ordem), **subordinando-se à "
         "Força Terrestre**"),
    ]),
    tb(["Grupo de órgãos", "O que realiza"], [0.25, 0.75], [
        ("**Direção** (art. 5º)", "**Comando e administração**: planejamento geral, gestão de pessoal, material, orçamento e finanças; acionam, por "
         "diretrizes e ordens, os órgãos de apoio e de execução"),
        ("**Apoio** (art. 6º)", "Precipuamente as **atividades-meio**: comando geral, gestão de pessoal, de logística e financeira"),
        ("**Execução** (art. 7º)", "Precipuamente as **atividades-fim**: ações e procedimentos operacionais"),
    ]),

    h2("2. Órgãos de direção"),
    bl("Compreendem os órgãos de **direção geral**, de **direção setorial** e de **direção executiva** (art. 8º).",
       "**Comando Geral** (direção geral): **Comandante Geral**, **Subcomandante Geral** e **Conselho de Políticas e Estratégias (CPE)** (art. 9º)."),
    key("Comandante Geral e Subcomandante Geral (arts. 10 e 11)",
        "O **Comandante Geral** é **nomeado pelo Governador** e responde pelo **comando, administração e emprego** da Corporação. Deve ser "
        "**oficial do Quadro de Combatentes (QOC) da ativa e do último posto**, ressalvada a legislação. Se a nomeação **não recair no mais "
        "antigo**, o coronel nomeado tem **precedência funcional e hierárquica** sobre os demais coronéis. O **Subcomandante Geral** é o "
        "**substituto imediato** do Comandante Geral; é **nomeado pelo Governador, por indicação do Comandante Geral**, entre os oficiais "
        "combatentes da ativa do último posto, e também tem precedência sobre os demais."),
    tb(["Conselho de Políticas e Estratégias (arts. 12 e 13)", "Regra"], [0.4, 0.6], [
        ("Função", "Formular a **doutrina geral de emprego** da Corporação, viabilizando as políticas, estratégias, diretrizes e ordens do "
         "Comandante Geral"),
        ("Natureza", "Órgão **colegiado**, **presidido pelo Comandante Geral**"),
        ("Membros", "**Subcomandante Geral**, **diretores setoriais** e **diretores executivos**"),
        ("Secretaria", "Desempenhada pelo **Gabinete do Comandante Geral (GCG)**"),
        ("Convocados", "O presidente pode convocar qualquer integrante para assuntos técnicos; os convocados **não participam dos julgamentos e "
         "decisões**"),
    ]),
    tb(["Diretoria setorial (art. 14)", "Atribuição principal"], [0.34, 0.66], [
        ("**DGP** — Gestão de Pessoal", "Gestão de pessoal; **formação, especialização e aperfeiçoamento**; **assistência social**. Apoio subordinado: "
         "CEMET II, CPPA, CEFD e CAS"),
        ("**DLog** — Logística", "Aquisições e contratações; **frota de viaturas e embarcações**; patrimônio e **material bélico**; manutenção; "
         "engenharia e obras. Apoio subordinado: CMan, CInt e CEAO"),
        ("**DF** — Finanças", "Planejamento, normatização, **execução e controle financeiro**"),
        ("**DPlaG** — Planejamento e Gestão", "Planejamento institucional, orçamento e plano estratégico, **projetos e convênios**, gestão da "
         "**arrecadação dos tributos** destinados ao CBMPE"),
        ("**DIM** — Integrada Metropolitana", "**Recife e Região Metropolitana**: incêndio, APH, salvamento, **controle dos atendimentos emergenciais** e "
         "**resposta a desastres**. Subordinados diretos: **COM, CCO e CRD**"),
        ("**DIEsp** — Integrada Especializada", "**Todo o Estado**: **atividades técnicas** (vistorias, análise de projetos, cadastramento e "
         "credenciamento de empresas). Subordinado direto: **COEsp**"),
        ("**Dinter/1**", "**Zona da Mata e Agreste**. Subordinado direto: COInter/1"),
        ("**Dinter/2**", "**Sertão**. Subordinado direto: COInter/2"),
    ]),
    bl("Os órgãos de direção setorial são organizados **sob a forma de sistema** e também assessoram o Comando Geral, fazem estudos de situação, "
       "elaboram planos e ordens para aprovação do Comandante Geral, coordenam os órgãos subordinados e produzem informações.",
       "Os órgãos de **direção executiva** são os **comandos operacionais de território** (art. 31): realizam comando, controle, orientação, "
       "fiscalização e avaliação dos órgãos de execução subordinados."),
    tb(["Comando operacional (art. 32)", "Área e órgãos de execução subordinados"], [0.3, 0.7], [
        ("**COM** — Metropolitano", "Recife e RMR: **GBI** (incêndio), **GBAPH** (pré-hospitalar), **GBMar** (marítimo) e **GBS** (salvamento)"),
        ("**COEsp** — Especializado", "Atividades técnicas em todo o Estado: os **cinco CAT** (RMR, Zona da Mata, Agreste, Sertão I e Sertão II)"),
        ("**COInter/1**", "Zona da Mata e Agreste: **1º, 2º, 6º e 7º GB**"),
        ("**COInter/2**", "Sertão: **3º, 4º e 5º GB**"),
    ]),

    h2("3. Órgãos de apoio"),
    tb(["Apoio a", "Órgãos e funções"], [0.24, 0.76], [
        ("**Comando Geral** (art. 42)", "**GCG** (assessoramento direto e articulação com órgãos legislativos); **AJ** (assessoria jurídica); **CCS** "
         "(comunicação social, imprensa, cerimonial); **CTIC** (tecnologia da informação); **CPO** (promoção de **oficiais**, méritos e "
         "condecorações); **CI** (inteligência, integrante do CIIDS da SDS)"),
        ("**Subcomando Geral** (art. 55)", "**GSG**; **Ajudância Geral** (instalações do quartel do Comando Geral, **publicações e arquivo geral**); "
         "**CJD** (processos disciplinares, sindicâncias e **IPM**); **CPP** (promoção de **praças**); **CCI** (controladoria, auditoria dos atos de "
         "gestão)"),
        ("**Gestão de pessoal** (art. 66)", "**CEMet II** (formação e aperfeiçoamento de **praças** e especialização de oficiais e praças, na **ACIDES**); "
         "**CPPA** (folha de pagamento); **CEFD** (educação física e desportos); **CAS** (assistência social, psicológica, jurídica e "
         "religiosa)"),
        ("**Logística** (art. 75)", "**CMan** (manutenção de materiais, viaturas e embarcações); **CInt** (suprimento de materiais e serviços); **CEAO** "
         "(engenharia, arquitetura e obras)"),
    ]),
    trap("Pegadinha: CPO x CPP",
         "A **Comissão de Promoção de Oficiais (CPO)** apoia o **Comando Geral**; a **Comissão de Promoção de Praças (CPP)** apoia o "
         "**Subcomando Geral**. O **Centro de Justiça e Disciplina** também está no **Subcomando**, e o **Centro de Inteligência**, no "
         "**Comando Geral**."),

    h2("4. Órgãos de execução"),
    bl("São órgãos de execução (art. 82): **Unidades Operacionais (UOp)**, **Centros de Atividades Técnicas (CAT)**, **Centro de Controle "
       "Operacional (CCO)** e **Centro de Resposta a Desastres (CRD)**.",
       "As UOp são os **Grupamentos de Bombeiros (GB)**; suas subunidades são as **Seções de Bombeiros (SB)**, que podem funcionar na sede ou em "
       "outra localidade e podem ser desdobradas em **Destacamentos de Bombeiros (DBM)**, para descentralizar as guarnições.",
       "Na RMR há grupamentos **especializados**: GBI (incêndio e proteção ambiental), GBAPH (atendimento pré-hospitalar), GBMar (busca e "
       "resgate marítimo e prevenção aquática) e GBS (busca e resgate fluvial, terrestre e aéreo e **operações insulares**). No interior, os "
       "**1º a 7º GB** fazem todas as missões.",
       "**CCO**: recebe e encaminha as **solicitações de socorro** e controla o atendimento emergencial.",
       "**CRD**: articulação com a **defesa civil**, informações estratégicas para as emergências e **monitoramento de ameaças de desastres**.",
       "**CAT**: executam as normas de **segurança contra incêndio e pânico** (vistorias, análise de projetos, cadastramento e credenciamento de "
       "empresas) em sua área: RMR, Zona da Mata, Agreste, Sertão I (Pajeú, Moxotó, Itaparica) e Sertão II (Central, Araripe e São Francisco)."),

    h2("5. Atribuições, pessoal e substituições"),
    key("Subcomandante Geral (art. 93)",
        "Responde pelo **expediente** do Comando Geral nos impedimentos eventuais do Comandante Geral e exerce **interinamente** o cargo de "
        "Comandante Geral em: **impedimento temporário por mais de 30 dias**; **afastamento do território nacional**; e **impedimento definitivo**, "
        "até a nomeação do novo Comandante. Também zela pela conduta do pessoal, secunda o Comandante na fiscalização e supervisiona os trabalhos "
        "do Comando Geral."),
    bl("Todas as OME devem manter atualizadas suas **Normas Gerais de Ação (NGA)** (art. 91). As OME com **autonomia administrativa** planejam "
       "suas necessidades financeiras e gerem os recursos postos à sua disposição (art. 92).",
       "Os **diretores setoriais e executivos** respondem diretamente ao **Comandante Geral** pelo funcionamento dos sistemas; devem encaminhar, "
       "**anualmente**, ao **Subcomandante Geral**, relatório das atividades (art. 95, IX).",
       "Os comandantes dos órgãos de **execução** encaminham **mensalmente** ao escalão superior relatório das atividades (art. 97, XIII) e "
       "**comandam diretamente** as ações que, pela gravidade, vulto ou complexidade, o exigirem.",
       "Diretores, chefes de apoio e comandantes de execução **publicam no Boletim Interno (BI)** as ordens e fatos de interesse da unidade."),
    tb(["Pessoal (arts. 98 a 100)", "Regra"], [0.3, 0.7], [
        ("Da ativa", "**Oficiais**, **Praças Especiais** e **Praças**"),
        ("Inativo", "**Reserva Remunerada** e **Reformados**"),
        ("Civil", "**Quadro Permanente de Pessoal Civil**, regulado por legislação própria"),
        ("Quadros", "Oficiais em quadros e praças por qualificações em quadros aprovados por **decreto** do Executivo"),
        ("Efetivo", "Fixado na **Lei de Fixação do Efetivo**, proposta pelo Governador à Assembleia **após prévia aprovação do Estado-Maior do "
         "Exército**"),
        ("QOD", "Os **Quadros de Organização e Distribuição** são propostos pelo Comando Geral, submetidos ao Estado-Maior do Exército e aprovados "
         "por **decreto**"),
    ]),
    tb(["Substituição temporária (art. 102)", "Quem substitui"], [0.38, 0.62], [
        ("Comandante Geral", "**Subcomandante Geral**"),
        ("Subcomandante Geral", "Oficial de **maior grau hierárquico**, observada a antiguidade"),
        ("Diretores e comandantes de território", "Oficial de maior grau na diretoria ou nas unidades subordinadas"),
        ("Chefes", "Oficial de maior grau entre os existentes na OME"),
        ("Comandantes de unidades operacionais e de ensino", "**Subcomandante da OME**"),
        ("Chefes de divisão, seção e subunidade", "Oficiais com a hierarquia e a qualificação para a função"),
    ]),
    nt("Com mais de um oficial do mesmo grau, prevalece o **mais antigo**; em princípio, o substituto é do **mesmo quadro** do substituído. A lei "
       "produz efeitos desde **1º de janeiro de 2014** e revogou as Leis 12.153/2001 e 12.614/2004."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Natureza**: permanente, força auxiliar e reserva do Exército, integrante da **SDS**.",
       "**Comandante Geral**: nomeado pelo Governador; **QOC**, ativa, último posto; **Subcomandante** indicado pelo Comandante.",
       "**CPE**: presidido pelo Comandante; secretaria pelo **GCG**; convocados não votam.",
       "**Territórios**: DIM e COM na RMR; Dinter/1 na Mata e Agreste; Dinter/2 no Sertão; DIEsp e COEsp em todo o Estado (atividades técnicas).",
       "**Apoio**: CPO e CI no Comando Geral; CPP, CJD, AjG e CCI no Subcomando.",
       "**Interinidade**: impedimento **acima de 30 dias**, afastamento do país ou impedimento definitivo."),
]

QUIZ = quiz([
    ("C", "O CBMPE é instituição permanente, força auxiliar e reserva do Exército Brasileiro, organizado com base na hierarquia e na disciplina.",
     "Art. 1º."),
    ("E", "O CBMPE é órgão diretamente subordinado ao Gabinete do Governador, sem vínculo com a Secretaria de Defesa Social.",
     "O CBMPE é corporação integrante da Secretaria de Defesa Social (art. 3º)."),
    ("C", "Compete ao CBMPE monitorar o transporte de cargas de produtos especiais e perigosos, mediante convênio com a autoridade de trânsito com jurisdição sobre a via.",
     "Art. 2º, IX."),
    ("E", "Os órgãos de apoio realizam precipuamente as atividades-fim da Corporação.",
     "Os órgãos de apoio realizam as atividades-meio; as atividades-fim cabem aos órgãos de execução (arts. 6º e 7º)."),
    ("C", "O Comando Geral é constituído pelo Comandante Geral, pelo Subcomandante Geral e pelo Conselho de Políticas e Estratégias.",
     "Art. 9º."),
    ("E", "O Comandante Geral do CBMPE deve ser, obrigatoriamente, o coronel combatente mais antigo da ativa.",
     "Se a nomeação não recair no mais antigo, o coronel nomeado passa a ter precedência sobre os demais (art. 10, § 2º)."),
    ("C", "O Subcomandante Geral é nomeado pelo Governador, por indicação do Comandante Geral.",
     "Art. 11, parágrafo único."),
    ("E", "Os integrantes convocados pelo presidente do CPE para tratar de assuntos técnicos participam das decisões do conselho.",
     "Não participam dos julgamentos e decisões (art. 13, § 3º)."),
    ("C", "A secretaria do Conselho de Políticas e Estratégias é desempenhada pelo Gabinete do Comandante Geral.",
     "Art. 13, § 1º."),
    ("E", "A Diretoria de Finanças incumbe-se da gestão da arrecadação dos tributos específicos destinados ao CBMPE.",
     "Essa atribuição é da Diretoria de Planejamento e Gestão (art. 21, V)."),
    ("C", "A Diretoria Integrada Especializada atua em todo o Estado, nas atividades técnicas, como vistorias e análise de projetos.",
     "Art. 25."),
    ("E", "A Diretoria Integrada do Interior/1 responde pela área territorial do Sertão do Estado.",
     "A Dinter/1 cuida da Zona da Mata e do Agreste; o Sertão é da Dinter/2 (arts. 27 e 29)."),
    ("C", "O Centro de Controle Operacional e o Centro de Resposta a Desastres são órgãos subordinados diretamente à Diretoria Integrada Metropolitana.",
     "Art. 24, parágrafo único."),
    ("E", "A Comissão de Promoção de Praças é órgão de apoio do Comando Geral.",
     "A CPP é órgão de apoio do Subcomando Geral; a CPO é que apoia o Comando Geral (arts. 42 e 55)."),
    ("C", "O Centro de Justiça e Disciplina assessora o Subcomandante Geral na execução e no acompanhamento de processos disciplinares, sindicâncias e inquéritos policiais militares.",
     "Art. 60."),
    ("E", "As Seções de Bombeiros devem funcionar obrigatoriamente na sede da Unidade Operacional.",
     "Podem funcionar na sede ou em outra localidade e ser desdobradas em destacamentos (art. 82, §§ 2º e 3º)."),
    ("C", "O Subcomandante Geral exerce interinamente o cargo de Comandante Geral no impedimento temporário deste por mais de trinta dias.",
     "Art. 93, II, a."),
    ("E", "Os diretores setoriais devem encaminhar mensalmente ao Governador relatório das atividades de suas diretorias.",
     "Encaminham anualmente ao Subcomandante Geral (art. 95, IX)."),
    ("C", "O efetivo do CBMPE é fixado em lei proposta pelo Governador à Assembleia Legislativa, após prévia aprovação do Estado-Maior do Exército.",
     "Art. 99."),
    ("E", "Nas substituições temporárias, o Subcomandante Geral é substituído pelo Diretor de Gestão de Pessoal.",
     "É substituído pelo oficial de maior grau hierárquico, observada a antiguidade (art. 102, II)."),
], 20)

SOURCES = [
    "Lei estadual 15.187/2013 (PE), Organização Básica do Corpo de Bombeiros Militar de Pernambuco, arts. 1º a 104.",
    SRC_A,
]
