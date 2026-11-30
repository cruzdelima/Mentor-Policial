# -- coding: utf-8 --
"""Direito Administrativo · Serviços públicos — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-servicos-02", "DA", "DA-08", "aprofundado",
    "Serviços públicos: conceito, princípios e delegação", "Direito Administrativo · Serviços públicos",
    "administrativo_servicos_aprofundado", "Administrativo_Servicos_Publicos_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Serviços públicos",
    ["Serviços", "públicos"],
    ["Conceito, classificação, princípios do serviço adequado, concessão, permissão e autorização",
     "(Lei 8.987/1995), com 20 questões no estilo Cebraspe."],
    [("01", "Conceito", "titularidade estatal e art. 175 da Constituição"),
     ("02", "Classificação", "gerais e individuais, próprios e impróprios"),
     ("03", "Serviço adequado", "regularidade, continuidade, modicidade e outros"),
     ("04", "Delegação", "concessão, permissão, autorização e extinção"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Serviços públicos: conceito, classificação, regulamentação e controle; delegação — Direito Administrativo",
    "Base: Constituição Federal (art. 175), Lei 8.987/1995, Lei 13.460/2017 e jurisprudência.", 120)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a **Lei 8.987/1995**: os requisitos do **serviço adequado**, o que **não** caracteriza descontinuidade, as diferenças entre "
         "**concessão e permissão** e as formas de **extinção** (encampação × caducidade). Decore esses dois pares."),

    h2("1. Conceito e titularidade"),
    bl("Serviço público é a atividade de oferecimento de **utilidade ou comodidade material** à coletividade, de **titularidade do Estado**, "
       "prestada **diretamente** por ele ou **por delegação**, sob regime de **direito público** (total ou parcial).",
       "**Art. 175 da CF**: incumbe ao Poder Público, na forma da lei, **diretamente ou sob regime de concessão ou permissão, sempre através de "
       "licitação**, a prestação de serviços públicos.",
       "A **titularidade** do serviço **não se transfere** ao particular na delegação: transfere-se só a **execução**.",
       "Usuários: a **Lei 13.460/2017** (Código de Defesa do Usuário do Serviço Público) assegura participação, proteção e defesa dos direitos dos "
       "usuários; o **CDC** também se aplica aos serviços remunerados por tarifa."),

    h2("2. Classificação"),
    tb(["Critério", "Tipos"], [0.22, 0.78], [
        ("Destinatários", "**Gerais** (uti universi): para a coletividade, sem usuário determinado, custeados por **impostos** (iluminação pública, "
         "segurança pública). **Individuais** (uti singuli): usuários determinados e utilização mensurável, remunerados por **taxa ou tarifa** "
         "(água, energia, telefone)"),
        ("Essencialidade (Hely)", "**Próprios** do Estado (essenciais, em regra indelegáveis: segurança, defesa) × **impróprios** (de utilidade pública, "
         "delegáveis: transporte, telefonia)"),
        ("Objeto", "**Administrativos** (necessidades internas), **comerciais ou industriais** (atividades econômicas de interesse público) e **sociais** "
         "(saúde, educação, assistência)"),
    ]),
    nt("**Taxa** × **tarifa**: a taxa é tributo, cobrada por serviço público específico e divisível prestado ou posto à disposição (art. 145, II); a "
       "**tarifa** (preço público) é a remuneração paga pelo usuário ao **concessionário**. A Súmula 545 do STF distingue: preços de serviços públicos "
       "e taxas não se confundem."),

    h2("3. Serviço adequado (Lei 8.987/1995, art. 6º)"),
    key("Requisitos do serviço adequado",
        "Serviço adequado é o que satisfaz as condições de **regularidade, continuidade, eficiência, segurança, atualidade, generalidade, cortesia "
        "na sua prestação e modicidade das tarifas**. Mnemônico: **RE-CON-EF-SE-A-GE-COR-MO**."),
    bl("**Atualidade**: modernidade das técnicas, do equipamento e das instalações, e sua conservação, bem como a melhoria e expansão do serviço.",
       "**Generalidade** (universalidade): o serviço deve alcançar o maior número de pessoas, sem discriminação.",
       "**Modicidade das tarifas**: preços acessíveis. Podem existir **receitas alternativas** (publicidade, por exemplo) para favorecer a modicidade."),
    key("Não caracteriza descontinuidade (art. 6º, § 3º)",
        "A **interrupção** do serviço em situação de **emergência** ou **após prévio aviso**, quando: I – motivada por razões de ordem **técnica ou de "
        "segurança** das instalações; II – por **inadimplemento do usuário**, considerado o **interesse da coletividade**. A interrupção por "
        "inadimplemento **não pode iniciar-se na sexta-feira, no sábado ou no domingo, nem em feriado ou no dia anterior a feriado** (§ 4º)."),
    nt("O STJ admite o corte por inadimplemento atual, com aviso prévio, mas **não** por débitos **antigos** (pretéritos), que devem ser cobrados pelas "
       "vias ordinárias, nem quando a dívida é do **antigo** morador (a obrigação é pessoal)."),

    h2("4. Formas de delegação"),
    tb(["", "Concessão", "Permissão", "Autorização"], [0.16, 0.3, 0.3, 0.24], [
        ("Natureza", "**Contrato** administrativo", "**Contrato de adesão** (art. 40), **precário**", "**Ato** unilateral, discricionário e precário"),
        ("Delegatário", "**Pessoa jurídica** ou **consórcio** de empresas", "**Pessoa física ou jurídica**", "Pessoa física ou jurídica"),
        ("Licitação", "Sim, na modalidade **concorrência** ou **diálogo competitivo**", "Sim (modalidade compatível)", "Não há"),
        ("Prazo", "**Determinado**", "Em regra, sem prazo; revogável", "Precária"),
        ("Exemplos", "Rodovias, energia elétrica, saneamento", "Transporte coletivo em diversos municípios", "Situações emergenciais ou de "
         "pequena dimensão; telecomunicações em regime privado"),
    ]),
    bl("Na concessão, o concessionário presta o serviço **por sua conta e risco** e responde **objetivamente** pelos danos a usuários e "
       "**não usuários** (art. 37, § 6º; STF, RE 591.874). O poder concedente responde **subsidiariamente**.",
       "**Concessão patrocinada** e **administrativa** são **parcerias público-privadas** (PPP, Lei 11.079/2004): contraprestação pecuniária do "
       "parceiro público; valor mínimo do contrato de **R$ 10 milhões**; prazo de **5 a 35 anos**.",
       "**Subconcessão** é admitida se prevista no contrato e expressamente autorizada pelo poder concedente, precedida de **concorrência**.",
       "A **transferência** da concessão ou do controle societário sem prévia anuência do poder concedente implica **caducidade**."),

    h2("5. Extinção da concessão (art. 35)"),
    tb(["Forma", "Motivo", "Indenização"], [0.2, 0.52, 0.28], [
        ("**Advento do termo**", "Fim do prazo contratual", "Bens reversíveis não amortizados"),
        ("**Encampação**", "Retomada pelo poder concedente, durante a concessão, por **interesse público**, mediante **lei autorizativa específica** e "
         "**prévio pagamento** da indenização", "**Sim, prévia**"),
        ("**Caducidade**", "**Inexecução** total ou parcial do contrato pelo **concessionário**; declarada por **decreto**, após **processo administrativo** com ampla defesa", "Só dos bens reversíveis não amortizados, descontadas multas e danos"),
        ("**Rescisão**", "Iniciativa do **concessionário**, por descumprimento do **poder concedente**, mediante **ação judicial**; os serviços não podem ser "
         "interrompidos até o trânsito em julgado", "Conforme a decisão"),
        ("**Anulação**", "Ilegalidade", "—"),
        ("**Falência ou extinção** da empresa concessionária", "—", "—"),
    ]),
    trap("Pegadinha: encampação × caducidade",
         "**Encampação** = **interesse público**, com **lei** e **indenização prévia** (o concessionário não errou). **Caducidade** = **culpa do "
         "concessionário** (inexecução), declarada por **decreto** após processo. A banca troca os dois."),
    bl("**Reversão**: no fim da concessão, os bens vinculados ao serviço retornam ao poder concedente.",
       "**Intervenção** (art. 32): o poder concedente pode intervir na concessão, por **decreto**, para assegurar a adequação do serviço; o "
       "procedimento deve ser instaurado em **30 dias** e concluído em até **180 dias**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Art. 175**: diretamente ou por concessão/permissão, **sempre** por licitação; delega-se a execução, não a titularidade.",
       "**Uti universi** (impostos) × **uti singuli** (taxa ou tarifa).",
       "**Serviço adequado**: oito requisitos do art. 6º.",
       "**Interrupção** em emergência ou com aviso, por razão técnica ou inadimplemento; não na sexta, fim de semana ou véspera de feriado.",
       "**Concessão** (PJ ou consórcio, prazo, concorrência/diálogo) × **permissão** (PF ou PJ, adesão, precária).",
       "**Encampação** × **caducidade**; responsabilidade objetiva perante não usuários."),
]

QUIZ = quiz([
    ("C", "Incumbe ao poder público, na forma da lei, diretamente ou sob regime de concessão ou permissão, sempre através de licitação, a prestação de serviços públicos.",
     "Art. 175 da Constituição."),
    ("E", "Na concessão de serviço público, transfere-se ao concessionário a titularidade do serviço.",
     "Transfere-se apenas a execução; a titularidade continua com o Estado."),
    ("C", "Os serviços gerais (uti universi) são prestados à coletividade sem usuários determinados e são custeados, em regra, por impostos.",
     "Ex.: iluminação e segurança pública."),
    ("E", "A concessão de serviço público pode ser feita a pessoa física, mediante contrato por prazo indeterminado.",
     "A concessão é feita a pessoa jurídica ou consórcio de empresas, por prazo determinado."),
    ("C", "A permissão de serviço público é formalizada mediante contrato de adesão, que observará a precariedade e a revogabilidade unilateral do contrato pelo poder concedente.",
     "Art. 40 da Lei 8.987/1995."),
    ("E", "Caracteriza descontinuidade do serviço a sua interrupção, após prévio aviso, por inadimplemento do usuário.",
     "Não caracteriza descontinuidade, considerado o interesse da coletividade (art. 6º, § 3º, II)."),
    ("C", "A interrupção do serviço por inadimplemento do usuário não poderá iniciar-se na sexta-feira, no sábado ou no domingo, nem em feriado ou no dia anterior a feriado.",
     "Art. 6º, § 4º, da Lei 8.987/1995."),
    ("E", "A encampação é a extinção da concessão por inexecução total ou parcial do contrato pelo concessionário.",
     "Essa é a caducidade. A encampação é a retomada por interesse público, com lei autorizativa e indenização prévia."),
    ("C", "A encampação depende de lei autorizativa específica e do prévio pagamento de indenização.",
     "Art. 37 da Lei 8.987/1995."),
    ("E", "A caducidade da concessão é declarada por lei, independentemente de processo administrativo.",
     "É declarada por decreto do poder concedente, após processo administrativo com ampla defesa (art. 38)."),

    ("C", "A modicidade das tarifas, a continuidade e a atualidade integram o conceito legal de serviço adequado.",
     "Art. 6º, § 1º."),
    ("E", "Segundo o STF, a responsabilidade objetiva das concessionárias de serviço público alcança apenas os danos causados aos usuários do serviço.",
     "Alcança usuários e não usuários (RE 591.874)."),
    ("C", "A rescisão da concessão por iniciativa do concessionário, em razão de descumprimento das normas contratuais pelo poder concedente, depende de ação judicial.",
     "Art. 39; os serviços não podem ser interrompidos até o trânsito em julgado."),
    ("E", "A transferência do controle societário da concessionária pode ser feita livremente, sem anuência do poder concedente.",
     "Sem prévia anuência, a transferência implica caducidade (art. 27)."),
    ("C", "A atualidade compreende a modernidade das técnicas, do equipamento e das instalações e a sua conservação, bem como a melhoria e expansão do serviço.",
     "Art. 6º, § 2º."),
    ("E", "As parcerias público-privadas podem ter prazo de até cinquenta anos e valor de qualquer montante.",
     "Prazo de 5 a 35 anos e valor mínimo de R$ 10 milhões (Lei 11.079/2004)."),
    ("C", "A reversão consiste no retorno ao poder concedente, ao fim da concessão, dos bens vinculados ao serviço.",
     "Com indenização dos bens não amortizados."),
    ("E", "A segurança pública é exemplo de serviço público individual (uti singuli), remunerado por tarifa.",
     "É serviço geral, indivisível, custeado por impostos."),
    ("C", "A concessão de serviço público é precedida de licitação na modalidade concorrência ou diálogo competitivo.",
     "Art. 2º, II, da Lei 8.987/1995, com a redação da Lei 14.133/2021."),
    ("E", "O poder concedente responde solidariamente com a concessionária pelos danos causados a terceiros na prestação do serviço.",
     "A responsabilidade do poder concedente é subsidiária."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 37, § 6º, 145, II, e 175.",
    "Lei 8.987/1995, arts. 2º, 6º, 27, 32 a 40; Lei 11.079/2004; Lei 13.460/2017.",
    "STF: RE 591.874; Súmula 545.",
    "Doutrina: Di Pietro, Direito administrativo; Carvalho Filho, Manual de direito administrativo.",
    SRC_A,
]
