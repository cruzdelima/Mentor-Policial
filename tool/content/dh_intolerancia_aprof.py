# -- coding: utf-8 --
"""Direitos Humanos · Declaração sobre a Eliminação de Todas as Formas de Intolerância Religiosa (ONU, 1981) — APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:declaracao-sobre-a-eliminacao-da-intolerancia-re"

MATERIAL = material(
    "dh-intolerancia-02", "DH", TOPIC, "aprofundado",
    "Declaração sobre a eliminação da intolerância religiosa (ONU, 1981)", "Direitos Humanos · Sistema global",
    "direitos_humanos_intolerancia_aprofundado", "Direitos_Humanos_Intolerancia_Religiosa_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Declaração de 1981",
    ["Intolerância religiosa", "Declaração da ONU de 1981"],
    ["Declaração sobre a Eliminação de Todas as Formas de Intolerância e Discriminação Fundadas",
     "na Religião ou nas Convicções, com 20 questões no estilo Cebraspe."],
    [("01", "Origem e natureza", "Resolução 36/55 da ONU e força jurídica"),
     ("02", "Liberdade religiosa", "conteúdo do art. 1º e limites admitidos"),
     ("03", "Discriminação e deveres", "conceito, gravidade e medidas dos Estados"),
     ("04", "Família e criança", "educação religiosa e interesse superior da criança"),
     ("05", "Liberdades do art. 6º e direito brasileiro", "culto, ensino, publicações e a Constituição"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Declaração sobre a eliminação da intolerância religiosa (ONU, 1981) — Direitos Humanos",
    "Base: Resolução 36/55 da Assembleia Geral da ONU (25/11/1981); DUDH, art. 18; PIDCP, art. 18; CF, art. 5º, VI a VIII.", 70)

THEORY = [
    exam("Como estudar este material",
         "Texto curto, de **8 artigos**. A banca cobra a **letra**: o que a liberdade religiosa compreende (art. 1º), os **únicos limites** "
         "admitidos, o conceito de **intolerância e discriminação** (art. 2º), os direitos dos **pais** e o **interesse superior da criança** "
         "(art. 5º) e a lista de liberdades do **art. 6º**. Lembre: é **declaração** (soft law), não tratado."),

    h2("1. Origem e natureza"),
    bl("Proclamada pela **Assembleia Geral da ONU** pela **Resolução 36/55**, de **25 de novembro de 1981**.",
       "Nome completo: **Declaração sobre a Eliminação de Todas as Formas de Intolerância e Discriminação Fundadas na Religião ou nas "
       "Convicções**.",
       "É uma **declaração**: **não** tem força vinculante de tratado nem exige ratificação; serve de **diretriz** e de parâmetro de "
       "interpretação. Desenvolve o art. 18 da **DUDH** e o art. 18 do **PIDCP**.",
       "O preâmbulo afirma que a religião ou a convicção é, para quem a professa, **elemento fundamental** de sua concepção de vida, e que o "
       "desprezo e a violação dos direitos humanos, em especial da liberdade religiosa, causaram, direta ou indiretamente, **guerras e grandes "
       "sofrimentos**."),

    h2("2. Liberdade de religião e de convicção (art. 1º)"),
    key("Conteúdo",
        "Toda pessoa tem direito à **liberdade de pensamento, de consciência e de religião**. Esse direito inclui a liberdade de **ter uma "
        "religião ou qualquer convicção de sua escolha** e de **manifestá-la**, **individual ou coletivamente**, **em público ou em particular**, "
        "mediante o **culto**, a **observância**, a **prática** e o **ensino**. Ninguém será objeto de **coação** capaz de limitar sua liberdade "
        "de ter a religião ou a convicção de sua escolha."),
    key("Únicos limites (art. 1º, 3)",
        "A liberdade de **manifestar** a religião ou as convicções estará sujeita **unicamente** às limitações **prescritas na lei** e que sejam "
        "**necessárias** para proteger a **segurança, a ordem, a saúde ou a moral públicas** ou os **direitos e liberdades fundamentais dos "
        "demais**."),
    trap("Pegadinha: o que pode ser limitado",
         "Só a **manifestação** da crença admite limites, e apenas por **lei**. A liberdade de **ter** uma religião ou convicção (foro íntimo) não "
         "admite coação. A Declaração protege também as **convicções não religiosas** (ateísmo, agnosticismo)."),

    h2("3. Discriminação e deveres dos Estados"),
    bl("Ninguém será objeto de discriminação por motivos de religião ou convicções por parte de **qualquer Estado, instituição, grupo de pessoas ou "
       "particulares** (art. 2º, 1).",
       "**Intolerância e discriminação** baseadas na religião ou nas convicções são toda **distinção, exclusão, restrição ou preferência** "
       "fundada na religião ou nas convicções que tenha por **fim ou efeito** abolir ou restringir o reconhecimento, o gozo e o exercício, em "
       "**igualdade**, dos direitos humanos e liberdades fundamentais (art. 2º, 2).",
       "A discriminação por religião ou convicção constitui **ofensa à dignidade humana** e **negação dos princípios da Carta das Nações Unidas**, "
       "devendo ser condenada como violação dos direitos proclamados na DUDH e como **obstáculo às relações amistosas e pacíficas** entre as "
       "nações (art. 3º).",
       "Os Estados adotarão **medidas eficazes** para prevenir e eliminar essa discriminação em **todas as esferas da vida civil, econômica, "
       "política, social e cultural**, e farão todos os esforços para **promulgar ou derrogar leis**, quando necessário, para proibir a "
       "discriminação (art. 4º)."),

    h2("4. Família, pais e criança (art. 5º)"),
    bl("Os **pais** ou tutores legais têm direito de organizar a **vida familiar** conforme sua religião ou convicções, tendo em conta a "
       "**educação moral** que considerem devida.",
       "Toda criança gozará do direito de ter acesso à **educação religiosa** de acordo com os desejos dos pais, e **não será obrigada** a "
       "receber ensino religioso **contrário aos desejos** dos pais ou tutores, sendo **princípio diretor** o **interesse superior da criança**.",
       "A criança será protegida de toda discriminação religiosa e educada em espírito de **compreensão, tolerância e amizade** entre os povos, "
       "de **paz** e de **fraternidade universal**.",
       "Se a criança não estiver sob os cuidados dos pais nem de tutores, levam-se em conta os **desejos por eles expressos** ou outra prova de "
       "sua vontade.",
       "A prática da religião ou convicção **não deve prejudicar a saúde física ou mental** nem o **desenvolvimento integral** da criança."),

    h2("5. Liberdades do art. 6º e direito brasileiro"),
    tb(["A liberdade religiosa compreende (art. 6º)", ""], [0.5, 0.5], [
        ("**Praticar o culto** e fazer reuniões, e manter **lugares** para esses fins", "**Ensinar** a religião em lugares aptos"),
        ("Fundar e manter instituições de **beneficência ou humanitárias**", "**Solicitar e receber contribuições** voluntárias"),
        ("Confeccionar e utilizar **artigos e materiais** dos ritos e costumes", "**Capacitar, nomear, eleger** ou designar **dirigentes**"),
        ("**Escrever, publicar e difundir** publicações", "Observar **dias de descanso** e celebrar **festividades** e cerimônias"),
        ("—", "**Comunicar-se** com indivíduos e comunidades, nos planos **nacional e internacional**"),
    ]),
    bl("Os direitos da Declaração devem ser concedidos na **legislação nacional**, de modo que todos possam deles desfrutar na prática (art. 7º).",
       "Nada na Declaração restringe ou derroga direito definido na **DUDH** ou nos **Pactos Internacionais** (art. 8º).",
       "Na **Constituição**: é inviolável a **liberdade de consciência e de crença**, assegurado o livre exercício dos **cultos** e a proteção dos "
       "**locais de culto e suas liturgias** (art. 5º, VI); assistência religiosa nas entidades de **internação coletiva** (VII); ninguém será "
       "privado de direitos por motivo de crença, salvo se a invocar para eximir-se de **obrigação legal a todos imposta** e recusar-se a cumprir "
       "**prestação alternativa** (VIII). O Estado é **laico** (art. 19, I).",
       "O **ensino religioso** nas escolas públicas de ensino fundamental é de **matrícula facultativa** (CF, art. 210, § 1º); o STF admitiu o "
       "modelo **confessional** (ADI 4.439).",
       "O **Dia Nacional de Combate à Intolerância Religiosa** é **21 de janeiro** (Lei 11.635/2007). Praticar, induzir ou incitar discriminação "
       "por **religião** é crime da **Lei 7.716/1989**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Natureza**: Resolução **36/55**, de **1981**; declaração, **não** tratado.",
       "**Abrangência**: religião **ou convicção**, inclusive não religiosa; manifestação individual ou coletiva, pública ou privada.",
       "**Limites**: só por **lei**, se **necessários** à segurança, ordem, saúde, moral públicas ou direitos alheios.",
       "**Discriminação**: por **Estado, instituição, grupo ou particular**; é ofensa à **dignidade humana**.",
       "**Criança**: educação religiosa conforme os **pais**; ninguém forçado a ensino contrário; princípio diretor: **interesse superior**."),
]

QUIZ = quiz([
    ("C", "A Declaração sobre a Eliminação de Todas as Formas de Intolerância e Discriminação Fundadas na Religião ou nas Convicções foi proclamada pela Assembleia Geral da ONU em 1981.",
     "Resolução 36/55."),
    ("E", "A Declaração de 1981 é tratado internacional que exige ratificação dos Estados.",
     "É declaração da Assembleia Geral, sem força vinculante de tratado."),
    ("C", "A liberdade religiosa inclui manifestar a religião individual ou coletivamente, em público ou em particular.",
     "Art. 1º, 1."),
    ("E", "A Declaração protege apenas as crenças religiosas, e não as convicções não religiosas.",
     "Protege a religião e qualquer convicção."),
    ("C", "Ninguém será objeto de coação capaz de limitar a liberdade de ter a religião ou a convicção de sua escolha.",
     "Art. 1º, 2."),
    ("E", "A liberdade de manifestar a religião pode ser limitada por ato administrativo, por conveniência da Administração.",
     "Só por limitações prescritas na lei e necessárias (art. 1º, 3)."),
    ("C", "A liberdade de manifestar a religião pode sofrer limitações legais necessárias para proteger a saúde pública.",
     "Art. 1º, 3."),
    ("E", "A Declaração proíbe apenas a discriminação religiosa praticada pelo Estado.",
     "Também por instituições, grupos de pessoas e particulares (art. 2º, 1)."),
    ("C", "A discriminação por motivo de religião constitui ofensa à dignidade humana e negação dos princípios da Carta das Nações Unidas.",
     "Art. 3º."),
    ("E", "A Declaração dispensa os Estados de adotar ou revogar leis para combater a discriminação religiosa.",
     "Os Estados devem promulgar ou derrogar leis, quando necessário (art. 4º, 2)."),
    ("C", "Os pais têm direito de organizar a vida familiar conforme sua religião ou suas convicções.",
     "Art. 5º, 1."),
    ("E", "A criança pode ser obrigada a receber ensino religioso contrário aos desejos dos pais, se previsto no currículo escolar.",
     "Não será obrigada (art. 5º, 2)."),
    ("C", "O interesse superior da criança é o princípio diretor quanto à sua educação religiosa.",
     "Art. 5º, 2."),
    ("E", "A Declaração admite práticas religiosas que prejudiquem a saúde física da criança, se aceitas pelos pais.",
     "A prática não deve prejudicar a saúde física ou mental nem o desenvolvimento integral da criança (art. 5º, 5)."),
    ("C", "A liberdade religiosa compreende o direito de solicitar e receber contribuições voluntárias.",
     "Art. 6º, f."),
    ("E", "A Declaração não protege a comunicação de comunidades religiosas com fiéis de outros países.",
     "Protege a comunicação nos planos nacional e internacional (art. 6º, i)."),
    ("C", "Nada na Declaração de 1981 pode ser interpretado como restrição a direito definido na DUDH ou nos Pactos Internacionais.",
     "Art. 8º."),
    ("E", "No Brasil, o ensino religioso nas escolas públicas de ensino fundamental é de matrícula obrigatória.",
     "É de matrícula facultativa (CF, art. 210, § 1º)."),
    ("C", "Pela Constituição, ninguém será privado de direitos por motivo de crença religiosa, salvo se a invocar para eximir-se de obrigação legal a todos imposta e recusar-se a cumprir prestação alternativa.",
     "Art. 5º, VIII."),
    ("E", "O Dia Nacional de Combate à Intolerância Religiosa é 10 de dezembro.",
     "É 21 de janeiro (Lei 11.635/2007); 10 de dezembro é o Dia dos Direitos Humanos."),
], 20)

SOURCES = [
    "Declaração sobre a Eliminação de Todas as Formas de Intolerância e Discriminação Fundadas na Religião ou nas Convicções, Resolução 36/55 da AGNU (1981).",
    "Constituição Federal, arts. 5º, VI a VIII, 19, I, e 210, § 1º; Lei 11.635/2007; Lei 7.716/1989.",
    SRC_A,
]
