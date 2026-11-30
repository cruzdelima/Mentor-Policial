# -- coding: utf-8 --
"""Direito Administrativo · Lei de Acesso à Informação e LGPD — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:lei-de-acesso-a-informacao-e-lgpd"

MATERIAL = material(
    "da-lai-lgpd-02", "DA", TOPIC, "aprofundado",
    "Lei de Acesso à Informação e LGPD", "Direito Administrativo · Informação e dados pessoais",
    "administrativo_lai_lgpd_aprofundado", "Administrativo_LAI_e_LGPD_APROFUNDADO.pdf",
    "Direito Administrativo  ·  LAI e LGPD",
    ["Acesso à informação", "e LGPD"],
    ["Lei 12.527/2011 (transparência, pedido de acesso, sigilo) e Lei 13.709/2018 (dados pessoais,",
     "bases legais, poder público e segurança pública), com 20 questões no estilo Cebraspe."],
    [("01", "LAI", "transparência ativa e passiva, pedido e recurso"),
     ("02", "Sigilo", "classificação, prazos e informações pessoais"),
     ("03", "LGPD", "conceitos, princípios e bases legais"),
     ("04", "Poder público", "tratamento de dados e exceção da segurança pública"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei de acesso à informação e Lei geral de proteção de dados pessoais (LGPD) — Direito Administrativo",
    "Base: Constituição Federal (art. 5º, XXXIII e LXXIX), Lei 12.527/2011 e Lei 13.709/2018.", 120)

THEORY = [
    exam("Como estudar este material",
         "As duas leis convivem: a **LAI** faz da **publicidade a regra**; a **LGPD** protege os **dados pessoais**. A banca cobra **prazos** "
         "(20 + 10 dias; recurso em 10 dias), os **graus de sigilo** (25, 15 e 5 anos), os **100 anos** das informações pessoais e, na LGPD, os "
         "**conceitos** (controlador, operador, encarregado) e a **exceção da segurança pública** (art. 4º)."),

    h2("1. Lei de Acesso à Informação (Lei 12.527/2011)"),
    bl("Regulamenta o art. 5º, XXXIII, o art. 37, § 3º, II, e o art. 216, § 2º, da CF.",
       "Abrange os órgãos da **administração direta** dos três Poderes (inclusive Tribunais de Contas e MP), as **autarquias, fundações, empresas "
       "públicas, sociedades de economia mista** e entidades controladas, de todos os entes; e, no que se refere aos recursos públicos recebidos, as "
       "**entidades privadas sem fins lucrativos** que recebam recursos públicos.",
       "Diretrizes: **publicidade como preceito geral e sigilo como exceção**; divulgação **independentemente de solicitação**; uso da tecnologia; "
       "cultura de transparência; controle social."),
    tb(["Transparência", "O que é"], [0.24, 0.76], [
        ("**Ativa**", "O órgão divulga **por iniciativa própria**, em sítio oficial, informações de interesse coletivo: estrutura, repasses, despesas, licitações "
         "e contratos, programas, perguntas frequentes. Municípios com até **10 mil habitantes** são dispensados da divulgação obrigatória na internet"),
        ("**Passiva**", "O órgão responde a **pedidos** de qualquer interessado"),
    ]),
    key("Pedido de acesso e recurso",
        "**Qualquer interessado** pode pedir, por qualquer meio legítimo, com sua **identificação** e a especificação da informação; são **vedadas "
        "exigências quanto aos motivos** do pedido. A resposta deve ser **imediata**; não sendo possível, em até **20 dias**, prorrogáveis por **10 "
        "dias** mediante justificativa. Negado o acesso, cabe **recurso** em **10 dias** à autoridade **hierarquicamente superior**, que se manifesta "
        "em **5 dias**. O serviço é **gratuito**, salvo o custo de reprodução (isento quem declara não ter condições)."),
    h3("Sigilo e informações pessoais"),
    tb(["Grau de sigilo", "Prazo máximo de restrição"], [0.5, 0.5], [
        ("**Ultrassecreta**", "**25 anos** (prorrogável **uma vez**)"),
        ("**Secreta**", "**15 anos**"),
        ("**Reservada**", "**5 anos**"),
    ]),
    bl("Só pode ser classificada a informação **imprescindível à segurança da sociedade ou do Estado** (ex.: pôr em risco a defesa e a soberania, "
       "a vida ou a segurança da população, planos e operações estratégicos das Forças Armadas, atividades de **inteligência** e de **investigação** "
       "em andamento).",
       "**Informações pessoais** (relativas à intimidade, vida privada, honra e imagem) têm acesso restrito, **independentemente de classificação**, "
       "pelo prazo máximo de **100 anos**, salvo consentimento ou previsão legal.",
       "Não pode ser negado acesso a informação necessária à **tutela de direitos fundamentais**, nem a que trate de condutas que impliquem **violação de "
       "direitos humanos** praticada por agentes públicos.",
       "**Responsabilidade**: recusar, retardar deliberadamente ou fornecer informação incorreta é conduta ilícita; para **militares**, é transgressão "
       "militar **média ou grave**; para servidores civis, infração administrativa punida, no mínimo, com **suspensão** (art. 32)."),

    h2("2. Lei Geral de Proteção de Dados (Lei 13.709/2018)"),
    bl("A proteção dos dados pessoais, inclusive nos meios digitais, é **direito fundamental** (art. 5º, LXXIX, incluído pela **EC 115/2022**), e "
       "compete **privativamente à União** legislar sobre o tema (art. 22, XXX).",
       "A LGPD aplica-se a pessoas naturais e jurídicas, de direito **público ou privado**, que tratem dados pessoais, **inclusive nos meios digitais**."),
    tb(["Conceito", "Definição"], [0.24, 0.76], [
        ("**Dado pessoal**", "Informação relacionada a pessoa natural **identificada ou identificável**"),
        ("**Dado sensível**", "Origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou organização religiosa, filosófica ou política, "
         "saúde, vida sexual, **dado genético ou biométrico**"),
        ("**Dado anonimizado**", "Não permite identificar o titular; em regra, **não** é dado pessoal para a LGPD"),
        ("**Titular**", "Pessoa natural a quem os dados se referem"),
        ("**Controlador**", "Quem toma as **decisões** sobre o tratamento"),
        ("**Operador**", "Quem realiza o tratamento **em nome do controlador**"),
        ("**Encarregado** (DPO)", "Canal de comunicação entre controlador, titulares e a **ANPD**"),
        ("**ANPD**", "Autoridade Nacional de Proteção de Dados: **autarquia de natureza especial** (Lei 14.460/2022)"),
    ]),
    bl("**Princípios** (art. 6º): boa-fé, **finalidade**, **adequação**, **necessidade** (mínimo necessário), livre acesso, qualidade dos dados, "
       "transparência, **segurança**, **prevenção**, **não discriminação**, responsabilização e prestação de contas.",
       "**Bases legais** (art. 7º): consentimento; cumprimento de **obrigação legal**; **execução de políticas públicas** pela Administração; estudos "
       "por órgão de pesquisa; execução de contrato; exercício regular de direitos em processo; **proteção da vida**; tutela da saúde; **legítimo "
       "interesse**; proteção do crédito. O **consentimento não é a única** base legal.",
       "**Direitos do titular** (art. 18): confirmação, acesso, correção, anonimização ou eliminação de dados desnecessários, portabilidade, "
       "informação sobre compartilhamento, revogação do consentimento."),
    key("Exceção da segurança pública (art. 4º, III)",
        "A LGPD **não se aplica** ao tratamento de dados realizado para fins **exclusivos** de **segurança pública**, **defesa nacional**, **segurança do "
        "Estado** ou atividades de **investigação e repressão de infrações penais**, que serão regidos por **legislação específica**, com medidas "
        "proporcionais e estritamente necessárias ao interesse público. Também não se aplica a tratamento por pessoa natural para fins **particulares e "
        "não econômicos** nem para fins exclusivamente **jornalísticos, artísticos ou acadêmicos**."),
    bl("**Poder público** (art. 23): trata dados para atender à sua **finalidade pública**, na persecução do **interesse público**, para executar "
       "competências legais, informando as hipóteses em que trata dados e indicando um **encarregado**.",
       "**Sanções da ANPD** (art. 52): advertência; **multa simples** de até **2% do faturamento**, limitada a **R$ 50 milhões por infração**; multa "
       "diária; publicização; bloqueio e eliminação dos dados; suspensão do banco de dados ou da atividade. Aos **órgãos públicos** **não** se aplicam "
       "as **multas**, mas as demais sanções sim.",
       "**Incidente de segurança** relevante deve ser comunicado à ANPD e ao titular."),

    h2("3. Como o Cebraspe cobra"),
    bl("**LAI**: publicidade é regra; pedido sem motivação; 20 + 10 dias; recurso em 10 dias, decisão em 5; gratuidade.",
       "**Sigilo**: 25, 15 e 5 anos; informações pessoais, 100 anos; direitos humanos não podem ser ocultados.",
       "**LGPD**: controlador decide, operador executa, encarregado comunica; dado sensível inclui biometria.",
       "**Bases legais**: consentimento é só uma delas; Administração usa políticas públicas e obrigação legal.",
       "**Segurança pública e investigação penal**: fora da LGPD (lei específica).",
       "**Proteção de dados**: direito fundamental (EC 115/2022)."),
]

QUIZ = quiz([
    ("C", "A Lei de Acesso à Informação tem como diretriz a observância da publicidade como preceito geral e do sigilo como exceção.",
     "Art. 3º, I."),
    ("E", "O pedido de acesso à informação deve conter a exposição dos motivos que levaram o interessado a solicitá-la.",
     "São vedadas quaisquer exigências relativas aos motivos determinantes da solicitação (art. 10, § 3º)."),
    ("C", "Não sendo possível conceder o acesso imediato, o órgão deverá fazê-lo em prazo não superior a vinte dias, prorrogável por mais dez dias mediante justificativa.",
     "Art. 11, §§ 1º e 2º."),
    ("E", "O prazo máximo de restrição de acesso à informação classificada como secreta é de vinte e cinco anos.",
     "Secreta: 15 anos. Ultrassecreta: 25 anos. Reservada: 5 anos."),
    ("C", "As informações pessoais relativas à intimidade, à vida privada, à honra e à imagem terão acesso restrito, independentemente de classificação de sigilo, pelo prazo máximo de cem anos.",
     "Art. 31, § 1º, I."),
    ("E", "As informações sobre condutas que impliquem violação de direitos humanos praticadas por agentes públicos podem ser classificadas como ultrassecretas.",
     "Não podem ser objeto de restrição de acesso (art. 21, parágrafo único)."),
    ("C", "Para os militares, recusar-se a fornecer informação requerida nos termos da LAI configura transgressão militar média ou grave.",
     "Art. 32, § 1º, I."),
    ("E", "Negado o acesso à informação, o interessado poderá interpor recurso no prazo de trinta dias, dirigido ao próprio servidor que negou o pedido.",
     "O recurso é interposto em 10 dias, à autoridade hierarquicamente superior (art. 15)."),
    ("C", "A Lei de Acesso à Informação aplica-se também às entidades privadas sem fins lucrativos que recebam recursos públicos, quanto à parcela desses recursos.",
     "Art. 2º."),
    ("E", "O serviço de busca e fornecimento da informação é sempre remunerado pelo requerente, conforme tabela de cada órgão.",
     "É gratuito, salvo o custo de reprodução; isento quem não puder arcar (art. 12)."),

    ("C", "A proteção dos dados pessoais, inclusive nos meios digitais, foi incluída no rol de direitos fundamentais pela EC 115/2022.",
     "Art. 5º, LXXIX."),
    ("E", "O operador é a pessoa a quem competem as decisões referentes ao tratamento de dados pessoais.",
     "Quem decide é o controlador; o operador realiza o tratamento em nome do controlador."),
    ("C", "O dado biométrico, quando vinculado a pessoa natural, é dado pessoal sensível.",
     "Art. 5º, II."),
    ("E", "O consentimento do titular é a única base legal que autoriza o tratamento de dados pessoais.",
     "Há várias bases legais (art. 7º), como obrigação legal e execução de políticas públicas."),
    ("C", "A LGPD não se aplica ao tratamento de dados pessoais realizado para fins exclusivos de segurança pública e de investigação e repressão de infrações penais.",
     "Art. 4º, III; esses tratamentos são regidos por legislação específica."),
    ("E", "As multas previstas na LGPD aplicam-se igualmente aos órgãos públicos.",
     "Às entidades e órgãos públicos aplicam-se outras sanções, mas não as multas (art. 52, § 3º)."),
    ("C", "A Autoridade Nacional de Proteção de Dados tem natureza jurídica de autarquia de natureza especial.",
     "Lei 14.460/2022."),
    ("E", "Os dados anonimizados são considerados dados pessoais sensíveis para os fins da LGPD.",
     "Em regra, dados anonimizados não são dados pessoais (art. 12)."),
    ("C", "Compete privativamente à União legislar sobre proteção e tratamento de dados pessoais.",
     "Art. 22, XXX, da Constituição."),
    ("E", "O princípio da necessidade, na LGPD, autoriza a coleta do maior número possível de dados, para eventual uso futuro.",
     "Necessidade significa limitar o tratamento ao mínimo necessário para a finalidade."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, XXXIII e LXXIX, 22, XXX, 37, § 3º, II, e 216, § 2º.",
    "Lei 12.527/2011 (LAI), arts. 1º a 3º, 8º, 10 a 15, 21, 24, 31 e 32; Decreto 7.724/2012.",
    "Lei 13.709/2018 (LGPD), arts. 4º a 7º, 11, 12, 18, 23 e 52; Lei 14.460/2022.",
    SRC_A,
]
