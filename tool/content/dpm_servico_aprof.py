# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra o serviço e o dever militar — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-09"

MATERIAL = material(
    "dpm-servico-02", "DPM", TOPIC, "aprofundado",
    "Crimes contra o serviço e o dever militar", "Direito Penal Militar · Parte Especial",
    "penal_militar_servico_dever_aprofundado", "Penal_Militar_Servico_Dever_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 183 a 204",
    ["Crimes contra o serviço", "e o dever militar"],
    ["Insubmissão, deserção e casos assimilados, abandono de posto, descumprimento de",
     "missão e embriaguez, com 20 questões no estilo Cebraspe."],
    [("01", "Insubmissão", "convocado que não se apresenta e crimes afins"),
     ("02", "Deserção", "prazo de graça de 8 dias, consumação e processo"),
     ("03", "Formas de deserção", "casos assimilados, deserção especial, evasão e favorecimento"),
     ("04", "Abandono e missão", "abandono de posto, descumprimento de missão e omissões"),
     ("05", "Serviço", "embriaguez, sono em serviço e comércio por oficial"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra o serviço e o dever militar — Direito Penal Militar",
    "Base: CPM, arts. 183 a 204, com a redação da Lei 14.688/2023; CPPM, arts. 451 a 465.", 100)

THEORY = [
    exam("Como estudar este material",
         "A **deserção** é o crime militar **mais julgado** no Brasil e o preferido da banca: ausência **sem licença por mais de 8 dias**. Decore o "
         "**prazo de graça**, as **reduções** por apresentação voluntária, os **casos assimilados** e as regras próprias (sem **sursis**, extinção da "
         "punibilidade só aos **45** ou **60 anos**). Para policiais e bombeiros, também caem **abandono de posto**, **embriaguez** e **dormir em "
         "serviço**."),

    h2("1. Insubmissão e crimes afins"),
    key("Insubmissão (art. 183)",
        "**Deixar de apresentar-se** o convocado à **incorporação**, dentro do prazo marcado, ou, apresentando-se, **ausentar-se antes do ato oficial "
        "de incorporação**. Pena: **impedimento de 3 meses a 1 ano**. A pena é **diminuída de um terço** se houver **ignorância ou erro de "
        "interpretação da lei**, escusáveis, ou se o insubmisso se **apresentar voluntariamente** dentro do prazo de **1 ano** contado do último dia "
        "marcado para a apresentação."),
    bl("É crime militar **próprio** que tem como sujeito ativo o **civil convocado** (ainda não incorporado).",
       "A prescrição só começa a correr quando o insubmisso completa **30 anos** (art. 131).",
       "Crimes afins: **criação ou simulação de incapacidade física** para eximir-se do serviço militar (art. 184); **substituição** de convocado "
       "(art. 185); **favorecimento** a convocado (art. 186)."),

    h2("2. Deserção (art. 187)"),
    key("Tipo",
        "**Ausentar-se o militar, sem licença, da unidade em que serve, ou do lugar em que deve permanecer, por mais de 8 dias**. Pena: **detenção de "
        "6 meses a 2 anos**; se **oficial**, a pena é **agravada**."),
    bl("Os **8 dias** são o **prazo de graça**: durante eles, o militar é apenas **ausente** (situação administrativa). A deserção se **consuma** no "
       "primeiro minuto do **nono dia** de ausência (a contagem começa à **zero hora do dia seguinte** ao da verificação da ausência).",
       "É crime **propriamente militar** e **permanente**: a permanência só cessa com a **apresentação** voluntária ou a **captura**.",
       "Consumada a deserção, lavra-se o **termo de deserção**, que tem o caráter de **instrução provisória** (CPPM). O desertor fica sujeito à **prisão** "
       "desde então, sem necessidade de flagrante ou ordem judicial (crime propriamente militar).",
       "A **praça sem estabilidade** é **excluída** do serviço ativo; para ser processada, precisa ser **reincluída** após inspeção de saúde (condição de "
       "prosseguibilidade). O **oficial** e a **praça estável** são **agregados**.",
       "**Não cabe sursis** (art. 88, II), e a punibilidade só se extingue quando o desertor atinge **45 anos** (praça) ou **60 anos** (oficial) (art. 132)."),
    tb(["Circunstâncias (art. 189)", "Efeito"], [0.6, 0.4], [
        ("Apresentação voluntária dentro de **8 dias** após a consumação", "Pena **reduzida à metade**"),
        ("Apresentação voluntária depois de 8 e **até 60 dias**", "Pena **diminuída de um terço**"),
        ("Deserção de militar que servia em unidade de **fronteira** ou em **país estrangeiro**", "Pena **aumentada de um terço**"),
    ]),

    h2("3. Formas de deserção"),
    tb(["Forma", "Conduta"], [0.3, 0.7], [
        ("**Casos assimilados** (art. 188)", "Mesma pena para quem **não se apresenta**, dentro de **8 dias**, no lugar designado, findo o prazo de **trânsito** "
         "ou **férias**; quem, tendo **cumprido pena**, deixa de se apresentar em 8 dias; e quem **consegue exclusão** do serviço ativo ou inatividade "
         "**criando ou simulando incapacidade**"),
        ("**Deserção especial** (art. 190)", "Deixar de se apresentar no momento da **partida do navio ou aeronave**, de que é tripulante, ou do **deslocamento** da "
         "unidade ou força em que serve. Pena por faixas: até 3 meses (se se apresenta em **24 horas**); 2 a 8 meses (até **5 dias**); 3 meses a 1 ano "
         "(até **8 dias**); 6 meses a 2 anos (mais de 8 dias). Aumento de 1/3 para sargento e suboficial e de metade para oficial"),
        ("**Concerto para deserção** (art. 191)", "Concertarem-se militares para a prática da deserção"),
        ("**Deserção por evasão ou fuga** (art. 192)", "Evadir-se o militar do poder da **escolta**, ou de recinto de **detenção ou prisão**, ou fugir em seguida à "
         "prática de crime para evitar prisão, permanecendo **ausente por mais de 8 dias**: detenção de 6 meses a 2 anos"),
        ("**Favorecimento a desertor** (art. 193)", "**Dar asilo** a desertor, ou tomá-lo a seu serviço, ou proporcionar-lhe meio de transporte ou ocultação. "
         "Se o favorecedor é **ascendente, descendente, cônjuge ou irmão**, fica **isento de pena**"),
        ("**Omissão de oficial** (art. 194)", "Deixar o oficial de proceder contra **desertor**, sabendo ou devendo saber encontrar-se entre os seus comandados"),
    ]),
    trap("Pegadinha: deserção especial",
         "Na deserção especial, o crime pode existir **antes** dos 8 dias: basta não se apresentar na **partida** do navio, aeronave ou da unidade. O "
         "tempo de atraso só **gradua** a pena."),

    h2("4. Abandono de posto, missão e omissões"),
    tb(["Crime", "Conduta", "Pena"], [0.24, 0.5, 0.26], [
        ("**Abandono de posto** (art. 195)", "Abandonar, **sem ordem superior**, o **posto** ou lugar de serviço que lhe tenha sido designado, ou o **serviço** "
         "que lhe cumpria, antes de terminá-lo", "Detenção de **3 meses a 1 ano**"),
        ("**Descumprimento de missão** (art. 196)", "Deixar o militar de **desempenhar a missão** que lhe foi confiada", "Detenção de **6 meses a 2 anos**; "
         "**+ 1/3** se oficial; **+ metade** se exercia comando; **culposo**: 3 meses a 1 ano"),
        ("**Retenção indevida** (art. 197)", "Deixar o oficial de **restituir**, por ocasião da passagem de função, coisa ou documento que lhe foi confiado",
         "Pena de detenção"),
        ("**Omissões** (arts. 198 a 201)", "Omissão de **eficiência da força**, de providências para evitar **danos**, para **salvar comandados** e omissão de "
         "**socorro** a navio ou aeronave em perigo", "Penas variadas"),
    ]),

    h2("5. Crimes no serviço"),
    tb(["Crime", "Conduta", "Pena"], [0.24, 0.5, 0.26], [
        ("**Embriaguez em serviço** (art. 202)", "**Embriagar-se** o militar, quando em serviço, ou **apresentar-se embriagado** para prestá-lo",
         "Detenção de **6 meses a 2 anos**"),
        ("**Dormir em serviço** (art. 203)", "Dormir o militar, quando em serviço, como **oficial de quarto** ou de ronda, ou em situação equivalente, ou, não "
         "sendo oficial, em serviço de **sentinela, vigia, plantão** às máquinas, ao leme, de ronda ou em qualquer serviço de natureza semelhante",
         "Detenção de **3 meses a 1 ano**"),
        ("**Exercício de comércio** (art. 204)", "**Comerciar** o **oficial da ativa**, ou tomar parte na administração ou gerência de sociedade comercial, salvo "
         "como **acionista ou cotista**", "Pena prevista no CPM"),
    ]),
    nt("Na embriaguez em serviço, basta a **embriaguez** comprovada (por exame ou outros meios); não se exige dano. O crime de dormir em serviço só "
       "alcança as funções **listadas** no tipo, que exigem vigilância."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Insubmissão**: convocado; **impedimento** de 3 meses a 1 ano; redução de **1/3** com apresentação em **1 ano**.",
       "**Deserção**: **mais de 8 dias**; consuma no **9º dia**; permanente; propriamente militar.",
       "**Reduções**: apresentação em **8 dias** → **metade**; até **60 dias** → **1/3**; **fronteira** → **+ 1/3**.",
       "**Assimilados**: fim de **férias ou trânsito**, após **cumprir pena**, **simulação** de incapacidade.",
       "**Favorecimento**: parentes próximos **isentos**.",
       "**Serviço**: abandono de posto, embriaguez (**6 meses a 2 anos**), dormir (**3 meses a 1 ano**)."),
]

QUIZ = quiz([
    ("C", "Comete insubmissão o convocado que deixa de se apresentar à incorporação dentro do prazo marcado.", "Art. 183."),
    ("E", "A pena da insubmissão é de reclusão de 1 a 4 anos.", "É impedimento de 3 meses a 1 ano."),
    ("C", "A pena da insubmissão é diminuída de um terço se o insubmisso se apresenta voluntariamente dentro de um ano.", "Art. 183, § 2º."),
    ("E", "A deserção consuma-se após o terceiro dia de ausência sem licença.", "Exige ausência por mais de 8 dias (art. 187)."),
    ("C", "A deserção é crime propriamente militar e permanente.", "Cessa com a apresentação ou a captura."),
    ("E", "Na deserção, a pena do oficial é atenuada.", "É agravada (art. 187)."),
    ("C", "Se o desertor se apresenta voluntariamente dentro de oito dias após a consumação, a pena é reduzida à metade.", "Art. 189, I."),
    ("E", "A apresentação voluntária do desertor depois de trinta dias não reduz a pena.", "Até 60 dias, a pena é diminuída de 1/3 (art. 189)."),
    ("C", "A pena da deserção é aumentada de um terço se o desertor servia em unidade de fronteira.", "Art. 189, parágrafo único."),
    ("E", "O militar que não se apresenta em oito dias após o fim das férias comete apenas transgressão disciplinar.", "É caso assimilado de deserção (art. 188)."),
    ("C", "Na deserção especial, o militar deixa de apresentar-se no momento da partida do navio ou aeronave de que é tripulante.", "Art. 190."),
    ("E", "O irmão que dá asilo a desertor responde pelo crime de favorecimento com pena reduzida.", "É isento de pena (art. 193, parágrafo único)."),
    ("C", "Fugir do poder da escolta e permanecer ausente por mais de oito dias configura deserção por evasão ou fuga.", "Art. 192."),
    ("E", "O sursis é cabível no crime de deserção.", "Não se aplica (art. 88, II)."),
    ("C", "Abandonar, sem ordem superior, o posto ou o serviço antes de terminá-lo configura abandono de posto.", "Art. 195."),
    ("E", "O descumprimento de missão não admite a modalidade culposa.", "Admite (art. 196, § 3º)."),
    ("C", "Apresentar-se embriagado para prestar serviço configura o crime de embriaguez em serviço.", "Art. 202."),
    ("E", "Qualquer militar que dorme durante o expediente administrativo comete o crime de dormir em serviço.", "O tipo alcança funções específicas, como sentinela, vigia e plantão (art. 203)."),
    ("C", "O oficial da ativa pode ser acionista de sociedade anônima sem cometer o crime de exercício de comércio.", "Art. 204."),
    ("E", "A punibilidade da deserção de praça extingue-se com a prescrição comum, qualquer que seja a idade do desertor.", "Só aos 45 anos (art. 132)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 88, 131, 132 e 183 a 204, com a redação da Lei 14.688/2023; CPPM, arts. 451 a 465.", SRC_A]
