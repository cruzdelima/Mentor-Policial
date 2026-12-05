# -- coding: utf-8 --
"""Legislação Penal Especial · Juizados Especiais Criminais (Lei 9.099/1995) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-09"

MATERIAL = material(
    "lpe-jecrim-02", "LPE", TOPIC, "aprofundado",
    "Juizados Especiais Criminais (Lei 9.099/1995)", "Legislação Penal Especial · Juizados",
    "lpe_juizados_criminais_aprofundado", "LPE_Juizados_Especiais_Criminais_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 9.099/1995",
    ["Juizados Especiais", "Criminais"],
    ["Infração de menor potencial ofensivo, termo circunstanciado, composição civil, transação penal, procedimento sumaríssimo",
     "e suspensão condicional do processo, com súmulas, em 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Conceitos e princípios", "menor potencial ofensivo, competência e critérios"),
     ("02", "Fase policial", "termo circunstanciado e a vedação do flagrante"),
     ("03", "Audiência preliminar", "composição civil dos danos e transação penal"),
     ("04", "Procedimento sumaríssimo", "denúncia oral, audiência, recursos e Turma Recursal"),
     ("05", "Suspensão condicional do processo", "art. 89 e súmulas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 9.099/1995 (Juizados Especiais Criminais) — Legislação Penal Especial",
    "Base: CF, art. 98, I; Lei 9.099/1995, arts. 60 a 92; Lei 10.259/2001; súmulas do STF e do STJ.", 110)

THEORY = [
    exam("Como estudar este material",
         "Para o policial rodoviário, a Lei 9.099 aparece na lavratura do **termo circunstanciado** (lesão culposa leve sem os agravantes do CTB, "
         "desacato, ameaça). O Cebraspe cobra o **conceito** de menor potencial ofensivo (pena máxima de **2 anos**), as **vedações** da transação e os "
         "requisitos da **suspensão condicional do processo** (pena **mínima** de até **1 ano**)."),

    h2("1. Conceitos e princípios"),
    key("Art. 61",
        "Consideram-se **infrações penais de menor potencial ofensivo** as **contravenções penais** e os **crimes** a que a lei comine **pena máxima não "
        "superior a 2 anos**, cumulada ou não com multa (inclusive os que tenham procedimento especial)."),
    bl("**Critérios** (art. 62): **oralidade, simplicidade, informalidade, economia processual e celeridade**, buscando, sempre que possível, a **reparação "
       "dos danos** sofridos pela vítima e a aplicação de **pena não privativa de liberdade**.",
       "**Competência territorial** (art. 63): o lugar em que foi **praticada** a infração (teoria da **atividade**).",
       "**Conexão** com crime comum: os processos podem ser reunidos no juízo comum ou no júri, observados os institutos da **transação** e da "
       "**composição civil** (art. 60, parágrafo único).",
       "**Não se aplica**: aos crimes de **violência doméstica e familiar contra a mulher** (Lei 11.340/2006, art. 41) e no âmbito da **Justiça Militar** "
       "(art. 90-A).",
       "**Juizados Federais** (Lei 10.259/2001): mesmo conceito de menor potencial ofensivo para os crimes da competência federal."),

    h2("2. Fase policial: termo circunstanciado"),
    bl("A **autoridade policial** que tomar conhecimento da ocorrência lavra **termo circunstanciado** (TCO) e o encaminha **imediatamente** ao Juizado, com "
       "o autor do fato e a vítima, providenciando as requisições dos exames periciais necessários (art. 69). **Não** se instaura inquérito.",
       "Ao autor do fato que, após a lavratura do termo, for **imediatamente encaminhado** ao Juizado ou assumir o **compromisso** de a ele comparecer, **não "
       "se imporá prisão em flagrante**, nem se exigirá **fiança** (art. 69, parágrafo único). Se recusar o compromisso, lavra-se o auto de prisão.",
       "Em caso de violência doméstica (não contra a mulher, que segue a Lei Maria da Penha), o juiz pode determinar o **afastamento do lar** como cautelar.",
       "O STF entende que a lavratura do TCO **não** é atividade privativa da polícia judiciária: pode ser feita por outros órgãos de segurança, como a "
       "**PM** e a **PRF**, conforme a regulamentação (ADI 3807 e outras).",
       "No CTB, a lesão corporal culposa no trânsito segue a Lei 9.099, **salvo** se o condutor estiver sob efeito de **álcool**, participando de **racha** ou "
       "a **50 km/h** acima da velocidade máxima: nesses casos, instaura-se **inquérito** (CTB, art. 291, §§ 1º e 2º)."),

    h2("3. Audiência preliminar"),
    tb(["Instituto", "Regras"], [0.24, 0.76], [
        ("**Composição civil dos danos** (arts. 72 a 74)", "Acordo entre autor e vítima sobre a **reparação**, homologado pelo juiz por sentença **irrecorrível**, "
         "com eficácia de **título executivo**. Nos crimes de **ação privada** ou **pública condicionada**, o acordo homologado acarreta a **renúncia** ao "
         "direito de queixa ou representação (extinção da punibilidade). Na ação **incondicionada**, não impede a ação penal"),
        ("**Representação** (art. 75)", "Sem acordo, a vítima pode representar **verbalmente** na audiência; se não o fizer, o prazo **decadencial** continua "
         "correndo"),
        ("**Transação penal** (art. 76)", "Havendo representação (ou sendo a ação incondicionada), e não sendo caso de arquivamento, o **MP** pode propor a "
         "**aplicação imediata** de pena **restritiva de direitos** ou **multa**"),
    ]),
    bl("**Vedações da transação** (art. 76, § 2º): (I) autor **condenado**, pela prática de **crime**, à **pena privativa de liberdade**, por sentença "
       "definitiva; (II) ter sido **beneficiado** anteriormente, no prazo de **5 anos**, por transação; (III) antecedentes, conduta social, personalidade, "
       "motivos e circunstâncias não indicarem ser suficiente a medida.",
       "**Efeitos**: a pena aplicada na transação **não gera reincidência**, é registrada **apenas** para impedir novo benefício em 5 anos, **não consta** de "
       "certidão de antecedentes e **não tem efeitos civis** (§§ 4º e 6º).",
       "**Súmula Vinculante 35**: a homologação da transação **não faz coisa julgada material**; descumpridas suas cláusulas, retoma-se a situação "
       "anterior, possibilitando ao MP a continuidade da persecução (denúncia ou requisição de inquérito).",
       "Da sentença que homologa a transação cabe **apelação** (art. 76, § 5º)."),

    h2("4. Procedimento sumaríssimo"),
    bl("Sem transação, o MP oferece **denúncia oral** (art. 77), dispensado o inquérito; o exame de corpo de delito pode ser suprido por **boletim médico** "
       "ou prova equivalente. Se o caso for **complexo**, as peças vão ao **juízo comum** (§ 2º).",
       "**Citação**: pessoal, no próprio Juizado ou por mandado. **Não** se admite citação por **edital**: não encontrado o acusado, o processo segue para o "
       "**juízo comum** (art. 66, parágrafo único).",
       "**Audiência de instrução e julgamento** (art. 81): **defesa preliminar oral**, **recebimento** ou não da denúncia, oitiva da vítima e das testemunhas, "
       "**interrogatório** (ao final), **debates orais** e **sentença**, que dispensa relatório.",
       "**Recursos**: **apelação** em **10 dias**, já com as **razões**, julgada por **Turma Recursal** de juízes de primeiro grau (art. 82); **embargos de "
       "declaração** em **5 dias** (art. 83). Contra decisão de Turma Recursal não cabe recurso especial ao STJ (Súmula 203 do STJ), mas cabe recurso "
       "extraordinário ao STF (Súmula 640 do STF)."),

    h2("5. Suspensão condicional do processo (art. 89)"),
    p("Nos crimes em que a **pena mínima** cominada for **igual ou inferior a 1 ano**, abrangidos **ou não** pela Lei 9.099, o MP, ao oferecer a denúncia, "
      "pode propor a suspensão do processo por **2 a 4 anos**, desde que o acusado **não esteja sendo processado** nem tenha sido **condenado** por **outro "
      "crime**, presentes os requisitos do **sursis** (CP, art. 77)."),
    bl("**Condições obrigatórias** (§ 1º): **reparação do dano**, salvo impossibilidade; **proibição de frequentar** determinados lugares; **proibição de "
       "ausentar-se da comarca** sem autorização do juiz; **comparecimento pessoal e obrigatório** a juízo, **mensalmente**. O juiz pode impor outras.",
       "**Revogação obrigatória**: se o beneficiário vier a ser **processado por outro crime** ou não efetuar, sem motivo justificado, a **reparação** do dano. "
       "**Facultativa**: se for processado por **contravenção** ou descumprir **qualquer outra condição**.",
       "**Prescrição** não corre durante a suspensão. Expirado o prazo **sem revogação**, o juiz declara **extinta a punibilidade**.",
       "**Súmula 723 do STF** e **243 do STJ**: no **crime continuado** e no **concurso** de crimes, considera-se a pena mínima com o **aumento mínimo** ou "
       "a **soma**: se ultrapassar 1 ano, não cabe.",
       "**Súmula 696 do STF**: se o MP se recusar a propor e o juiz discordar, remete a questão ao **Procurador-Geral** (art. 28 do CPP, por analogia).",
       "**Súmula 337 do STJ**: cabe a suspensão na **desclassificação** do crime e na **procedência parcial** da pretensão punitiva."),
    trap("Pegadinha",
         "Transação: pena **máxima** até **2 anos** (menor potencial ofensivo). Suspensão do processo: pena **mínima** até **1 ano**, para qualquer crime. "
         "Não confunda as **vedações** de 5 anos (transação) com os requisitos da suspensão (não estar sendo processado nem ter sido condenado)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Menor potencial: contravenções e crimes com pena máxima até 2 anos.",
       "TCO e compromisso de comparecer: sem flagrante e sem fiança.",
       "Composição civil homologada: renúncia na ação privada e na condicionada.",
       "Transação: não gera reincidência; SV 35; vedada a quem a obteve nos 5 anos anteriores.",
       "Suspensão: pena mínima até 1 ano; 2 a 4 anos; não se aplica à violência doméstica contra a mulher."),
]

QUIZ = quiz([
    ("C", "Consideram-se infrações de menor potencial ofensivo as contravenções e os crimes com pena máxima não superior a 2 anos.", "Art. 61."),
    ("E", "Os crimes com procedimento especial estão excluídos do conceito de menor potencial ofensivo.", "Incluem-se, pela redação atual do art. 61."),
    ("C", "A competência do Juizado Especial Criminal é determinada pelo lugar em que foi praticada a infração.", "Art. 63."),
    ("E", "Nas infrações de menor potencial ofensivo, a autoridade policial deve instaurar inquérito policial.", "Lavra termo circunstanciado."),
    ("C", "Ao autor do fato que assumir o compromisso de comparecer ao Juizado não se imporá prisão em flagrante nem se exigirá fiança.", "Art. 69."),
    ("E", "A lavratura do termo circunstanciado é atividade privativa da polícia judiciária, segundo o STF.", "Outros órgãos podem lavrar."),
    ("C", "Na ação penal pública condicionada, o acordo de composição civil homologado acarreta a renúncia ao direito de representação.", "Art. 74."),
    ("E", "A sentença que homologa a composição civil dos danos é recorrível por apelação.", "É irrecorrível."),
    ("C", "A transação penal não é cabível se o autor tiver sido beneficiado pelo mesmo instituto nos 5 anos anteriores.", "Art. 76, § 2º, II."),
    ("E", "A pena aplicada em transação penal gera reincidência.", "Não gera (§ 4º)."),
    ("C", "Segundo a Súmula Vinculante 35, descumpridas as cláusulas da transação, o MP pode retomar a persecução penal.", "Não faz coisa julgada material."),
    ("E", "Não sendo encontrado o acusado no Juizado, procede-se à sua citação por edital.", "Remete-se ao juízo comum."),
    ("C", "No procedimento sumaríssimo, a apelação deve ser interposta em 10 dias, já acompanhada das razões.", "Art. 82."),
    ("E", "Contra acórdão de Turma Recursal cabe recurso especial ao STJ.", "Súmula 203 do STJ."),
    ("C", "A suspensão condicional do processo é cabível nos crimes com pena mínima igual ou inferior a 1 ano, ainda que não sejam de menor potencial "
     "ofensivo.", "Art. 89."),
    ("E", "O período de prova da suspensão condicional do processo varia de 1 a 2 anos.", "2 a 4 anos."),
    ("C", "Será revogada obrigatoriamente a suspensão se o beneficiário vier a ser processado por outro crime.", "Art. 89, § 3º."),
    ("E", "Durante a suspensão condicional do processo, corre normalmente o prazo prescricional.", "A prescrição não corre (§ 6º)."),
    ("C", "Segundo o STJ, a suspensão condicional do processo não cabe quando a soma das penas mínimas, no concurso de crimes, ultrapassar 1 ano.",
     "Súmula 243."),
    ("E", "A Lei 9.099/1995 aplica-se aos crimes praticados com violência doméstica e familiar contra a mulher, se a pena máxima for de até 2 anos.",
     "Art. 41 da Lei Maria da Penha."),
], 20)

SOURCES = ["CF, art. 98, I; Lei 9.099/1995, arts. 60 a 92; Lei 10.259/2001; CTB, art. 291; Lei 11.340/2006, art. 41; Súmulas Vinculante 35, 640, 696 e "
           "723 do STF; Súmulas 203, 243 e 337 do STJ; STF, ADI 3807.", SRC_A]
