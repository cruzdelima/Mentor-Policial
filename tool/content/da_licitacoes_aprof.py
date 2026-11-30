# -- coding: utf-8 --
"""Direito Administrativo · Licitações e contratos (Lei 14.133/2021) — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-licitacoes-02", "DA", "DA-13", "aprofundado",
    "Licitações e contratos (Lei 14.133/2021)", "Direito Administrativo · Licitações e contratos",
    "administrativo_licitacoes_aprofundado", "Administrativo_Licitacoes_e_Contratos_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Licitações e contratos",
    ["Licitações e", "contratos"],
    ["Princípios, modalidades, critérios de julgamento, fases, contratação direta, contratos,",
     "alterações, sanções e crimes, com 20 questões no estilo Cebraspe."],
    [("01", "Licitação", "princípios, agentes e modalidades"),
     ("02", "Procedimento", "critérios de julgamento, fases e recursos"),
     ("03", "Contratação direta", "inexigibilidade e dispensa"),
     ("04", "Contratos", "duração, alterações, garantias e sanções"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Licitações e contratos administrativos: Lei Federal 14.133/2021 — Direito Administrativo",
    "Base: Constituição Federal (arts. 22, XXVII, e 37, XXI) e Lei 14.133/2021.", 180)

THEORY = [
    exam("Como estudar este material",
         "A Lei 14.133/2021 substituiu a Lei 8.666/1993 (revogada em dezembro de 2023). A banca cobra **modalidades** (e as que **deixaram de "
         "existir**: tomada de preços e convite), a **ordem das fases** (julgamento **antes** da habilitação), as hipóteses de **inexigibilidade** "
         "e **dispensa**, os **25%** das alterações e as **sanções**. Valores de dispensa são **atualizados todo ano** por decreto: memorize os "
         "valores da lei e confira a atualização vigente."),

    h2("1. Fundamentos e princípios"),
    bl("**Art. 37, XXI, da CF**: ressalvados os casos especificados na legislação, as obras, serviços, compras e alienações serão contratados "
       "mediante **processo de licitação pública** que assegure **igualdade de condições** a todos os concorrentes.",
       "Compete **privativamente à União** legislar sobre **normas gerais** de licitação e contratação (art. 22, XXVII). Estados e Municípios "
       "editam normas **específicas**.",
       "A Lei 14.133/2021 vale para a Administração direta, autárquica e fundacional de todos os entes. As **empresas estatais** seguem a **Lei "
       "13.303/2016** (salvo nos crimes, que estão no Código Penal).",
       "Princípios (art. 5º): legalidade, impessoalidade, moralidade, publicidade, eficiência, interesse público, probidade administrativa, "
       "igualdade, **planejamento**, transparência, eficácia, **segregação de funções**, motivação, **vinculação ao edital**, **julgamento "
       "objetivo**, segurança jurídica, razoabilidade, **competitividade**, proporcionalidade, celeridade, economicidade e **desenvolvimento "
       "nacional sustentável**, além das disposições da **LINDB**.",
       "Objetivos (art. 11): proposta **mais vantajosa** (considerado o **ciclo de vida** do objeto), **tratamento isonômico**, evitar "
       "**sobrepreço** e preços **manifestamente inexequíveis** e **superfaturamento**, e incentivar a **inovação** e o desenvolvimento sustentável."),
    tb(["Agente", "Papel"], [0.26, 0.74], [
        ("**Agente de contratação**", "Designado **entre servidores efetivos ou empregados públicos** dos quadros permanentes, toma decisões e conduz a licitação (art. 8º)"),
        ("**Pregoeiro**", "Agente de contratação na modalidade **pregão**"),
        ("**Comissão de contratação**", "No mínimo **3 membros**, para bens ou serviços especiais (pode substituir o agente)"),
        ("**Leiloeiro**", "Oficial ou servidor designado, no leilão"),
    ]),

    h2("2. Modalidades (art. 28)"),
    tb(["Modalidade", "Objeto", "Critério de julgamento"], [0.2, 0.5, 0.3], [
        ("**Pregão**", "Bens e serviços **comuns** (padrões de desempenho e qualidade definidos objetivamente), inclusive **serviços comuns de engenharia**",
         "**Menor preço** ou **maior desconto**"),
        ("**Concorrência**", "Bens e serviços **especiais** e **obras** e serviços comuns e especiais de **engenharia**", "Menor preço, melhor técnica ou conteúdo "
         "artístico, técnica e preço, maior retorno econômico, maior desconto"),
        ("**Concurso**", "Escolha de **trabalho técnico, científico ou artístico**, com **prêmio** ou remuneração ao vencedor", "**Melhor técnica ou conteúdo artístico**"),
        ("**Leilão**", "**Alienação** de bens **imóveis** ou de bens **móveis inservíveis ou legalmente apreendidos**", "**Maior lance**"),
        ("**Diálogo competitivo**", "Obras, serviços e compras em que a Administração dialoga com licitantes **previamente selecionados** para desenvolver "
         "alternativas (inovação tecnológica, soluções que o mercado precisa adaptar)", "Após o diálogo, apresentação de propostas finais"),
    ]),
    trap("Pegadinha: modalidades extintas e proibidas",
         "**Tomada de preços** e **convite** **não existem** na Lei 14.133/2021. É **vedada** a criação de outras modalidades ou a **combinação** "
         "delas (art. 28, § 2º). O **pregão não** se aplica a serviços técnicos especializados de natureza predominantemente intelectual nem a "
         "**obras** (salvo serviços comuns de engenharia)."),
    nt("**Procedimentos auxiliares** (art. 78) não são modalidades: **credenciamento**, **pré-qualificação**, **procedimento de manifestação de "
       "interesse**, **sistema de registro de preços** e **registro cadastral**."),

    h2("3. Fases do processo licitatório (art. 17)"),
    key("Ordem das fases",
        "I – **preparatória**; II – **divulgação do edital**; III – **apresentação de propostas e lances**, quando for o caso; IV – **julgamento**; "
        "V – **habilitação**; VI – **recursal**; VII – **homologação**. A habilitação pode **anteceder** o julgamento, mediante ato **motivado** com "
        "explicitação dos benefícios, desde que **expressamente previsto no edital** (§ 1º)."),
    bl("As licitações serão realizadas **preferencialmente na forma eletrônica**; a presencial deve ser motivada e gravada (§ 2º).",
       "A fase **preparatória** é marcada pelo **planejamento**: estudo técnico preliminar, termo de referência ou projeto básico, orçamento estimado, "
       "análise de riscos e minuta do edital, com **parecer jurídico**.",
       "**Publicidade**: divulgação no **Portal Nacional de Contratações Públicas (PNCP)**.",
       "**Recursos** (art. 165): prazo de **3 dias úteis**, contados da intimação ou da lavratura da ata; o recurso contra o julgamento ou a "
       "habilitação tem **efeito suspensivo**.",
       "Na **homologação**, a autoridade superior pode também **revogar** a licitação por razões de interesse público decorrentes de fato **superveniente** "
       "ou **anular** por ilegalidade (art. 71)."),

    h2("4. Contratação direta"),
    tb(["", "Inexigibilidade (art. 74)", "Dispensa (art. 75)"], [0.18, 0.41, 0.41], [
        ("Ideia", "**Competição inviável**: não há como licitar", "Competição **possível**, mas a lei **permite** não licitar"),
        ("Rol", "**Exemplificativo** (“em especial”)", "**Taxativo**"),
        ("Hipóteses", "Fornecedor **exclusivo**; **artista** consagrado (via empresário exclusivo); **serviços técnicos especializados** de natureza "
         "predominantemente intelectual com profissionais de **notória especialização** (vedada para publicidade); **credenciamento**; compra ou locação "
         "de **imóvel** cujas características tornem necessária a escolha",
         "Pequeno valor: **R$ 100 mil** para **obras e serviços de engenharia** ou manutenção de veículos, e **R$ 50 mil** para **outros serviços e "
         "compras** (valores originais, atualizados anualmente); licitação **deserta ou fracassada** (em até 1 ano); **emergência ou calamidade** "
         "(contrato de até **1 ano**, vedadas prorrogação e recontratação da empresa); e outras hipóteses do art. 75"),
    ]),
    bl("**Licitação dispensada** (art. 76) é outra coisa: refere-se a **alienações** de bens (doação, permuta, venda a outro órgão), em que a própria lei "
       "afasta a licitação, sem margem para a Administração.",
       "A contratação direta exige **processo**: documento de formalização da demanda, estimativa de despesa, parecer jurídico, razão da escolha do "
       "contratado e **justificativa de preço** (art. 72).",
       "Contratação direta indevida com **dolo, fraude ou erro grosseiro**: o agente e o contratado respondem **solidariamente** pelo dano (art. 73)."),

    h2("5. Contratos administrativos"),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("Cláusulas exorbitantes (art. 104)", "Modificar unilateralmente; extinguir unilateralmente; **fiscalizar**; aplicar **sanções**; ocupar provisoriamente bens e "
         "pessoal em serviços essenciais"),
        ("Alteração unilateral (art. 125)", "Acréscimos ou supressões de **até 25%** do valor inicial atualizado; em **reforma de edifício ou equipamento**, acréscimos de "
         "**até 50%**. Supressões acima de 25% só por **acordo**"),
        ("Equilíbrio econômico-financeiro", "Protegido: alteração unilateral exige **restabelecer o equilíbrio** no mesmo termo aditivo (art. 130)"),
        ("Duração", "Serviços e fornecimentos **contínuos**: até **5 anos**, prorrogáveis até **10 anos** (arts. 106 e 107). Sem prazo determinado: contratos em que "
         "a Administração é **usuária** de serviço público em regime de **monopólio** (art. 109)"),
        ("Garantia", "Até **5%** do valor inicial, podendo chegar a **10%** em contratos de grande complexidade; em obras de **grande vulto**, seguro-garantia "
         "com cláusula de retomada de até **30%**"),
        ("Pagamento", "Em **ordem cronológica** de exigibilidade, por fonte de recursos (art. 141)"),
        ("Inexecução pela Administração", "O contratado pode pedir a extinção ou **suspender** a execução se houver **atraso superior a 2 meses** nos pagamentos (art. 137)"),
    ]),

    h2("6. Sanções (art. 156) e crimes"),
    tb(["Sanção", "Alcance e prazo"], [0.3, 0.7], [
        ("**Advertência**", "Infração leve (inexecução parcial sem dano grave)"),
        ("**Multa**", "Entre **0,5% e 30%** do valor do contrato; pode ser cumulada com as demais"),
        ("**Impedimento de licitar e contratar**", "No âmbito da Administração **do ente** que aplicou; **até 3 anos**"),
        ("**Declaração de inidoneidade**", "Em **todos os entes** federativos; de **3 a 6 anos**"),
    ]),
    bl("A aplicação de impedimento e inidoneidade exige **processo de responsabilização** conduzido por **comissão** de 2 ou mais servidores estáveis, "
       "com prazo de **15 dias úteis** para defesa.",
       "Os **crimes** em licitações e contratos estão no **Código Penal** (arts. **337-E a 337-P**), incluídos pela Lei 14.133/2021 — por exemplo, "
       "contratação direta ilegal (art. 337-E) e frustração do caráter competitivo da licitação (art. 337-F)."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Cinco modalidades**: pregão, concorrência, concurso, leilão, diálogo competitivo; tomada de preços e convite extintos; vedado criar ou combinar.",
       "**Fases**: julgamento **antes** da habilitação (inversão só motivada e prevista no edital); forma eletrônica preferencial.",
       "**Inexigibilidade** (competição inviável, rol exemplificativo) × **dispensa** (competição possível, rol taxativo) × licitação **dispensada** (alienações).",
       "**Alterações**: 25% (regra) e 50% (acréscimos em reforma).",
       "**Sanções**: impedimento (ente, até 3 anos) × inidoneidade (todos, 3 a 6 anos).",
       "**Recurso**: 3 dias úteis."),
]

QUIZ = quiz([
    ("C", "São modalidades de licitação previstas na Lei 14.133/2021 o pregão, a concorrência, o concurso, o leilão e o diálogo competitivo.",
     "Art. 28."),
    ("E", "A tomada de preços e o convite continuam previstos na Lei 14.133/2021 para contratações de menor valor.",
     "Essas modalidades não existem na nova lei."),
    ("C", "É vedada a criação de outras modalidades de licitação ou, ainda, a combinação daquelas previstas na Lei 14.133/2021.",
     "Art. 28, § 2º."),
    ("E", "Na Lei 14.133/2021, a fase de habilitação precede obrigatoriamente a de julgamento.",
     "Em regra, o julgamento vem antes da habilitação; a inversão depende de ato motivado e previsão no edital (art. 17, § 1º)."),
    ("C", "O pregão é a modalidade obrigatória para a aquisição de bens e serviços comuns, cujo critério de julgamento poderá ser o de menor preço ou o de maior desconto.",
     "Art. 6º, XLI."),
    ("E", "O leilão é a modalidade destinada à escolha de trabalho técnico, científico ou artístico.",
     "Essa é a finalidade do concurso. O leilão serve à alienação de imóveis e de móveis inservíveis ou legalmente apreendidos."),
    ("C", "A inexigibilidade de licitação ocorre quando a competição é inviável, como na contratação de fornecedor exclusivo.",
     "Art. 74, I."),
    ("E", "O rol de hipóteses de inexigibilidade de licitação é taxativo, ao passo que o de dispensa é exemplificativo.",
     "Invertido: a inexigibilidade tem rol exemplificativo (“em especial”); a dispensa, rol taxativo."),
    ("C", "A contratação direta por inexigibilidade de serviços técnicos especializados com profissionais de notória especialização é vedada para serviços de publicidade e divulgação.",
     "Art. 74, III."),
    ("E", "Nas contratações emergenciais por dispensa, admite-se a prorrogação do contrato e a recontratação da mesma empresa por prazo indeterminado.",
     "O contrato emergencial tem prazo máximo de um ano, vedadas a prorrogação e a recontratação da empresa (art. 75, VIII)."),

    ("C", "O contratado fica obrigado a aceitar, nas mesmas condições contratuais, acréscimos ou supressões de até 25% do valor inicial atualizado do contrato.",
     "Art. 125."),
    ("E", "No caso de reforma de edifício, os acréscimos e as supressões unilaterais podem chegar a 50% do valor inicial do contrato.",
     "Na reforma, o limite de 50% vale só para acréscimos; as supressões continuam limitadas a 25%."),
    ("C", "Os contratos de serviços e fornecimentos contínuos poderão ser celebrados por prazo de até cinco anos e prorrogados sucessivamente, respeitada a vigência máxima decenal.",
     "Arts. 106 e 107."),
    ("E", "A declaração de inidoneidade impede o responsável de licitar ou contratar apenas no âmbito do ente federativo que a aplicou, pelo prazo máximo de três anos.",
     "Essa é a sanção de impedimento. A inidoneidade vale em todos os entes, por 3 a 6 anos."),
    ("C", "O prazo para a interposição de recurso contra o julgamento das propostas ou a habilitação é de três dias úteis.",
     "Art. 165, I."),
    ("E", "Compete aos estados legislar sobre normas gerais de licitação e contratação para a sua administração direta.",
     "Normas gerais são de competência privativa da União (art. 22, XXVII); os estados editam normas específicas."),
    ("C", "As licitações serão realizadas preferencialmente sob a forma eletrônica, admitida a presencial desde que motivada e com sessão gravada.",
     "Art. 17, § 2º."),
    ("E", "As empresas públicas e as sociedades de economia mista regem suas licitações pela Lei 14.133/2021.",
     "Seguem a Lei 13.303/2016."),
    ("C", "Os crimes em licitações e contratos administrativos estão tipificados no Código Penal, nos artigos incluídos pela Lei 14.133/2021.",
     "Arts. 337-E a 337-P."),
    ("E", "A multa aplicada ao contratado não pode ser cumulada com as demais sanções administrativas.",
     "A multa pode ser cumulada com advertência, impedimento ou inidoneidade (art. 156, § 7º)."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 22, XXVII, e 37, XXI.",
    "Lei 14.133/2021, arts. 5º, 6º, 8º, 11, 17, 28, 71 a 78, 96 a 99, 104 a 109, 125, 130, 137, 141, 156 e 165; Código Penal, arts. 337-E a 337-P.",
    "Lei 13.303/2016 (estatais).",
    "Doutrina: Marçal Justen Filho, Comentários à Lei de Licitações e Contratações Administrativas; Di Pietro, Direito administrativo.",
    SRC_A,
]
