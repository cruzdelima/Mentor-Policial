# -- coding: utf-8 --
"""Direito Processual Penal · Inquérito policial — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-02"

MATERIAL = material(
    "dpp-inquerito-02", "DPP", TOPIC, "aprofundado",
    "Inquérito policial", "Direito Processual Penal · Investigação",
    "dpp_inquerito_aprofundado", "DPP_Inquerito_Policial_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 4º a 23",
    ["Inquérito", "policial"],
    ["Natureza e características, instauração, diligências, indiciamento, prazos (inclusive os das leis especiais",
     "e da Lei 15.358/2026), relatório, arquivamento e valor probatório, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e características", "administrativo, inquisitivo, sigiloso, escrito, dispensável"),
     ("02", "Instauração", "de ofício, requisição, requerimento, representação e flagrante"),
     ("03", "Diligências e indiciamento", "art. 6º, reprodução simulada e Lei 12.830/2013"),
     ("04", "Prazos", "CPP, Justiça Federal, Drogas e Lei Antifacção"),
     ("05", "Conclusão e arquivamento", "relatório, art. 28 segundo o STF e desarquivamento"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Inquérito policial — Direito Processual Penal",
    "Base: CPP, arts. 4º a 23 e 28; Lei 12.830/2013; Lei 15.358/2026, art. 5º; Súmula Vinculante 14; STF, ADIs 6298 e outras.", 140)

THEORY = [
    exam("Como estudar este material",
         "Para o policial, o inquérito é o assunto mais prático do Processo Penal, e a banca sabe disso. Os itens giram em torno das "
         "**características** (o delegado **não arquiva**; o IP é **dispensável**), das formas de **instauração** conforme o tipo de ação penal e dos "
         "**prazos**. Atenção ao novo prazo da Lei Antifacção (**90 e 270 dias**) e ao novo regime de **arquivamento** fixado pelo STF."),

    h2("1. Conceito e características"),
    p("O **inquérito policial** (IP) é o procedimento **administrativo**, presidido pelo **delegado de polícia**, que reúne elementos de **materialidade** e "
      "**autoria** de uma infração penal para subsidiar a ação penal. A **polícia judiciária** (Polícia Civil e Polícia Federal) o conduz (CF, art. 144, "
      "§§ 1º e 4º). A PRF **não** é polícia judiciária: faz o patrulhamento ostensivo das rodovias federais, prende em flagrante e encaminha à "
      "autoridade de polícia judiciária."),
    tb(["Característica", "Significado"], [0.24, 0.76], [
        ("**Administrativo**", "Não é processo: não há acusação nem partes; seus vícios, em regra, **não anulam** a ação penal"),
        ("**Inquisitivo**", "Sem contraditório pleno nem ampla defesa; o defensor pode, porém, acompanhar e requerer diligências"),
        ("**Escrito**", "Todas as peças reduzidas a escrito (art. 9º)"),
        ("**Sigiloso**", "O delegado assegura o sigilo necessário (art. 20). O advogado tem acesso aos elementos **já documentados** que digam respeito ao "
         "direito de defesa (**Súmula Vinculante 14**), não às diligências em andamento"),
        ("**Dispensável**", "A ação penal pode basear-se em outras peças de informação (art. 12, 27, 39, § 5º)"),
        ("**Oficioso** e **oficial**", "Nos crimes de ação pública incondicionada, instaura-se de ofício; conduzido por órgão oficial"),
        ("**Indisponível**", "A autoridade policial **não pode arquivar** os autos (art. 17)"),
        ("**Discricionário**", "O delegado escolhe as diligências conforme o caso (art. 14: pode indeferir as requeridas, salvo o exame de corpo de "
         "delito, art. 184)"),
    ]),
    bl("A **incomunicabilidade** do indiciado (art. 21) **não foi recepcionada** pela CF/1988 (art. 136, § 3º, IV veda até no estado de defesa).",
       "O MP também pode investigar por procedimento próprio (STF, RE 593.727), com controle judicial.",
       "Nas infrações de menor potencial ofensivo, lavra-se **termo circunstanciado** (Lei 9.099/1995, art. 69), não inquérito."),

    h2("2. Instauração (art. 5º)"),
    tb(["Ação penal", "Como se instaura o IP"], [0.3, 0.7], [
        ("**Pública incondicionada**", "**De ofício** (portaria); por **requisição** do MP (ou do juiz, segundo o texto do CPP, hoje criticado pelo sistema "
         "acusatório); a **requerimento** do ofendido (indeferido, cabe recurso ao chefe de polícia, § 2º); pelo **auto de prisão em flagrante**"),
        ("**Pública condicionada**", "Só com a **representação** do ofendido (ou **requisição** do Ministro da Justiça) (§ 4º)"),
        ("**Privada**", "Só a **requerimento** de quem tenha qualidade para ajuizar a queixa (§ 5º)"),
    ]),
    bl("**Delatio criminis**: qualquer pessoa pode comunicar crime de ação pública (§ 3º).",
       "**Denúncia anônima** (apócrifa) **não basta**, sozinha, para instaurar o IP: a polícia deve fazer **diligências preliminares** para verificar a "
       "procedência das informações (STF e STJ).",
       "A requisição do MP tem natureza de **ordem legal**: o delegado deve cumpri-la, salvo se manifestamente ilegal."),

    h2("3. Diligências e indiciamento"),
    p("Logo que tiver conhecimento do crime, a autoridade policial deverá (art. 6º): **dirigir-se ao local** e providenciar que não se alterem o estado "
      "e a conservação das coisas até a chegada dos **peritos**; **apreender** os objetos relacionados, **após liberados** pelos peritos; colher as "
      "provas; **ouvir o ofendido** e o **indiciado**; proceder a **reconhecimento** e **acareações**; determinar o **exame de corpo de delito**; "
      "**identificar** o indiciado pelo processo datiloscópico, se possível; averiguar a **vida pregressa**; e colher informação sobre a existência de "
      "**filhos** e de seu responsável."),
    bl("**Reprodução simulada** (art. 7º): permitida desde que não contrarie a **moralidade** ou a **ordem pública**. O investigado **não é obrigado** a "
       "participar.",
       "**Identificação criminal**: o civilmente identificado **não** será submetido a ela, salvo nas hipóteses da Lei 12.037/2009 (documento rasurado, "
       "conflitante, insuficiente, essencial às investigações por decisão judicial).",
       "**Indiciamento**: ato **privativo do delegado**, por despacho **fundamentado**, com análise técnico-jurídica do fato, indicando autoria, "
       "materialidade e circunstâncias (Lei 12.830/2013, art. 2º, § 6º). Nem o juiz nem o MP podem requisitar o indiciamento.",
       "**Requisição de dados** (arts. 13-A e 13-B): nos crimes de sequestro, tráfico de pessoas e outros, o delegado ou o MP podem requisitar "
       "**dados cadastrais** diretamente; a localização por sinais de celular (ERBs) depende, em regra, de **autorização judicial**.",
       "**Nota de culpa** e demais garantias do preso: ver o material de prisão em flagrante."),

    h2("4. Prazos para conclusão"),
    tb(["Regime", "Preso", "Solto"], [0.4, 0.3, 0.3], [
        ("**CPP** (art. 10)", "**10 dias** (prorrogável **uma vez** por até **15 dias** pelo juiz das garantias, art. 3º-B, § 2º)", "**30 dias** "
         "(prorrogáveis, se de difícil elucidação)"),
        ("**Justiça Federal** (Lei 5.010/1966, art. 66)", "**15 + 15** dias", "30 dias"),
        ("**Lei de Drogas** (Lei 11.343/2006, art. 51)", "**30 dias**", "**90 dias** (ambos **duplicáveis**)"),
        ("**Economia popular** (Lei 1.521/1951)", "10 dias", "10 dias"),
        ("**Lei Antifacção** (Lei 15.358/2026, art. 5º)", "**90 dias**", "**270 dias** (ambos prorrogáveis por **igual período**)"),
    ]),
    p("Na Lei Antifacção, o juiz decide as representações do delegado e os requerimentos do MP em **15 dias**, o MP opina em **5 dias** sobre a "
      "representação, e, nos casos urgentes, há prazo de 24 horas. O esgotamento do prazo **não** gera soltura automática do preso. No CPP, o prazo do "
      "preso conta-se a partir do dia em que se executar a ordem de prisão."),

    h2("5. Conclusão, arquivamento e valor probatório"),
    bl("**Relatório** (art. 10, § 1º): minucioso, sobre o que foi apurado, e enviado ao juiz competente (no regime do juiz das garantias, a "
       "comunicação é ao juízo e ao MP). O delegado **não** opina sobre o mérito da acusação, mas pode indicar testemunhas não inquiridas.",
       "**Devolução** (art. 16): o MP só pode requerer a volta do IP à polícia para **diligências imprescindíveis** ao oferecimento da denúncia.",
       "**Arquivamento** (art. 28, segundo o STF, ADIs 6298 e outras, 2023): o **MP** ordena o arquivamento, **comunica** a vítima, o investigado e a "
       "autoridade policial e **submete** a decisão ao juiz e à **instância de revisão ministerial**, quando houver. A **vítima** pode pedir a revisão "
       "em **30 dias**. O **juiz** pode provocar a revisão ministerial se vir **patente ilegalidade** ou teratologia. O delegado **nunca** arquiva.",
       "**Desarquivamento** (art. 18): a autoridade pode fazer novas pesquisas se tiver **notícia de outras provas**; a ação penal só pode ser iniciada "
       "com **provas novas** (Súmula 524 do STF).",
       "Arquivamento por **atipicidade** ou **extinção da punibilidade** faz **coisa julgada material** (não pode ser reaberto), salvo certidão de óbito "
       "falsa.",
       "**Valor probatório** (art. 155): o juiz **não pode** fundamentar a condenação **exclusivamente** nos elementos do inquérito, **ressalvadas** as "
       "provas **cautelares**, **não repetíveis** e **antecipadas** (como as perícias)."),
    trap("Pegadinha",
         "“O delegado poderá mandar arquivar o inquérito quando concluir pela atipicidade” — **errado** (art. 17). “Os vícios do inquérito anulam a ação "
         "penal” — **errado**, em regra. “O IP é indispensável à denúncia” — **errado**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Características: dispensável, sigiloso (SV 14), inquisitivo, indisponível.",
       "Instauração conforme a ação penal; denúncia anônima exige diligências preliminares.",
       "Prazos: 10 e 30 dias (CPP); 15 + 15 (federal); 30 e 90 (drogas); 90 e 270 (Lei Antifacção).",
       "Indiciamento privativo do delegado e fundamentado.",
       "Arquivamento pelo MP com controle; desarquivamento com provas novas."),
]

QUIZ = quiz([
    ("C", "A autoridade policial não poderá mandar arquivar autos de inquérito.", "Art. 17 do CPP."),
    ("E", "O inquérito policial é peça indispensável ao oferecimento da denúncia.", "É dispensável."),
    ("C", "Ao advogado é assegurado acesso aos elementos de prova já documentados no inquérito que digam respeito ao exercício do direito de defesa.",
     "Súmula Vinculante 14."),
    ("E", "Nos crimes de ação penal pública condicionada, o inquérito pode ser instaurado de ofício pela autoridade policial, independentemente de "
     "representação.", "Depende da representação (art. 5º, § 4º)."),
    ("C", "A denúncia anônima, por si só, não autoriza a instauração do inquérito, devendo ser precedida de diligências preliminares.", "STF e STJ."),
    ("E", "O indiciamento pode ser requisitado pelo juiz ou pelo Ministério Público.", "É ato privativo do delegado (Lei 12.830/2013)."),
    ("C", "Pelo CPP, o inquérito deve terminar em 10 dias se o indiciado estiver preso e em 30 dias se estiver solto.", "Art. 10."),
    ("E", "Na Justiça Federal, o prazo para conclusão do inquérito com indiciado preso é de 10 dias, improrrogável.", "15 + 15 dias."),
    ("C", "Na Lei de Drogas, o inquérito deve ser concluído em 30 dias, se preso o indiciado, e em 90 dias, se solto, prazos que podem ser duplicados.",
     "Art. 51."),
    ("E", "O investigado é obrigado a participar da reprodução simulada dos fatos determinada pelo delegado.", "Não autoincriminação."),
    ("C", "Nos crimes da Lei 15.358/2026, o inquérito será concluído em 90 dias se o indiciado estiver preso e em 270 dias se solto, prorrogáveis por "
     "igual período.", "Art. 5º."),
    ("E", "Esgotado o prazo do inquérito nos crimes da Lei 15.358/2026, o preso deve ser solto automaticamente.", "A lei afasta a soltura automática."),
    ("C", "O juiz não pode fundamentar a condenação exclusivamente nos elementos informativos colhidos no inquérito, ressalvadas as provas cautelares, "
     "não repetíveis e antecipadas.", "Art. 155."),
    ("E", "Arquivado o inquérito por falta de provas, a ação penal pode ser iniciada a qualquer tempo, independentemente de novas provas.",
     "Súmula 524 do STF exige provas novas."),
    ("C", "Segundo o STF, a vítima pode submeter à instância de revisão ministerial o arquivamento do inquérito, no prazo de 30 dias.", "Art. 28."),
    ("E", "A incomunicabilidade do indiciado, prevista no CPP, é plenamente compatível com a Constituição de 1988.", "Não recepcionada."),
    ("C", "Os vícios eventualmente ocorridos no inquérito, em regra, não contaminam a ação penal.", "Procedimento administrativo."),
    ("E", "A Polícia Rodoviária Federal exerce a função de polícia judiciária da União, competindo-lhe presidir inquéritos sobre crimes em rodovias "
     "federais.", "A polícia judiciária da União é a PF (CF, art. 144)."),
    ("C", "Do despacho que indeferir o requerimento de abertura de inquérito caberá recurso para o chefe de Polícia.", "Art. 5º, § 2º."),
    ("E", "O arquivamento do inquérito fundado na atipicidade da conduta faz apenas coisa julgada formal, admitindo reabertura com novas provas.",
     "Faz coisa julgada material."),
], 20)

SOURCES = ["CPP, arts. 4º a 23, 28, 155 e 184; Lei 12.830/2013, art. 2º, § 6º; Lei 12.037/2009; Lei 5.010/1966, art. 66; Lei 11.343/2006, art. 51; "
           "Lei 15.358/2026, art. 5º; Súmulas Vinculante 14 e 524 do STF; STF, ADIs 6298, 6299, 6300 e 6305 e RE 593.727.", SRC_A]
