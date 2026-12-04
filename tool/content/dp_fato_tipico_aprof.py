# -- coding: utf-8 --
"""Direito Penal · Teoria do crime: fato típico — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-03"

MATERIAL = material(
    "dp-fato-tipico-02", "DP", TOPIC, "aprofundado",
    "Teoria do crime: fato típico", "Direito Penal · Teoria geral do crime",
    "direito_penal_fato_tipico_aprofundado", "Direito_Penal_Fato_Tipico_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 13, 18 a 20 e 73 a 74",
    ["Teoria do crime:", "fato típico"],
    ["Conceito analítico, classificação dos crimes, conduta, resultado, nexo causal, omissão, tipicidade,",
     "dolo, culpa, preterdolo, erro de tipo, crimes aberrantes e crime x contravenção, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e classificação", "crime x contravenção e principais classificações"),
     ("02", "Conduta e nexo causal", "teorias, concausas e omissão imprópria"),
     ("03", "Tipicidade", "formal, material e conglobante"),
     ("04", "Dolo, culpa e preterdolo", "espécies, culpa consciente x dolo eventual"),
     ("05", "Erro de tipo", "essencial, acidental, descriminantes putativas e crimes aberrantes"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Teoria do crime: fato típico — Direito Penal",
    "Base: CP, arts. 13, 18 a 20, 73 e 74; Lei de Introdução ao CP (Decreto-Lei 3.914/1941), art. 1º.", 120)

THEORY = [
    exam("Como estudar este material",
         "É a base de toda a teoria do crime. A banca cobra o **conceito analítico** (fato típico, ilícito e culpável), a **causa superveniente "
         "relativamente independente** (art. 13, § 1º), os **garantidores** da omissão imprópria (art. 13, § 2º), a diferença entre **dolo eventual e "
         "culpa consciente** e as espécies de **erro de tipo**, inclusive *aberratio ictus* e *aberratio criminis*."),

    h2("1. Conceito de crime e classificações"),
    p("Pelo **conceito analítico** (teoria **tripartida**, majoritária), crime é o **fato típico, ilícito e culpável**. O **fato típico** tem quatro "
      "elementos: **conduta**, **resultado**, **nexo causal** e **tipicidade**."),
    tb(["", "Crime", "Contravenção penal"], [0.2, 0.4, 0.4], [
        ("**Pena** (LICP, art. 1º)", "**Reclusão ou detenção**, isolada, alternativa ou cumulativamente com multa", "**Prisão simples** ou **multa**, ou ambas"),
        ("**Tentativa**", "Punível", "**Não** é punível (LCP, art. 4º)"),
        ("**Extraterritorialidade**", "Admite (CP, art. 7º)", "**Não** admite (LCP, art. 2º)"),
        ("**Limite de cumprimento**", "**40 anos**", "**5 anos** (LCP, art. 10)"),
    ]),
    tb(["Classificação", "Conceito"], [0.27, 0.73], [
        ("**Material / formal / mera conduta**", "Material: exige o **resultado naturalístico** (homicídio). Formal: o resultado é **possível, mas dispensável** (extorsão, "
         "**Súmula 96 do STJ**). Mera conduta: **não há** resultado naturalístico (violação de domicílio)"),
        ("**Dano / perigo**", "Dano: exige **lesão** ao bem. Perigo **concreto**: exige prova do perigo. Perigo **abstrato**: o perigo é **presumido** pela lei"),
        ("**Comum / próprio / de mão própria**", "Comum: **qualquer pessoa**. Próprio: exige **qualidade especial**, mas admite coautoria (peculato). De mão própria: só o "
         "agente pode executar **pessoalmente** (falso testemunho), admitindo participação"),
        ("**Instantâneo / permanente**", "Permanente: a consumação **se prolonga** no tempo (sequestro); o flagrante é possível enquanto durar"),
        ("**Unissubsistente / plurissubsistente**", "Uni: conduta em **um só ato** (não admite tentativa). Pluri: vários atos"),
        ("**Habitual**", "Exige **reiteração** de atos (curandeirismo); não admite tentativa"),
    ]),

    h2("2. Conduta, resultado e nexo causal"),
    bl("**Conduta** é a ação ou omissão **humana**, **voluntária** e consciente, dirigida a uma finalidade (teoria **finalista**, adotada pelo CP). Excluem a "
       "conduta: **coação física irresistível**, **movimentos reflexos**, **sonambulismo** e **hipnose**.",
       "**Resultado naturalístico** é a modificação no mundo exterior; **resultado jurídico (normativo)** é a lesão ou o perigo ao bem jurídico (todo crime tem)."),
    h3("Relação de causalidade (art. 13)"),
    p("O CP adota a **teoria da equivalência dos antecedentes** (*conditio sine qua non*): é **causa** toda ação ou omissão sem a qual o resultado não teria "
      "ocorrido. Para limitar o regresso infinito, exige-se dolo ou culpa e aplica-se a **imputação objetiva** (criação de risco proibido)."),
    tb(["Concausa", "Efeito"], [0.36, 0.64], [
        ("**Absolutamente independente** (preexistente, concomitante ou superveniente)", "**Rompe** o nexo: o agente responde só pelos atos praticados (em regra, tentativa)"),
        ("**Relativamente independente preexistente ou concomitante**", "**Não** rompe o nexo: o agente responde pelo resultado (ex.: vítima hemofílica)"),
        ("**Relativamente independente superveniente que, por si só, produziu o resultado** (§ 1º)", "**Rompe** o nexo: o agente responde pelos atos anteriores "
         "(ex.: ferido morre no **incêndio** do hospital)"),
        ("**Superveniente que não produz o resultado por si só**", "**Não** rompe (ex.: **infecção** hospitalar ou erro médico na linha de desdobramento)"),
    ]),
    h3("Omissão"),
    bl("**Omissão própria**: o tipo descreve um **não fazer** (omissão de socorro, art. 135). Crime de **mera conduta**, não admite tentativa.",
       "**Omissão imprópria (comissiva por omissão)**: o agente tinha o **dever jurídico de agir** e responde pelo **resultado** (art. 13, § 2º). O dever cabe a "
       "quem: **a)** tenha por **lei** obrigação de cuidado, proteção ou vigilância (pais, policiais); **b)** de outra forma **assumiu** a responsabilidade de "
       "impedir o resultado (babá, salva-vidas contratado); **c)** com seu **comportamento anterior** criou o risco (ingerência).",
       "A omissão só é penalmente relevante se o omitente **devia e podia** agir."),

    h2("3. Tipicidade"),
    tb(["Espécie", "Conteúdo"], [0.27, 0.73], [
        ("**Formal**", "Ajuste da conduta ao **modelo legal** (subsunção)"),
        ("**Material**", "**Lesão ou perigo relevante** ao bem jurídico (a insignificância a exclui)"),
        ("**Conglobante** (Zaffaroni)", "Tipicidade material + **antinormatividade**: a conduta não pode ser **determinada ou fomentada** pelo próprio ordenamento"),
        ("**Adequação direta ou indireta**", "Indireta: exige **norma de extensão** (tentativa, art. 14, II; participação, art. 29; omissão imprópria, art. 13, § 2º)"),
    ]),

    h2("4. Dolo, culpa e preterdolo (arts. 18 e 19)"),
    tb(["Elemento", "Conteúdo"], [0.25, 0.75], [
        ("**Dolo direto**", "O agente **quis** o resultado (teoria da **vontade**)"),
        ("**Dolo eventual**", "O agente **assumiu o risco** de produzi-lo (teoria do **assentimento**): \"dane-se\""),
        ("**Culpa**", "Resultado causado por **imprudência** (agir com precipitação), **negligência** (omitir cautela) ou **imperícia** (falta de aptidão técnica). "
         "Exige **previsibilidade objetiva**; o crime culposo **só existe se houver previsão expressa** (art. 18, parágrafo único)"),
        ("**Culpa consciente**", "O agente **prevê** o resultado, mas **acredita sinceramente** que ele não ocorrerá: \"vai dar tudo certo\""),
        ("**Culpa inconsciente**", "O resultado era previsível, mas o agente **não o previu**"),
        ("**Preterdolo** (art. 19)", "**Dolo no antecedente e culpa no consequente** (lesão corporal seguida de morte). O agente só responde pelo resultado agravador "
         "se o causou **ao menos culposamente**"),
    ]),
    bl("**Não há compensação de culpas** no Direito Penal: a culpa da vítima pode, no máximo, influir na dosimetria.",
       "Crimes culposos **não admitem tentativa** (salvo na **culpa imprópria**, decorrente de descriminante putativa por erro evitável)."),

    h2("5. Erro de tipo (art. 20) e crimes aberrantes"),
    tb(["Espécie", "Consequência"], [0.3, 0.7], [
        ("**Erro de tipo essencial inevitável** (escusável)", "Exclui o **dolo e a culpa**: fato atípico"),
        ("**Erro de tipo essencial evitável** (inescusável)", "Exclui o **dolo**, mas permite a punição por **culpa**, se prevista em lei"),
        ("**Descriminante putativa** (§ 1º)", "Erro sobre situação de fato que, se existisse, tornaria a ação legítima (legítima defesa putativa): **isenta de pena** se "
         "justificado; se derivado de culpa, pune-se a título de **culpa** (culpa imprópria)"),
        ("**Erro determinado por terceiro** (§ 2º)", "Responde pelo crime **o terceiro** que determinou o erro"),
        ("**Erro sobre a pessoa** (§ 3º)", "**Não isenta**: consideram-se as qualidades da **vítima pretendida**, não as da atingida"),
        ("**Erro na execução** (*aberratio ictus*, art. 73)", "Por **acidente ou erro no uso dos meios**, atinge pessoa diversa: responde como se tivesse atingido a "
         "**pretendida**; se atinge **também** a pretendida, aplica-se o **concurso formal**"),
        ("**Resultado diverso** (*aberratio criminis*, art. 74)", "Atinge **bem jurídico diverso** do pretendido: responde por **culpa**, se previsto; se ocorre também o "
         "resultado pretendido, **concurso formal**"),
        ("**Erro sobre o objeto**", "Irrelevante: responde pelo crime (furta açúcar pensando ser sal)"),
    ]),
    trap("Pegadinha: erro sobre a pessoa x erro na execução",
         "No **erro sobre a pessoa**, o agente **confunde** a vítima (pensa que é o pai e mata um estranho). No **erro na execução**, ele mira a vítima certa, "
         "mas **erra o golpe** e atinge outra. Nos dois, consideram-se as **qualidades da vítima pretendida**."),
    nt("**Crime putativo** é o contrário do erro de tipo: o agente **pensa** cometer crime que **não existe** (por erro de proibição às avessas, por erro de "
       "tipo às avessas ou por obra do agente provocador, **Súmula 145 do STF**). É fato atípico."),

    h2("6. Como o Cebraspe cobra"),
    bl("Crime: **fato típico, ilícito e culpável**; fato típico: **conduta, resultado, nexo e tipicidade**.",
       "Causa superveniente relativamente independente que **por si só** produz o resultado **rompe** o nexo.",
       "Garantidor: **lei**, **assunção** da responsabilidade ou **ingerência**.",
       "Dolo eventual: **assume o risco**; culpa consciente: **acredita** que não ocorrerá.",
       "Culposo: **só** com previsão legal; **sem** compensação de culpas.",
       "Erro de tipo evitável: pune por **culpa**; erro sobre a pessoa: vítima **pretendida**."),
]

QUIZ = quiz([
    ("C", "Segundo a concepção tripartida, crime é fato típico, ilícito e culpável.", "Conceito analítico majoritário."),
    ("E", "A contravenção penal é punida com reclusão ou detenção, e a tentativa de contravenção é punível.",
     "Contravenção: prisão simples ou multa; a tentativa não é punível (LCP, art. 4º)."),
    ("C", "O Código Penal adota, como regra, a teoria da equivalência dos antecedentes causais.", "Art. 13, *caput*."),
    ("E", "A superveniência de causa relativamente independente que, por si só, produziu o resultado não exclui a imputação.",
     "Exclui a imputação do resultado; o agente responde pelos atos anteriores (art. 13, § 1º)."),
    ("C", "Responde pelo resultado o agente que, com seu comportamento anterior, criou o risco de sua ocorrência e podia agir para evitá-lo.", "Art. 13, § 2º, *c*."),
    ("E", "A omissão é penalmente relevante sempre que o omitente devia agir, ainda que não pudesse fazê-lo.", "Exige-se o dever e a possibilidade de agir (art. 13, § 2º)."),
    ("C", "Os movimentos reflexos e a coação física irresistível excluem a conduta.", "Ausência de voluntariedade."),
    ("E", "O crime de extorsão é material e consuma-se com a obtenção da vantagem indevida.", "É formal (Súmula 96 do STJ)."),
    ("C", "No dolo eventual, o agente assume o risco de produzir o resultado.", "Art. 18, I, parte final."),
    ("E", "Na culpa consciente, o agente prevê o resultado e aceita que ele ocorra.", "Ele prevê, mas acredita sinceramente que não ocorrerá; aceitar é dolo eventual."),
    ("C", "Salvo os casos expressos em lei, ninguém pode ser punido por fato previsto como crime senão quando o pratica dolosamente.", "Art. 18, parágrafo único."),
    ("E", "No Direito Penal, a culpa concorrente da vítima compensa a culpa do agente e exclui o crime.", "Não há compensação de culpas."),
    ("C", "Pelo resultado que agrava especialmente a pena, só responde o agente que o houver causado ao menos culposamente.", "Art. 19."),
    ("E", "O erro de tipo inevitável exclui apenas o dolo, permitindo a punição por culpa.", "O inevitável exclui dolo e culpa; o evitável permite a culpa."),
    ("C", "No erro sobre a pessoa, consideram-se as condições ou qualidades da vítima que o agente pretendia atingir.", "Art. 20, § 3º."),
    ("E", "Responde pelo crime o agente que age em erro determinado por terceiro, e não quem o provocou.", "Responde o terceiro que determina o erro (art. 20, § 2º)."),
    ("C", "No erro na execução em que também é atingida a pessoa pretendida, aplica-se a regra do concurso formal.", "Art. 73, parte final."),
    ("E", "Na *aberratio criminis*, o agente responde dolosamente pelo resultado diverso do pretendido.", "Responde por culpa, se previsto como crime culposo (art. 74)."),
    ("C", "O crime de falso testemunho é de mão própria, mas admite participação.", "Classificação doutrinária e jurisprudência do STF/STJ."),
    ("E", "O crime omissivo próprio admite tentativa.", "É de mera conduta e unissubsistente; não admite tentativa."),
], 20)

SOURCES = ["CP, arts. 13, 18 a 20, 73 e 74; Decreto-Lei 3.914/1941, art. 1º; LCP (Decreto-Lei 3.688/1941), arts. 2º, 4º e 10; Súmulas 145 do STF e 96 do STJ.", SRC_A]
