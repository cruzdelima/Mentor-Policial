# -- coding: utf-8 --
"""Direito Processual Penal Militar · Justiça Militar, aplicação do CPPM, foro e competência — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPPM-03"

MATERIAL = material(
    "dppm-justica-02", "DPPM", TOPIC, "aprofundado",
    "Justiça Militar: aplicação do CPPM, foro e competência", "Direito Processual Penal Militar · Jurisdição e competência",
    "processual_penal_militar_justica_aprofundado", "Processual_Penal_Militar_Justica_Competencia_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 1º a 6º e 82 a 121",
    ["Justiça Militar:", "foro e competência"],
    ["Aplicação do CPPM, Justiça Militar da União e dos Estados, foro militar, competência,",
     "conexão, desaforamento e súmulas, com 20 questões no estilo Cebraspe."],
    [("01", "Aplicação do CPPM", "fontes, interpretação, lei no tempo e no espaço"),
     ("02", "Justiça Militar", "União x Estados, Conselhos de Justiça e juiz de direito"),
     ("03", "Foro militar", "art. 82, crimes dolosos contra a vida e júri"),
     ("04", "Competência", "lugar, residência, prevenção, sede do serviço, conexão"),
     ("05", "Súmulas", "STF e STJ sobre a Justiça Militar estadual"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Justiça Militar: organização e competência — Direito Processual Penal Militar",
    "Base: CPPM (Decreto-Lei 1.002/1969), arts. 1º a 6º e 82 a 121; CF, arts. 122 a 125.", 110)

THEORY = [
    exam("Como estudar este material",
         "Este é o assunto que organiza todos os outros: **quem julga** o crime militar. A banca cobra o **art. 6º do CPPM** (o Código vale na "
         "Justiça Militar estadual, salvo organização, recursos e execução), a **diferença entre a Justiça Militar da União e a dos Estados** "
         "(a estadual **nunca julga civil**), o **júri** nos crimes dolosos contra a vida de civil e as **súmulas** de competência do STJ."),

    h2("1. O CPPM e sua aplicação"),
    p("O **Código de Processo Penal Militar** (Decreto-Lei 1.002/1969) rege o processo dos crimes militares **em tempo de paz e de guerra** "
      "(art. 1º). Havendo divergência entre o Código e **tratado ou convenção** de que o Brasil seja signatário, prevalecem as normas internacionais "
      "(art. 1º, § 1º). Suas normas aplicam-se **subsidiariamente** aos processos regulados em leis especiais (art. 1º, § 2º)."),
    tb(["Regra", "O que diz o CPPM"], [0.26, 0.74], [
        ("**Interpretação** (art. 2º)", "Pelo **sentido literal**. Admite-se interpretação **extensiva ou restritiva** quando manifesto que a lei disse menos ou "
         "mais do que queria, mas **nunca** se ela **cercear a defesa**, alterar o curso normal do processo ou desfigurar os fundamentos da acusação"),
        ("**Casos omissos** (art. 3º)", "Supridos, nesta ordem, pela **legislação de processo penal comum** (sem prejuízo da índole do processo militar), pela "
         "**jurisprudência**, pelos **usos e costumes militares**, pelos **princípios gerais de direito** e pela **analogia**"),
        ("**Lei no espaço** (art. 4º)", "Em tempo de paz: em todo o território nacional e, fora dele, nos crimes contra as instituições militares ou a "
         "segurança nacional, **ainda que o agente tenha sido processado ou julgado pela justiça estrangeira**"),
        ("**Lei no tempo** (art. 5º)", "Aplicação **imediata**, inclusive aos processos pendentes, **sem invalidar** os atos praticados sob a lei anterior "
         "(*tempus regit actum*)"),
        ("**Justiça Militar estadual** (art. 6º)", "O CPPM rege os processos dos **policiais e bombeiros militares**, **salvo** quanto à **organização da "
         "Justiça**, aos **recursos** e à **execução da sentença**"),
    ]),
    key("Ponto-chave para o CFO: art. 6º",
        "O CPPM é o código de processo **também** da Justiça Militar dos Estados. O que fica de fora é a **organização judiciária** (definida pela "
        "Constituição e pela lei estadual), os **recursos** e a **execução** (que seguem a lei estadual e a Lei de Execução Penal). Onde o CPPM fala em "
        "**auditor**, leia **juiz de direito do juízo militar**; onde fala em **STM**, leia o **Tribunal de Justiça** (ou o **Tribunal de Justiça Militar**, "
        "em MG, SP e RS)."),

    h2("2. A Justiça Militar na Constituição"),
    tb(["", "Justiça Militar da União", "Justiça Militar dos Estados"], [0.2, 0.4, 0.4], [
        ("**Base**", "CF, arts. 122 a 124", "CF, art. 125, §§ 3º a 5º"),
        ("**Quem julga**", "Militares das **Forças Armadas** e também **civis**", "Somente **militares dos Estados** (PM e CBM); **nunca civis**"),
        ("**Competência**", "Crimes militares definidos em lei", "Crimes militares definidos em lei **e ações judiciais contra atos disciplinares militares**"),
        ("**1º grau**", "Juiz federal da Justiça Militar e Conselhos de Justiça", "**Juiz de direito** do juízo militar e **Conselhos de Justiça**"),
        ("**2º grau**", "**Superior Tribunal Militar** (STM)", "**Tribunal de Justiça** ou **TJM** (estados com efetivo militar **superior a 20 mil**)"),
    ]),
    bl("A Justiça Militar estadual é **criada por lei estadual, mediante proposta do Tribunal de Justiça** (CF, art. 125, § 3º).",
       "Cabe ao **tribunal competente** decidir sobre a **perda do posto e da patente dos oficiais** e da **graduação das praças** (art. 125, § 4º). "
       "Mas a **Súmula 673 do STF** admite a perda da graduação da praça em **procedimento administrativo**.",
       "Pernambuco **não tem TJM**: o 2º grau da Justiça Militar estadual é o **TJPE** (só MG, SP e RS têm TJM)."),
    h3("Quem julga no 1º grau estadual (CF, art. 125, § 5º)"),
    tb(["Órgão", "Julga"], [0.3, 0.7], [
        ("**Juiz de direito**, singularmente", "Os **crimes militares cometidos contra civis** e as **ações judiciais contra atos disciplinares militares**"),
        ("**Conselho de Justiça**, sob a presidência do juiz de direito", "Os **demais crimes militares**"),
    ]),
    bl("**Conselho Especial de Justiça**: julga **oficiais**; é formado **para cada processo**, com juízes militares de posto **superior** ao do acusado "
       "ou do mesmo posto e **mais antigos**.",
       "**Conselho Permanente de Justiça**: julga **praças**; funciona por **três meses** (um trimestre).",
       "Nos dois, o juiz togado se soma a **quatro juízes militares** (modelo da Lei 8.457/1992, reproduzido pelas leis estaduais)."),

    h2("3. Foro militar (arts. 82 a 84)"),
    p("O foro militar é **especial**. Em tempo de paz, ele **não abrange os crimes dolosos contra a vida praticados contra civil** (art. 82, com a "
      "redação da Lei 9.299/1996). Nesses casos, a Justiça Militar **encaminha os autos do IPM à justiça comum** (art. 82, § 2º)."),
    tb(["Situação", "Quem julga"], [0.5, 0.5], [
        ("PM mata **civil** dolosamente em serviço", "**Tribunal do Júri** (CF, art. 125, § 4º)"),
        ("PM mata **outro militar** dolosamente, ambos em atividade", "**Justiça Militar estadual**"),
        ("PM causa **lesão corporal** em civil durante o serviço", "**Justiça Militar estadual** (juiz de direito, singularmente)"),
        ("**Civil** pratica crime contra instituição militar **estadual**", "**Justiça comum estadual** (Súmula 53 do STJ)"),
        ("**Civil** pratica crime contra instituição militar **federal**", "**Justiça Militar da União**"),
    ]),
    trap("Pegadinha: Justiça Militar estadual e civis",
         "A Justiça Militar **estadual** só julga **militares dos Estados**. O civil que comete crime contra a PM ou o CBM é julgado pela **justiça comum "
         "estadual** (Súmula 53 do STJ). Já a Justiça Militar **da União** pode julgar civis."),
    nt("A Lei 13.491/2017 alterou o art. 9º do CPM: os crimes previstos na **legislação penal comum**, quando praticados nas situações do art. 9º, II, "
       "passaram a ser **crimes militares** (por extensão). O tema é aprofundado no material de Direito Penal Militar."),

    h2("4. Competência (arts. 85 a 121)"),
    tb(["Critério", "Regra"], [0.26, 0.74], [
        ("**Lugar da infração** (art. 88)", "Regra geral. Na **tentativa**, o lugar do **último ato de execução**"),
        ("**Residência ou domicílio**", "Quando **não se conhece** o lugar da infração (art. 93)"),
        ("**Prevenção** (arts. 94 e 95)", "Entre juízes igualmente competentes: o que primeiro praticar ato do processo. Usada em local incerto, crime "
         "**continuado** ou **permanente**, acusado sem residência certa"),
        ("**Sede do lugar de serviço** (art. 96)", "Critério **especial** do militar em atividade: a unidade, navio ou órgão em que serve"),
        ("**Prerrogativa de posto ou função** (art. 108)", "Regulada **estritamente** pelo Código"),
    ]),
    h3("Conexão e continência"),
    bl("A conexão e a continência impõem **unidade de processo** (art. 102), **salvo** no concurso entre a **jurisdição militar e a comum** e entre a "
       "jurisdição militar e a do **Juízo de Menores**. Por isso, crime militar e crime comum praticados no mesmo contexto são julgados **separadamente** "
       "(Súmula 90 do STJ).",
       "No concurso entre jurisdição **especializada** e **cumulativa**, prevalece a **especializada**; entre categorias diversas, a de **maior grau** "
       "(art. 101).",
       "O juiz pode **separar** processos (art. 105); a jurisdição prevalente pode **avocar** os processos separados, salvo se já houver sentença definitiva "
       "(art. 107)."),
    h3("Desaforamento (arts. 109 e 110)"),
    p("É o deslocamento do julgamento para outra circunscrição quando: o exigir o **interesse da ordem pública, da justiça ou da disciplina militar**; "
      "houver dúvida sobre a **segurança pessoal do acusado**; ou for **impossível constituir o Conselho de Justiça** (ou a dificuldade retardar "
      "demasiadamente o processo). Pedem o desaforamento os comandantes, o **Conselho de Justiça ou o juiz**, o **MP** e o **acusado**; o tribunal decide "
      "após ouvir o procurador-geral. Negado, o pedido pode ser **renovado** se surgir motivo superveniente."),
    h3("Conflito de competência"),
    p("O CPPM manda o **STM** julgar os conflitos entre seus órgãos (arts. 111 a 120) e o **STF**, os conflitos entre a Justiça Militar e a comum "
      "(art. 121). Pela **CF/1988**, porém, o **STJ** julga os conflitos entre juízes vinculados a **tribunais diversos** (art. 105, I, *d*). "
      "Entre um juiz militar estadual e um juiz comum do **mesmo Estado**, decide o **Tribunal de Justiça**."),

    h2("5. Súmulas e jurisprudência"),
    tb(["Súmula", "Enunciado (em síntese)"], [0.2, 0.8], [
        ("**53 do STJ**", "Compete à **justiça comum estadual** julgar **civil** acusado de crime contra instituições militares **estaduais**"),
        ("**78 do STJ**", "Compete à **Justiça Militar** julgar **policial de corporação estadual**, ainda que o delito tenha sido praticado **em outra "
         "unidade da Federação**"),
        ("**90 do STJ**", "Compete à Justiça Militar estadual o **crime militar** e à justiça comum o **crime comum** simultâneo"),
        ("**75 do STJ**", "Compete à **justiça comum estadual** julgar o policial militar que promove ou facilita a fuga de preso de **estabelecimento penal**"),
        ("**673 do STF**", "O art. 125, § 4º, da CF **não impede** a perda da graduação de militar mediante **procedimento administrativo**"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Art. 6º**: CPPM na Justiça Militar estadual, **salvo** organização, recursos e execução.",
       "**Civil** nunca é julgado pela Justiça Militar **estadual** (Súmula 53 do STJ).",
       "**Doloso contra a vida de civil** por militar estadual: **júri**; o IPM é remetido à justiça comum.",
       "**Juiz de direito singular**: crimes militares **contra civis** e ações contra **atos disciplinares**; **Conselho**: os demais.",
       "**TJM** só onde o efetivo militar passa de **20 mil**.",
       "**Crime militar + crime comum**: processos **separados** (art. 102 e Súmula 90 do STJ).",
       "Na **tentativa**, competência do lugar do **último ato de execução**."),
]

QUIZ = quiz([
    ("C", "O Código de Processo Penal Militar aplica-se tanto em tempo de paz quanto em tempo de guerra.", "Art. 1º."),
    ("E", "Havendo divergência entre o CPPM e tratado internacional de que o Brasil seja signatário, prevalece o CPPM.", "Prevalecem as normas do tratado (art. 1º, § 1º)."),
    ("C", "A interpretação extensiva da lei processual penal militar não é admitida quando cercear a defesa pessoal do acusado.", "Art. 2º, § 2º, *a*."),
    ("E", "Nos casos omissos, o CPPM manda aplicar primeiro a analogia e, só na falta dela, a legislação de processo penal comum.",
     "A ordem do art. 3º começa pela legislação processual comum e termina na analogia."),
    ("C", "As normas do CPPM aplicam-se aos processos pendentes, sem prejuízo da validade dos atos realizados sob a lei anterior.", "Art. 5º."),
    ("E", "O CPPM não se aplica aos processos da Justiça Militar estadual, que seguem integralmente o Código de Processo Penal comum.",
     "O CPPM se aplica, salvo quanto à organização da Justiça, aos recursos e à execução (art. 6º)."),
    ("C", "A Justiça Militar estadual não tem competência para julgar civis.", "CF, art. 125, § 4º, e Súmula 53 do STJ."),
    ("E", "Em tempo de paz, o foro militar abrange os crimes dolosos contra a vida praticados por militar contra civil.",
     "Não abrange (art. 82, com a redação da Lei 9.299/1996)."),
    ("C", "Na tentativa, a competência é determinada pelo lugar em que foi praticado o último ato de execução.", "Art. 88."),
    ("E", "A conexão entre crime militar e crime comum impõe a reunião dos processos na Justiça Militar.",
     "A unidade de processo não se aplica no concurso entre a jurisdição militar e a comum (art. 102, *a*)."),
    ("C", "Compete ao juiz de direito do juízo militar processar e julgar, singularmente, os crimes militares cometidos contra civis.", "CF, art. 125, § 5º."),
    ("E", "Os crimes militares praticados por policial militar contra outro militar são julgados pelo juiz de direito singularmente.",
     "Cabem ao Conselho de Justiça, sob a presidência do juiz de direito (CF, art. 125, § 5º)."),
    ("C", "As ações judiciais contra atos disciplinares militares são da competência da Justiça Militar estadual.", "CF, art. 125, § 4º."),
    ("E", "Qualquer Estado pode criar Tribunal de Justiça Militar, independentemente do efetivo de sua polícia militar e de seu corpo de bombeiros.",
     "O TJM só é possível nos Estados com efetivo militar superior a 20 mil integrantes (CF, art. 125, § 3º)."),
    ("C", "Compete à Justiça Militar estadual julgar policial militar que pratica crime militar em outra unidade da Federação.", "Súmula 78 do STJ."),
    ("E", "O civil que pratica crime contra a administração militar estadual é julgado pela Justiça Militar estadual.",
     "É julgado pela justiça comum estadual (Súmula 53 do STJ)."),
    ("C", "A perda da graduação da praça pode decorrer de procedimento administrativo.", "Súmula 673 do STF."),
    ("E", "O Conselho Permanente de Justiça é formado para cada processo e julga os oficiais.",
     "Esse é o Conselho Especial; o Permanente julga praças e funciona por um trimestre."),
    ("C", "O pedido de desaforamento pode fundar-se na dúvida sobre a segurança pessoal do acusado.", "Art. 109, *b*."),
    ("E", "Negado o desaforamento, o pedido não pode ser renovado no mesmo processo.", "Pode ser renovado se houver motivo superveniente (art. 110)."),
], 20)

SOURCES = ["CPPM (Decreto-Lei 1.002/1969), arts. 1º a 6º e 82 a 121; CF, arts. 105, 122 a 125; Lei 9.299/1996; Lei 8.457/1992; "
           "Súmulas 53, 75, 78 e 90 do STJ e 673 do STF.", SRC_A]
