# -- coding: utf-8 --
"""Legislação Penal Especial · Lei de Drogas (Lei 11.343/2006) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-01"

MATERIAL = material(
    "lpe-drogas-02", "LPE", TOPIC, "aprofundado",
    "Lei de Drogas (Lei 11.343/2006)", "Legislação Penal Especial · Drogas",
    "lpe_drogas_aprofundado", "LPE_Lei_de_Drogas_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 11.343/2006",
    ["Lei de", "Drogas"],
    ["Porte para consumo e a decisão do STF sobre a maconha, tráfico e figuras equiparadas, tráfico privilegiado (SV 59 e 63),",
     "associação, causas de aumento (com a Lei 15.358/2026) e procedimento, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos e art. 28", "norma penal em branco; usuário; STF, RE 635.659"),
     ("02", "Tráfico (art. 33)", "18 verbos, equiparados, uso compartilhado e agente disfarçado"),
     ("03", "Tráfico privilegiado", "requisitos, redução e Súmulas Vinculantes 59 e 63"),
     ("04", "Outros crimes e aumentos", "arts. 34 a 40-A"),
     ("05", "Regras penais e processuais", "vedações, colaboração, prazos, laudo e ação controlada"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 11.343/2006 (Lei de Drogas) — Legislação Penal Especial",
    "Base: Lei 11.343/2006 (com as Leis 13.964/2019 e 15.358/2026); Portaria SVS/MS 344/1998; STF: RE 635.659 (Tema 506), SVs 59 e 63.", 140)

THEORY = [
    exam("Como estudar este material",
         "É a lei especial mais cobrada em concursos policiais, e a PRF vive o tráfico nas rodovias. O Cebraspe cobra: a diferença entre **usuário** "
         "e **traficante**, os **requisitos do tráfico privilegiado**, a **associação** (2 pessoas) x organização criminosa (4), as **causas de aumento** "
         "(transnacionalidade, interestadualidade) e as decisões recentes do STF sobre **maconha** e **hediondez**."),

    h2("1. Conceitos e porte para consumo (art. 28)"),
    bl("**Drogas** são as substâncias ou produtos capazes de causar dependência, especificados em lei ou nas listas do Poder Executivo (Portaria SVS/MS "
       "344/1998). Os tipos são **normas penais em branco heterogêneas**.",
       "**Bem jurídico**: a **saúde pública**. Os crimes são de **perigo abstrato**.",
       "**Art. 28**: quem adquirir, guardar, tiver em depósito, transportar ou trouxer consigo, **para consumo pessoal**, drogas sem autorização, ou "
       "semear, cultivar ou colher plantas destinadas à preparação de pequena quantidade para consumo pessoal, sujeita-se a: **advertência** sobre os "
       "efeitos das drogas; **prestação de serviços** à comunidade; **medida educativa** de comparecimento a programa ou curso (até 5 meses; 10 na "
       "reincidência). **Não há pena de prisão**.",
       "Para distinguir consumo de tráfico, o juiz considera: **natureza e quantidade** da substância, **local e condições** da ação, circunstâncias "
       "**sociais e pessoais**, **conduta e antecedentes** (art. 28, § 2º).",
       "Ao usuário **não se impõe prisão em flagrante**: lavra-se termo circunstanciado e ele é encaminhado ao juízo (art. 48, § 2º). Prescrição das "
       "medidas: **2 anos** (art. 30)."),
    key("STF, RE 635.659 (Tema 506, 2024)",
        "Portar **maconha** para consumo pessoal **não é crime**: é **ilícito administrativo**, mantidas a apreensão da droga e as medidas de advertência e "
        "de comparecimento a programa educativo (sem prestação de serviços), aplicadas pelo juiz em procedimento **sem natureza penal**. **Presume-se** "
        "usuário quem porta até **40 gramas** de cannabis ou **6 plantas-fêmeas**, presunção **relativa** (a polícia pode prender por tráfico se houver "
        "outros indícios, como balança, embalagens, registros de venda). Para as **demais drogas**, o art. 28 continua sendo **crime** (sem pena de "
        "prisão)."),

    h2("2. Tráfico de drogas (art. 33)"),
    p("Pena: **reclusão de 5 a 15 anos** e **500 a 1.500 dias-multa**. São **18 verbos**: importar, exportar, remeter, preparar, produzir, fabricar, "
      "adquirir, vender, expor à venda, oferecer, ter em depósito, transportar, trazer consigo, guardar, prescrever, ministrar, entregar a consumo ou "
      "fornecer drogas, **ainda que gratuitamente**, sem autorização ou em desacordo com determinação legal. É **tipo misto alternativo**: praticar "
      "vários verbos no mesmo contexto é **crime único**."),
    tb(["Dispositivo", "Conduta"], [0.18, 0.82], [
        ("**§ 1º, I e II**", "Matéria-prima, insumo ou produto químico destinado à preparação de drogas; semear, cultivar ou colher plantas que se "
         "constituam em matéria-prima (mesma pena)"),
        ("**§ 1º, III**", "Utilizar local ou bem de qualquer natureza, ou consentir que outrem o utilize, para o tráfico (mesma pena)"),
        ("**§ 1º, IV**", "Vender ou entregar droga a **agente policial disfarçado**, presentes elementos probatórios razoáveis de **conduta criminal "
         "preexistente** (Lei 13.964/2019)"),
        ("**§ 2º**", "**Induzir, instigar ou auxiliar** alguém ao uso: detenção de 1 a 3 anos (o STF afastou a punição de manifestações e passeatas "
         "pela descriminalização, ADI 4274)"),
        ("**§ 3º**", "**Uso compartilhado**: oferecer droga, **eventualmente e sem objetivo de lucro**, a pessoa de seu **relacionamento**, para **juntos "
         "a consumirem**: detenção de **6 meses a 1 ano** (infração de menor potencial ofensivo)"),
    ]),
    bl("O tráfico **consuma-se** com a prática de qualquer verbo; nos verbos permanentes (guardar, ter em depósito, transportar, trazer consigo), o "
       "flagrante dura enquanto durar a conduta.",
       "Adquirir droga para revenda já é tráfico consumado; a **entrega** não precisa ocorrer.",
       "Transportar droga em ônibus interestadual pela BR: tráfico **interestadual** (aumento do art. 40, V), da **Justiça Estadual**, salvo se a droga "
       "vier do exterior (transnacional: Justiça Federal)."),

    h2("3. Tráfico privilegiado (art. 33, § 4º)"),
    p("Nos crimes do caput e do § 1º, a pena pode ser **reduzida de 1/6 a 2/3**, desde que o agente seja, **cumulativamente**: (1) **primário**; (2) de "
      "**bons antecedentes**; (3) **não se dedique** às atividades criminosas; e (4) **não integre** organização criminosa. A vedação de conversão em "
      "restritivas de direitos, prevista no texto, foi declarada inconstitucional pelo STF (Resolução 5/2012 do Senado)."),
    tb(["Súmula", "Conteúdo"], [0.2, 0.8], [
        ("**SV 59** (2023)", "Reconhecido o privilégio, com pena-base no mínimo e sem reincidência, é **impositiva** a fixação do **regime aberto** e a "
         "**substituição** por restritivas de direitos, presentes os requisitos do CP"),
        ("**SV 63** (2025)", "O tráfico privilegiado **não configura crime hediondo**: não se aplicam os parâmetros mais rigorosos de progressão e de "
         "livramento condicional (também cabe **indulto**, Tema 1.400)"),
    ]),
    p("Segundo o STF e o STJ, a **quantidade e a natureza** da droga podem ser usadas para modular a fração da redução, mas não sozinhas para negar o "
      "benefício, e inquéritos ou ações em curso **não** bastam para afastar o privilégio (STJ, Tema 1.139). A condição de **“mula”** do tráfico "
      "internacional, por si só, não impede o privilégio."),

    h2("4. Outros crimes e causas de aumento"),
    tb(["Artigo", "Crime e pena"], [0.12, 0.88], [
        ("**34**", "Maquinário, aparelho ou instrumento destinado à fabricação de drogas: reclusão de **3 a 10 anos**"),
        ("**35**", "**Associação para o tráfico**: associarem-se **2 ou mais pessoas** para praticar, **reiteradamente ou não**, os crimes dos arts. 33, caput e "
         "§ 1º, e 34: reclusão de **3 a 10 anos**. Exige **estabilidade e permanência** (não basta o concurso eventual). **Não é hediondo**"),
        ("**36**", "**Financiar ou custear** o tráfico: reclusão de **8 a 20 anos**"),
        ("**37**", "Colaborar como **informante** com grupo ou associação destinados ao tráfico: reclusão de **2 a 6 anos**"),
        ("**38**", "Prescrever ou ministrar **culposamente** drogas em dose excessiva ou desnecessária: detenção de 6 meses a 2 anos"),
        ("**39**", "Conduzir **embarcação ou aeronave** após o consumo de drogas, expondo a dano potencial: detenção de 6 meses a 3 anos e apreensão "
         "(veículo automotor terrestre: crime do CTB, art. 306)"),
    ]),
    p("**Art. 40**: as penas dos arts. 33 a 37 aumentam de **1/6 a 2/3** se: (I) a **transnacionalidade** for evidente; (II) o agente praticar o crime "
      "**prevalecendo-se de função pública** ou no desempenho de missão de educação, guarda ou vigilância; (III) a infração ocorrer **nas dependências ou "
      "imediações** de estabelecimentos prisionais, de ensino, hospitalares, de entidades estudantis, sociais, culturais, recreativas, esportivas, de "
      "locais de trabalho coletivo, de recintos de espetáculos, de serviços de tratamento de dependentes, de unidades militares ou policiais, ou em "
      "**transportes públicos**; (IV) for praticado com **violência, grave ameaça, emprego de arma de fogo** ou processo de intimidação difusa ou "
      "coletiva; (V) houver tráfico **entre Estados** ou entre estes e o DF; (VI) envolver ou visar **criança ou adolescente** ou quem tenha capacidade "
      "de entendimento diminuída; (VII) o agente **financiar ou custear** o crime."),
    bl("Para a interestadualidade, **não** é preciso que a droga **cruze** a divisa: basta a prova de que se destinava a outro Estado (Súmula 587 do STJ).",
       "**Art. 40-A** (Lei 15.358/2026): as penas dos arts. 33 a 37 são aplicadas **em dobro** quando o crime for praticado por integrante de "
       "**organização criminosa ultraviolenta, grupo paramilitar ou milícia**; o uso de arma de fogo, nesse contexto, gera **concurso** com os crimes "
       "do Estatuto do Desarmamento."),

    h2("5. Regras penais e processuais"),
    bl("**Art. 44**: os crimes dos arts. 33, caput e § 1º, e 34 a 37 são **inafiançáveis** e insuscetíveis de **sursis, graça, indulto e anistia**. O "
       "STF declarou inconstitucionais a vedação de **liberdade provisória** e de **substituição** por restritivas de direitos. Livramento condicional "
       "após **2/3**, vedado ao reincidente específico.",
       "O **tráfico** (art. 33, caput e § 1º) é **equiparado a hediondo** (CF, art. 5º, XLIII; Lei 8.072/1990, art. 2º); o **privilegiado**, não (SV 63).",
       "**Colaboração voluntária** (art. 41): redução de **1/3 a 2/3** para o indiciado ou acusado que colaborar na identificação dos coautores e na "
       "recuperação do produto do crime.",
       "**Art. 42**: na fixação da pena, a **natureza e a quantidade** da droga, a personalidade e a conduta social **preponderam** sobre o art. 59 do CP.",
       "**Inquérito** (art. 51): **30 dias** (preso) e **90 dias** (solto), podendo ser **duplicados**.",
       "**Laudo de constatação** preliminar da natureza e quantidade da droga basta para a **lavratura do auto de prisão em flagrante** e para o "
       "recebimento da denúncia; a condenação exige o **laudo definitivo**.",
       "**Procedimento**: denúncia em **10 dias**; **defesa prévia** em 10 dias **antes** do recebimento da denúncia.",
       "**Infiltração** de agentes e **ação controlada** (não atuação policial sobre os portadores de drogas) dependem de **autorização judicial**, ouvido "
       "o MP (art. 53).",
       "Veículos e bens usados no tráfico podem ser apreendidos e alienados cautelarmente, e o perdimento independe de habitualidade ou de "
       "modificação do veículo para esconder a droga (STF, Tema 647)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Usuário: sem prisão; maconha até 40 g ou 6 plantas: ilícito administrativo (presunção relativa).",
       "Tráfico: 5 a 15 anos; crime único com vários verbos; uso compartilhado: 6 meses a 1 ano.",
       "Privilégio: primário, bons antecedentes, sem dedicação e sem orcrim; não é hediondo (SV 63).",
       "Associação: 2 pessoas, estável, não hedionda.",
       "Aumentos: transnacional, interestadual (Súm. 587), escolas e transportes públicos; Lei 15.358: em dobro para facções."),
]

QUIZ = quiz([
    ("C", "Ao usuário de drogas flagrado com porção para consumo pessoal não se impõe prisão em flagrante.", "Art. 48, § 2º."),
    ("E", "O porte de cocaína para consumo pessoal deixou de ser crime após o julgamento do STF sobre o art. 28 da Lei de Drogas.",
     "A decisão alcançou só a maconha."),
    ("C", "Segundo o STF, presume-se usuário quem porta até 40 gramas de cannabis ou 6 plantas-fêmeas, presunção que admite prova em contrário.",
     "RE 635.659."),
    ("E", "A pena do art. 28 da Lei de Drogas pode ser convertida em detenção em caso de descumprimento.", "Não há pena de prisão."),
    ("C", "O crime de tráfico é de tipo misto alternativo, de modo que a prática de vários verbos no mesmo contexto configura crime único.", "Art. 33."),
    ("E", "Oferecer droga a amigo, eventualmente e sem lucro, para juntos a consumirem, é punido com as penas do tráfico.",
     "Uso compartilhado: detenção de 6 meses a 1 ano (§ 3º)."),
    ("C", "Vender droga a agente policial disfarçado configura crime, quando houver elementos de conduta criminal preexistente.", "Art. 33, § 1º, IV."),
    ("E", "O tráfico privilegiado exige apenas a primariedade do agente.", "Também bons antecedentes, sem dedicação e sem orcrim."),
    ("C", "Segundo a Súmula Vinculante 63, o tráfico privilegiado não configura crime hediondo.", "Aprovada em 2025."),
    ("E", "A associação para o tráfico exige, no mínimo, quatro pessoas.", "Bastam duas (art. 35)."),
    ("C", "A associação para o tráfico exige vínculo estável e permanente, não bastando o concurso eventual de agentes.", "Jurisprudência do STJ."),
    ("E", "A associação para o tráfico é crime equiparado a hediondo.", "Não é."),
    ("C", "A causa de aumento do tráfico interestadual dispensa a efetiva transposição da fronteira entre Estados.", "Súmula 587 do STJ."),
    ("E", "O tráfico praticado no interior de transporte público não está entre as causas de aumento da Lei de Drogas.", "Art. 40, III."),
    ("C", "Segundo a Lei 15.358/2026, as penas dos crimes dos arts. 33 a 37 da Lei de Drogas são aplicadas em dobro quando praticados por integrante de "
     "organização criminosa ultraviolenta, grupo paramilitar ou milícia.", "Art. 40-A."),
    ("E", "O laudo definitivo é indispensável para a lavratura do auto de prisão em flagrante por tráfico.", "Basta o laudo de constatação preliminar."),
    ("C", "Na Lei de Drogas, o inquérito deve ser concluído em 30 dias, se o indiciado estiver preso, prazo que pode ser duplicado.", "Art. 51."),
    ("E", "No procedimento da Lei de Drogas, a defesa prévia é apresentada após o recebimento da denúncia.", "Antes do recebimento."),
    ("C", "A natureza e a quantidade da droga preponderam sobre as circunstâncias do art. 59 do CP na fixação da pena.", "Art. 42."),
    ("E", "A ação controlada na Lei de Drogas dispensa autorização judicial, bastando comunicação ao juiz.", "Exige autorização (art. 53, II)."),
], 20)

SOURCES = ["Lei 11.343/2006, arts. 1º, 28 a 53 (com as Leis 13.964/2019 e 15.358/2026); STF: RE 635.659 (Tema 506), ADI 4274, Tema 647, Tema 1.400, "
           "Súmulas Vinculantes 59 e 63; STJ: Súmula 587 e Tema 1.139.", SRC_A]
