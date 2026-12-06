# -- coding: utf-8 --
"""Direito Processual Penal · Medidas assecuratórias — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:medidas-assecuratorias"

MATERIAL = material(
    "dpp-assecuratorias-02", "DPP", TOPIC, "aprofundado",
    "Medidas assecuratórias", "Direito Processual Penal · Medidas assecuratórias",
    "dpp_assecuratorias_aprofundado", "DPP_Medidas_Assecuratorias_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 125 a 144-A",
    ["Medidas", "assecuratórias"],
    ["Sequestro, hipoteca legal, arresto, alienação antecipada e uso de bens pelos órgãos de segurança pública,",
     "com 20 questões no estilo Cebraspe."],
    [("01", "Visão geral", "finalidade e diferença entre as medidas"),
     ("02", "Sequestro", "bens de origem ilícita, embargos e levantamento"),
     ("03", "Hipoteca legal e arresto", "bens lícitos para garantir a reparação"),
     ("04", "Destinação dos bens", "leilão, uso pelos órgãos e alienação antecipada"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Medidas assecuratórias — Direito Processual Penal",
    "Base: CPP, arts. 125 a 144-A; CP, art. 91.", 80)

THEORY = [
    exam("Como estudar este material",
         "A chave é separar a **origem do bem**: o **sequestro** recai sobre bens **adquiridos com o proveito do crime** (origem **ilícita**); a "
         "**hipoteca legal** e o **arresto** recaem sobre o **patrimônio lícito** do acusado, para garantir a **reparação do dano**, as custas e a multa. "
         "Decore também os prazos: **60 dias** para a ação penal após o sequestro e **15 dias** para inscrever a hipoteca após o arresto prévio."),

    h2("1. Visão geral"),
    tb(["Medida", "Recai sobre", "Requisito", "Finalidade"], [0.18, 0.30, 0.27, 0.25], [
        ("**Sequestro**", "Bens **imóveis ou móveis** adquiridos com os **proventos** da infração, ainda que transferidos a terceiro", "**Indícios veementes** da proveniência ilícita",
         "Perdimento em favor da União e reparação"),
        ("**Hipoteca legal**", "**Imóveis** do acusado (patrimônio lícito)", "**Certeza da infração** e **indícios suficientes** de autoria", "Reparação do dano"),
        ("**Arresto**", "Imóvel (prévio à hipoteca) ou **móveis penhoráveis**", "Os mesmos da hipoteca", "Garantir a hipoteca ou suprir a falta de imóveis"),
    ]),

    h2("2. Sequestro (arts. 125 a 133-A)"),
    bl("Cabe o sequestro dos **bens imóveis** adquiridos com os proventos da infração, **ainda que já transferidos a terceiro** (art. 125), e também dos "
       "**bens móveis** quando não couber a busca e apreensão (art. 132).",
       "Basta a existência de **indícios veementes** da proveniência ilícita dos bens (art. 126).",
       "Pode ser decretado **em qualquer fase do processo** ou **ainda antes** de oferecida a denúncia ou queixa, a requerimento do **MP** ou do **ofendido**, "
       "ou mediante **representação da autoridade policial** (art. 127). O texto do art. 127 ainda menciona a decretação **de ofício**, ponto que se discute após "
       "o sistema acusatório do art. 3º-A.",
       "Realizado o sequestro, o juiz manda **inscrevê-lo no registro de imóveis** (art. 128).",
       "Cabem **embargos**: do **terceiro** (art. 129), do **acusado**, sob o fundamento de que os bens não foram adquiridos com os proventos do crime, e do "
       "**terceiro de boa-fé** que adquiriu o bem a **título oneroso** (art. 130). Esses embargos só são julgados **depois do trânsito em julgado** da sentença "
       "condenatória."),
    tb(["Levantamento do sequestro (art. 131)", ""], [0.6, 0.4], [
        ("A ação penal **não for intentada** no prazo de **60 dias**, contado da conclusão da diligência", "Inciso I"),
        ("O **terceiro** a quem os bens foram transferidos prestar **caução**", "Inciso II"),
        ("For julgada **extinta a punibilidade** ou **absolvido** o réu, por sentença transitada em julgado", "Inciso III"),
    ]),
    bl("**Transitada em julgado a condenação**, o juiz determina a **avaliação e a venda em leilão público** dos bens cujo perdimento foi decretado (art. 133). O "
       "que não couber ao lesado ou ao terceiro de boa-fé vai para o **Fundo Penitenciário Nacional**, salvo previsão diversa em lei especial.",
       "**Uso pelos órgãos públicos** (art. 133-A, Pacote Anticrime): o juiz pode autorizar, constatado o **interesse público**, o uso de bem sequestrado, "
       "apreendido ou sujeito a medida assecuratória pelos **órgãos de segurança pública** do art. 144 da CF, do sistema prisional e socioeducativo, da "
       "Força Nacional e do Instituto Geral de Perícias. Tem **prioridade** o órgão que participou da investigação ou da repressão."),
    key("CP, art. 91, §§ 1º e 2º",
        "Se o produto ou o proveito do crime **não forem encontrados** ou estiverem no exterior, a perda pode recair sobre **bens ou valores equivalentes**, e "
        "as medidas assecuratórias podem abranger esses bens equivalentes."),

    h2("3. Hipoteca legal e arresto (arts. 134 a 144)"),
    bl("A **hipoteca legal** sobre os imóveis do acusado pode ser requerida pelo **ofendido** em qualquer fase do processo, desde que haja **certeza da "
       "infração** e **indícios suficientes da autoria** (art. 134).",
       "O **arresto do imóvel** pode ser decretado **de início**, antes da hipoteca, mas é **revogado** se, em **15 dias**, não for promovido o processo de "
       "inscrição da hipoteca legal (art. 136).",
       "Se o responsável **não possuir imóveis** ou os possuir de valor **insuficiente**, podem ser arrestados **bens móveis suscetíveis de penhora** (art. 137).",
       "O **MP** promove as medidas se houver interesse da **Fazenda Pública** ou se o ofendido for **pobre** e o requerer (art. 142).",
       "O arresto é **levantado** e a hipoteca **cancelada** se o réu for **absolvido** ou julgada **extinta a punibilidade**, por sentença irrecorrível "
       "(art. 141).",
       "Passada em julgado a condenação, os autos de hipoteca ou arresto são remetidos ao **juízo cível** (art. 143), onde se executa a reparação."),
    trap("Pegadinha: sequestro x arresto",
         "Bem comprado **com o dinheiro do crime** → **sequestro**. Bem **lícito** do acusado, para garantir a indenização → **hipoteca** (imóvel) ou "
         "**arresto** (móvel ou imóvel, provisoriamente). A banca troca os nomes."),

    h2("4. Alienação antecipada (art. 144-A)"),
    bl("O juiz determina a **alienação antecipada** para preservar o valor dos bens sujeitos a qualquer grau de **deterioração ou depreciação**, ou quando "
       "houver **dificuldade para sua manutenção**.",
       "O leilão é feito **preferencialmente por meio eletrônico**; os bens são vendidos pelo valor da **avaliação judicial** ou por valor maior.",
       "Não alcançado esse valor, faz-se **novo leilão em até 10 dias**, e os bens podem ser vendidos por valor **não inferior a 80%** da avaliação.",
       "O valor apurado fica **depositado em conta vinculada ao juízo** até a decisão final do processo."),

    h2("5. Como o Cebraspe cobra"),
    bl("Sequestro: origem **ilícita**; hipoteca e arresto: patrimônio **lícito**.",
       "Sequestro exige **indícios veementes**; hipoteca exige **certeza da infração** e **indícios suficientes** de autoria.",
       "Sequestro pode ser decretado **antes da denúncia**; levantado se a ação não vier em **60 dias**.",
       "Arresto prévio: hipoteca em **15 dias**, sob pena de revogação.",
       "Embargos do acusado e do terceiro de boa-fé: julgados só **após o trânsito**.",
       "Segundo leilão na alienação antecipada: **mínimo de 80%**."),
]

QUIZ = quiz([
    ("C", "Cabe o sequestro dos bens imóveis adquiridos pelo indiciado com os proventos da infração, ainda que já tenham sido transferidos a terceiro.", "Art. 125."),
    ("E", "Para a decretação do sequestro, exige-se prova cabal da origem ilícita dos bens.", "Bastam indícios veementes (art. 126)."),
    ("C", "O sequestro pode ser decretado antes de oferecida a denúncia, inclusive mediante representação da autoridade policial.", "Art. 127."),
    ("E", "O sequestro será levantado se a ação penal não for intentada no prazo de trinta dias, contado da data em que ficar concluída a diligência.",
     "Sessenta dias (art. 131, I)."),
    ("C", "O sequestro será levantado se o terceiro a quem os bens foram transferidos prestar caução.", "Art. 131, II."),
    ("E", "Os embargos opostos pelo terceiro de boa-fé que adquiriu o bem a título oneroso devem ser julgados antes da sentença condenatória.",
     "Só após o trânsito em julgado da condenação (art. 130, parágrafo único)."),
    ("C", "Os bens móveis adquiridos com os proventos da infração podem ser sequestrados quando não for cabível a busca e apreensão.", "Art. 132."),
    ("E", "A hipoteca legal recai sobre os bens adquiridos com o proveito do crime.", "Recai sobre o patrimônio lícito; o bem de origem ilícita é objeto de sequestro."),
    ("C", "A hipoteca legal pode ser requerida pelo ofendido em qualquer fase do processo, desde que haja certeza da infração e indícios suficientes da autoria.", "Art. 134."),
    ("E", "O arresto prévio do imóvel subsistirá até o fim do processo, ainda que não promovida a inscrição da hipoteca legal.", "É revogado se em 15 dias não for promovida (art. 136)."),
    ("C", "Se o acusado não possuir imóveis, podem ser arrestados bens móveis suscetíveis de penhora.", "Art. 137."),
    ("C", "O Ministério Público promoverá a hipoteca legal e o arresto se houver interesse da Fazenda Pública ou se o ofendido for pobre e o requerer.", "Art. 142."),
    ("E", "A absolvição do réu não interfere no arresto, que permanece até a execução cível.", "O arresto é levantado (art. 141)."),
    ("C", "Transitada em julgado a sentença condenatória, os autos de hipoteca ou arresto serão remetidos ao juízo cível.", "Art. 143."),
    ("E", "Após o trânsito em julgado da condenação, os bens cujo perdimento foi decretado são doados a entidades assistenciais.", "Avaliação e leilão (art. 133)."),
    ("C", "O juiz pode autorizar, constatado o interesse público, a utilização de bem sequestrado pelos órgãos de segurança pública.", "Art. 133-A."),
    ("E", "Na utilização de bens sequestrados, não há preferência entre os órgãos de segurança pública.", "Prioridade para o órgão que participou da investigação (art. 133-A, § 1º)."),
    ("C", "A alienação antecipada destina-se a preservar o valor de bens sujeitos a deterioração ou depreciação ou de difícil manutenção.", "Art. 144-A."),
    ("E", "Na alienação antecipada, não alcançado o valor da avaliação, os bens podem ser vendidos no segundo leilão por qualquer preço.", "Não inferior a 80% (art. 144-A, § 2º)."),
    ("C", "Não encontrado o produto do crime, a perda pode recair sobre bens ou valores equivalentes, que podem ser alcançados por medidas assecuratórias.", "CP, art. 91, §§ 1º e 2º."),
], 20)

SOURCES = ["CPP, arts. 125 a 144-A; CP, art. 91.", SRC_A]
