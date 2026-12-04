# -- coding: utf-8 --
"""Legislação de Trânsito · Habilitação — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-06"

MATERIAL = material(
    "tran-habilitacao-02", "TRAN", TOPIC, "aprofundado",
    "Habilitação", "Legislação de Trânsito · CTB",
    "transito_habilitacao_aprofundado", "Transito_Habilitacao_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 140 a 160",
    ["Habilitação"],
    ["Requisitos, categorias, exames, Permissão para Dirigir, toxicológico, CNH digital",
     "e renovação automática, com 20 questões no estilo Cebraspe."],
    [("01", "Requisitos e processo", "arts. 140 a 142 e Res. CONTRAN 1.020/2025"),
     ("02", "Categorias", "arts. 143 a 146, com a Lei 15.503/2026"),
     ("03", "Exames", "arts. 147 a 148-A: aptidão, prazos e toxicológico"),
     ("04", "Permissão para Dirigir e CNH", "arts. 148, 159 e 268-A (Lei 15.428/2026)"),
     ("05", "Infrações e novos exames", "arts. 160 a 164"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Habilitação — Legislação de Trânsito",
    "Base: CTB, arts. 140 a 164 e 268-A (Leis 14.071/2020, 14.599/2023, 15.153/2025, 15.428/2026 e 15.503/2026); Res. CONTRAN 1.020/2025.",
    110)

THEORY = [
    exam("Como estudar este material",
         "Habilitação é tema **numérico**: idade (18 e 21 anos), tempo de categoria (1 e 2 anos), prazos dos exames (10, 5 e 3 anos), "
         "toxicológico (2 anos e 6 meses), CNH vencida (30 dias), Permissão (1 ano). O tópico também mudou muito entre **2025 e 2026**: "
         "autoescola opcional (Res. 1.020/2025), **CNH digital** com valor de identidade e **renovação automática** do bom condutor (Lei "
         "15.428/2026), toxicológico na 1ª habilitação **A e B** (Lei 15.153/2025) e categoria B para **elétricos até 4.250 kg** (Lei "
         "15.503/2026)."),

    h2("1. Requisitos e processo (arts. 140 a 142)"),
    key("Art. 140",
        "A habilitação é apurada por **exames** realizados pelo órgão executivo de trânsito do **Estado ou do DF**, e o candidato deve: **I** — "
        "ser **penalmente imputável** (18 anos); **II** — saber **ler e escrever**; **III** — possuir **documento de identidade**. Os dados são "
        "cadastrados no **RENACH**."),
    bl("**Art. 141**: o processo de habilitação, a aprendizagem e a **Autorização para Conduzir Ciclomotor (ACC)** são regulamentados pelo "
       "**CONTRAN**; a autorização para conduzir veículos de **propulsão humana e tração animal** fica a cargo dos **Municípios**.",
       "**Art. 142**: o reconhecimento de habilitação obtida **em outro país** segue as **convenções e acordos internacionais** e as normas do "
       "CONTRAN.",
       "**Art. 155**: a formação do condutor é feita por **instrutor autorizado** pelo órgão estadual, **pertencente ou não** a autoescola."),
    tb(["Res. CONTRAN 1.020/2025", "O que mudou"], [0.32, 0.68], [
        ("**Autoescola**", "Deixou de ser **obrigatória**: aulas com autoescola ou com **instrutor autônomo** autorizado"),
        ("**Curso teórico**", "Sem carga horária mínima presencial; pode ser feito em meio **digital e gratuito**"),
        ("**Exame teórico**", "**30 questões**, aprovação com no mínimo **20 acertos**"),
        ("**Aulas práticas**", "Mínimo de **2 horas** (antes, 20 horas-aula); A e B juntas: 2 horas **para cada**; veículo pode ser do "
         "**candidato**"),
        ("**ACC**", "Aulas práticas **dispensadas**; o exame de direção continua"),
        ("**Exame de direção**", "Continua **obrigatório**, no órgão estadual"),
    ]),

    h2("2. Categorias (arts. 143 a 146)"),
    tb(["Cat.", "Conduz"], [0.1, 0.9], [
        ("**A**", "Veículo motorizado de **duas ou três rodas**, com ou sem carro lateral"),
        ("**B**", "Veículo motorizado não abrangido pela A, com **PBT de até 3.500 kg** e lotação de **até 8 lugares**, excluído o motorista"),
        ("**C**", "Veículo motorizado de **carga** com PBT **superior a 3.500 kg** (e os da B)"),
        ("**D**", "Veículo motorizado de **passageiros** com **mais de 8 lugares**, excluído o motorista (e os da B e C)"),
        ("**E**", "**Combinação** em que a unidade tratora se enquadre em B, C ou D e a unidade acoplada tenha **6.000 kg ou mais** de PBT ou "
         "lotação **acima de 8 lugares**; também a combinação com **mais de uma unidade tracionada**"),
    ]),
    bl("**Motor-casa**: a categoria B conduz motor-casa de até **6.000 kg** de PBT ou lotação de até 8 lugares.",
       "**§ 2º-A (Lei 15.503/2026)**: a categoria B também conduz veículo de propulsão **elétrica ou híbrida** com tração predominantemente "
       "elétrica de **até 4.250 kg** de PBT, observados os critérios do CONTRAN. O limite geral da B continua em 3.500 kg.",
       "**Art. 143, § 1º (Lei 14.071/2020)**: para a **categoria C**, o condutor precisa estar habilitado há no mínimo **1 ano na B** e não ter "
       "cometido **mais de uma infração gravíssima** nos últimos **12 meses**.",
       "**Art. 144**: **tratores** e máquinas agrícolas, de terraplenagem, construção ou pavimentação: categorias **C, D ou E**; o **trator de "
       "roda** e os equipamentos para trabalho **agrícola** também com a **B**.",
       "**Art. 146**: para outra categoria, fazem-se os **exames complementares** exigidos."),
    tb(["Art. 145: D, E, coletivo, escolar, emergência e produto perigoso", "Requisito"], [0.46, 0.54], [
        ("**Idade**", "Ser **maior de 21 anos**"),
        ("**Para a D**", "Habilitado há no mínimo **2 anos na B** ou **1 ano na C**"),
        ("**Para a E**", "Habilitado há no mínimo **1 ano na C**"),
        ("**Histórico (Lei 14.071/2020)**", "Não ter cometido **mais de uma infração gravíssima** nos últimos **12 meses**"),
        ("**Cursos**", "**Curso especializado** e de prática veicular em situação de risco (CONTRAN)"),
        ("**Ambulância (art. 145-A)**", "Treinamento especializado e **reciclagem a cada 5 anos**"),
    ]),
    trap("Pegadinha: categorias",
         "A categoria **E não** exige “2 anos na D”: exige **1 ano na C**. E o requisito de **21 anos** vale também para quem quer conduzir "
         "**escolar, emergência ou produto perigoso**, mesmo na categoria B ou C. Desde a Lei 14.071/2020, o histórico exigido para C, D e E "
         "é não ter **mais de uma gravíssima** em 12 meses (antes, qualquer grave ou gravíssima impedia)."),

    h2("3. Exames (arts. 147 a 148-A)"),
    bl("**Exames (art. 147)**: aptidão **física e mental**; **escrito** sobre legislação de trânsito; noções de **primeiros socorros**; "
       "**direção veicular**, na via pública, em veículo da categoria pretendida.",
       "**Avaliação psicológica**: na **primeira habilitação** e, nas renovações, para quem exerce **atividade remunerada** ao veículo (EAR, que "
       "consta da CNH).",
       "Indícios de deficiência ou de **doença progressiva** permitem que o perito **reduza** os prazos de validade.",
       "**Art. 148, §§ 6º e 7º (Lei 15.428/2026)**: exames feitos por **médicos e psicólogos peritos** com título de especialista, autorizados "
       "pelo órgão máximo de trânsito da União; valores por **preço público** nacional, corrigido anualmente pelo **IPCA**.",
       "**Art. 152**: o exame de direção é feito perante **comissão de 3 membros**, ao menos um habilitado em categoria **igual ou superior** à "
       "pretendida; **militares** com curso de formação de condutor na corporação podem ser **dispensados** dos exames já feitos."),
    tb(["Exame de aptidão física e mental (art. 147, § 2º)", "Renovação"], [0.6, 0.4], [
        ("Condutor com **menos de 50 anos**", "A cada **10 anos**"),
        ("Condutor com **50 anos ou mais e menos de 70**", "A cada **5 anos**"),
        ("Condutor com **70 anos ou mais**", "A cada **3 anos**"),
    ]),
    tb(["Exame toxicológico (art. 148-A)", "Regra"], [0.4, 0.6], [
        ("**Quem**", "Categorias **C, D e E**, para **obter e renovar**; e, pela Lei 15.153/2025 (§ 10), também a **primeira habilitação** "
         "nas categorias **A e B**"),
        ("**Periodicidade**", "Novo exame a cada **2 anos e 6 meses** para condutores de C, D e E com **menos de 70 anos**"),
        ("**Resultado positivo**", "**Suspensão** do direito de dirigir por **3 meses**, levantada com novo exame **negativo**"),
        ("**Não realização**", "Impede **obter ou renovar** a CNH; após **30 dias** do vencimento, é infração gravíssima (arts. 165-B e 165-D)"),
        ("**Aviso**", "O condutor é avisado do vencimento com **30 dias** de antecedência"),
    ]),

    h2("4. Permissão para Dirigir e CNH"),
    key("Art. 148, §§ 2º a 4º",
        "Ao candidato aprovado, confere-se a **Permissão para Dirigir**, válida por **1 ano**. A **CNH** é conferida ao fim desse ano, desde que o "
        "condutor **não** tenha cometido infração **grave ou gravíssima** nem seja **reincidente em média**. Sem isso, o candidato **reinicia todo "
        "o processo** de habilitação."),
    bl("**Art. 159 (Lei 15.428/2026)**: a CNH é emitida em meio **físico ou digital**, à escolha do condutor, com **foto, nome e CPF**, tem **fé "
       "pública** e equivale a **documento de identidade** em todo o território nacional.",
       "O **porte** da CNH ou da Permissão é obrigatório ao dirigir, **dispensado** quando o agente puder **consultar o sistema**.",
       "A validade da CNH acompanha a validade do **exame de aptidão física e mental**.",
       "**Art. 268-A, § 7º (Lei 15.428/2026)**: o condutor inscrito no **Registro Nacional Positivo de Condutores (RNPC)**, ao fim da validade "
       "da CNH ou da ACC, tem a habilitação **renovada automaticamente**, dispensados os procedimentos do art. 147, **exceto os exames de "
       "aptidão física e mental**.",
       "**RNPC**: cadastro **voluntário** (exige autorização do condutor) de quem **não cometeu infração pontuável** nos últimos **12 meses**."),
    trap("Pegadinha: renovação automática",
         "A renovação automática **não dispensa** o exame médico (aptidão física e mental): o Congresso retirou essa dispensa da MP 1.327/2025 "
         "ao convertê-la na Lei 15.428/2026."),

    h2("5. Infrações e novos exames (arts. 160 a 164)"),
    tb(["Art. 162: dirigir veículo...", "Natureza e penalidade"], [0.6, 0.4], [
        ("**I** — **sem possuir** CNH, Permissão ou ACC", "**Gravíssima**, multa **3 vezes**; retenção até apresentar condutor habilitado"),
        ("**II** — com CNH **cassada** ou com o direito de dirigir **suspenso**", "**Gravíssima**, multa **3 vezes**; recolhimento e retenção"),
        ("**III** — com habilitação de **categoria diferente** da do veículo", "**Gravíssima**, multa **2 vezes**; retenção"),
        ("**V** — com CNH **vencida há mais de 30 dias**", "**Gravíssima**; recolhimento da CNH e retenção"),
        ("**VI** — **sem lentes** corretoras, aparelho auditivo, prótese ou adaptações exigidas", "**Gravíssima**; retenção até sanar"),
    ]),
    bl("**Arts. 163 e 164**: **entregar** a direção ou **permitir** que pessoa nas condições do art. 162 tome posse do veículo sujeita às "
       "**mesmas penalidades** e medidas.",
       "**Art. 160**: o condutor **condenado por delito de trânsito** faz **novos exames** para voltar a dirigir, mesmo com **prescrição** "
       "reconhecida. Envolvido em **sinistro grave**, pode ser submetido aos exames a juízo da autoridade **estadual**, com ampla defesa, que "
       "pode **apreender** a habilitação até a aprovação."),

    h2("6. Como o Cebraspe cobra"),
    bl("**18 anos**, ler e escrever, identidade; **21 anos** para D, E, coletivo, escolar, emergência e produto perigoso.",
       "**C**: 1 ano na B. **D**: 2 anos na B ou 1 na C. **E**: 1 ano na C.",
       "**Aptidão**: 10, 5 e 3 anos. **Toxicológico**: C, D, E a cada 2 anos e 6 meses; e na 1ª habilitação A e B.",
       "**Permissão**: 1 ano; CNH só sem **grave, gravíssima** ou reincidência em **média**.",
       "**CNH vencida**: até **30 dias** ainda não há a infração do art. 162, V.",
       "**Novidades**: autoescola opcional (2 h de aula), CNH digital como identidade, renovação automática **com** exame médico, B até "
       "4.250 kg para elétricos."),
]

QUIZ = quiz([
    ("C", "São requisitos para a habilitação ser penalmente imputável, saber ler e escrever e possuir documento de identidade.", "Art. 140."),
    ("E", "A categoria B habilita a conduzir veículo de passageiros com até dez lugares, excluído o motorista.",
     "Até 8 lugares, excluído o motorista (art. 143, II)."),
    ("C", "Para habilitar-se na categoria D, o condutor deve ser maior de 21 anos e estar habilitado há, no mínimo, dois anos na categoria B "
     "ou um ano na categoria C.", "Art. 145."),
    ("E", "Para habilitar-se na categoria E, o condutor deve estar habilitado há, no mínimo, dois anos na categoria D.",
     "Basta um ano na categoria C (art. 145, II, b)."),
    ("C", "O exame de aptidão física e mental deve ser renovado a cada cinco anos pelo condutor com 50 anos ou mais e menos de 70 anos.",
     "Art. 147, § 2º, II."),
    ("E", "O condutor das categorias C, D ou E, com menos de 70 anos, deve refazer o exame toxicológico a cada cinco anos.",
     "A cada 2 anos e 6 meses (art. 148-A, § 2º)."),
    ("C", "A Permissão para Dirigir tem validade de um ano.", "Art. 148, § 2º."),
    ("E", "O permissionário que cometer uma única infração de natureza média durante o ano da Permissão não poderá obter a CNH.",
     "O impedimento é infração grave, gravíssima ou reincidência em média (art. 148, § 3º)."),
    ("C", "A CNH pode ser emitida em meio físico ou digital e equivale a documento de identidade em todo o território nacional.",
     "Art. 159 (Lei 15.428/2026)."),
    ("E", "O trator de roda destinado a trabalhos agrícolas só pode ser conduzido na via pública por condutor habilitado nas categorias C, D ou E.",
     "Também pela categoria B (art. 144, parágrafo único)."),
    ("C", "Um motorista habilitado há três anos na categoria B, com 25 anos de idade e sem infrações, pretende dirigir uma van escolar. Além "
     "da categoria adequada, ele precisa de aprovação em curso especializado.", "Art. 145: idade e histórico atendidos; falta o curso."),
    ("E", "Um condutor com 20 anos, habilitado na categoria B há dois anos, pode conduzir ambulância, desde que faça o curso especializado.",
     "É preciso ser maior de 21 anos (art. 145, I)."),
    ("C", "Um condutor é abordado com a CNH vencida há quinze dias. Ainda não está configurada a infração de dirigir com habilitação vencida.",
     "A infração exige vencimento há mais de 30 dias (art. 162, V)."),
    ("E", "Um condutor habilitado somente na categoria A é flagrado conduzindo um automóvel. Como possui CNH, comete apenas infração leve por "
     "irregularidade documental.", "Categoria diferente: gravíssima, multa duas vezes (art. 162, III)."),
    ("C", "O proprietário que entrega a direção de seu veículo a pessoa não habilitada sujeita-se às mesmas penalidades previstas para quem "
     "dirige sem habilitação.", "Art. 163."),
    ("E", "Condutor inscrito no RNPC tem a CNH renovada automaticamente, dispensado inclusive o exame de aptidão física e mental.",
     "A dispensa não alcança o exame de aptidão física e mental (art. 268-A, § 7º)."),
    ("C", "Pela Resolução CONTRAN 1.020/2025, a carga horária mínima de aulas práticas para a primeira habilitação é de duas horas, podendo o "
     "candidato usar instrutor autônomo autorizado.", "Autoescola deixou de ser obrigatória."),
    ("E", "O condutor condenado por crime de trânsito fica dispensado de novos exames para voltar a dirigir se for reconhecida a prescrição.",
     "Os novos exames são exigidos independentemente da prescrição (art. 160)."),
    ("C", "A categoria B passou a permitir a condução de veículo elétrico de até 4.250 kg de peso bruto total, observados os critérios do "
     "CONTRAN.", "Art. 143, § 2º-A (Lei 15.503/2026)."),
    ("E", "O exame toxicológico é exigido exclusivamente dos condutores das categorias C, D e E.",
     "A Lei 15.153/2025 estendeu a exigência à primeira habilitação nas categorias A e B (art. 148-A, § 10)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 140 a 164 e 268-A, com as Leis 14.071/2020, 14.599/2023, 15.153/2025 (partes promulgadas em "
    "dezembro de 2025), 15.428/2026 e 15.503/2026.",
    "Resolução CONTRAN 1.020/2025 (habilitação; substituiu a Resolução 789/2020).",
    SRC_A,
]
