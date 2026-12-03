# -- coding: utf-8 --
"""Direito Penal Militar · Penas: espécies e aplicação — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-05"

MATERIAL = material(
    "dpm-penas-02", "DPM", TOPIC, "aprofundado",
    "Penas no CPM: espécies e aplicação", "Direito Penal Militar · Parte Geral",
    "penal_militar_penas_aprofundado", "Penal_Militar_Penas_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 55 a 109",
    ["Penas no CPM", "espécies e aplicação"],
    ["Penas principais e acessórias, aplicação, concurso de crimes, sursis e livramento",
     "condicional após a Lei 14.688/2023, com 20 questões no estilo Cebraspe."],
    [("01", "Penas principais", "morte, reclusão, detenção, prisão e impedimento"),
     ("02", "Aplicação", "circunstâncias, agravantes, atenuantes e sistema trifásico"),
     ("03", "Concurso de crimes", "material, formal, continuado e limite de 30 anos"),
     ("04", "Sursis e livramento", "prazos, requisitos e crimes em que não cabem"),
     ("05", "Penas acessórias", "perda do posto, indignidade, exclusão e efeitos da condenação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Penas: espécies e aplicação — Direito Penal Militar",
    "Base: CPM, arts. 55 a 109, com a redação da Lei 14.688/2023; CF, arts. 5º, XLVII, e 142, § 3º, VI e VII.", 110)

THEORY = [
    exam("Como estudar este material",
         "A **Lei 14.688/2023** mudou bastante esta parte: revogou a **suspensão do exercício do posto** e a **reforma** como penas principais, "
         "adotou o **sistema trifásico**, criou o **concurso formal** com fração do CP comum e reescreveu o **crime continuado** e o **sursis**. "
         "Questões antigas podem estar **desatualizadas**. Decore: **morte** só em guerra, por **fuzilamento**; limites de **30 anos** (reclusão) e "
         "**15 anos** (detenção) na unificação; **conversão em prisão** da pena de até 2 anos do militar."),

    h2("1. Penas principais"),
    tb(["Pena (art. 55)", "Regra"], [0.22, 0.78], [
        ("**Morte**", "Só em **guerra declarada** (CF, art. 5º, XLVII, a); executada por **fuzilamento** (art. 56). Após o trânsito, é comunicada ao "
         "**Presidente da República** e só pode ser executada **7 dias** depois, salvo em zona de operações de guerra, quando o exigir o interesse da "
         "ordem e da disciplina (art. 57)"),
        ("**Reclusão**", "De **1 a 30 anos** (art. 58)"),
        ("**Detenção**", "De **30 dias a 10 anos** (art. 58)"),
        ("**Prisão**", "Resulta da **conversão** da reclusão ou detenção **de até 2 anos** imposta a **militar**, quando não cabível o sursis: cumprida pelo "
         "**oficial** em recinto de estabelecimento militar e pela **praça** em estabelecimento penal militar, separada de presos disciplinares ou "
         "condenados a mais de 2 anos (art. 59)"),
        ("**Impedimento**", "O condenado fica obrigado a **permanecer no recinto da unidade**, sem prejuízo da instrução militar (art. 63); é a pena da "
         "**insubmissão**"),
    ]),
    trap("O que foi revogado",
         "A **suspensão do exercício do posto, graduação, cargo ou função** e a **reforma** deixaram de ser penas principais (alíneas f e g do art. 55 e "
         "arts. 64 e 65 revogados pela Lei 14.688/2023)."),
    bl("Pena **superior a 2 anos** imposta a **militar**: cumprida em **penitenciária militar** ou, na falta, em estabelecimento prisional civil, "
       "com o regime da lei comum (art. 61). O **civil** cumpre a pena em estabelecimento prisional civil (art. 62)."),

    h2("2. Aplicação da pena"),
    bl("**Pena-base** (art. 69): o juiz atende à **gravidade do crime** e à **personalidade do réu**, considerando a intensidade do dolo ou grau da "
       "culpa, a maior ou menor extensão do dano, os meios, o modo de execução, os motivos, as circunstâncias de tempo e lugar, os antecedentes e a "
       "atitude de insensibilidade, indiferença ou arrependimento após o crime.",
       "**Sistema trifásico** (art. 77, Lei 14.688/2023): pena-base, depois **atenuantes e agravantes**, por último **causas de diminuição e de aumento**. "
       "Salvo nas causas de aumento e diminuição, a pena **não sai** dos limites mínimo e máximo cominados.",
       "Quando a lei manda aumentar ou diminuir sem fixar a fração, o juiz usa entre **1/5 e 1/3** (art. 73).",
       "Nas **causas especiais** de aumento ou diminuição, o juiz **não fica adstrito** aos limites da pena cominada ao crime, mas apenas aos da **espécie "
       "de pena** (art. 76)."),
    tb(["Agravantes (art. 70), entre outras", "Atenuantes (art. 72)"], [0.5, 0.5], [
        ("**Reincidência**; motivo **fútil ou torpe**", "Agente **menor de 21** ou **maior de 70** anos"),
        ("**Embriaguez** preordenada ou voluntária (só para o **militar**)", "**Comportamento anterior meritório**"),
        ("Traição, emboscada, veneno, tortura, fogo, explosivo, meio cruel", "Motivo de **relevante valor social ou moral**"),
        ("Contra ascendente, descendente, irmão ou cônjuge", "Procurar **reparar** ou minorar as consequências"),
        ("Contra **criança**, **maior de 60**, enfermo, **gestante** ou **pessoa com deficiência**", "**Violenta emoção** provocada por ato injusto da vítima"),
        ("**Estando de serviço**; com emprego de **arma, material ou instrumento de serviço** (só para militar)", "**Confissão espontânea** da autoria"),
    ]),
    bl("**Reincidência** (art. 71): nova infração após o trânsito em julgado de condenação anterior, no país ou no estrangeiro; **não prevalece** se "
       "decorreram **mais de 5 anos** entre o cumprimento ou a extinção da pena e o novo crime. Não se consideram os crimes **anistiados**.",
       "Havendo mais de uma agravante ou atenuante, o juiz **pode limitar-se a uma só** (art. 74). No concurso entre elas, preponderam os **motivos**, a "
       "**personalidade** e a **reincidência** (art. 75)."),

    h2("3. Concurso de crimes"),
    tb(["Espécie", "Regra (Lei 14.688/2023)"], [0.24, 0.76], [
        ("**Material** (art. 79)", "Duas ou mais ações ou omissões, dois ou mais crimes: **somam-se** as penas; executa-se primeiro a **reclusão**"),
        ("**Formal** (art. 79-A)", "Uma ação ou omissão, dois ou mais crimes: aplica-se a pena mais grave, ou uma delas se iguais, **aumentada de 1/6 até a "
         "metade**; se dolosa e com **desígnios autônomos**, as penas se **somam**; nunca acima do concurso material"),
        ("**Continuado** (art. 80)", "Crimes da **mesma espécie**, com condições semelhantes de tempo, lugar e modo: pena de um só, a mais grave, **aumentada de "
         "1/6 a 2/3**; nos crimes **dolosos com violência ou grave ameaça** contra vítimas diferentes, pode chegar **ao triplo**"),
    ]),
    bl("**Limite da pena unificada** (art. 81): não pode ultrapassar **30 anos** (reclusão) ou **15 anos** (detenção). Para efeito de graduação e "
       "tentativa, a **pena de morte** corresponde à **reclusão de 30 anos**.",
       "As penas **não privativas de liberdade** aplicam-se **integralmente**, ainda que previstas para um só dos crimes concorrentes (art. 83)."),

    h2("4. Sursis e livramento condicional"),
    tb(["", "Suspensão condicional da pena (art. 84)", "Livramento condicional (art. 89)"], [0.18, 0.41, 0.41], [
        ("Pena", "Privativa de liberdade **até 2 anos** (até 4 anos se o condenado for **maior de 70** ou por razões de **saúde**)", "Reclusão ou detenção "
         "**igual ou superior a 2 anos**"),
        ("Prazo ou cumprimento", "Período de prova de **3 a 5 anos** (reclusão) ou **2 a 4 anos** (detenção); **4 a 6 anos** no caso do maior de 70 ou doente",
         "Cumprida **metade** da pena (primário) ou **dois terços** (reincidente); **um terço** se primário e menor de 21 ou maior de 70"),
        ("Requisitos", "**Sem condenação irrecorrível** anterior por crime (salvo a regra do art. 71, § 1º) e circunstâncias judiciais favoráveis", "Reparação "
         "do dano, salvo impossibilidade; **boa conduta** e prognóstico favorável; parecer do **Conselho Penitenciário**"),
        ("Não cabe", "Em **tempo de guerra**; em tempo de paz, nos crimes contra a segurança nacional, **aliciação e incitamento**, **violência contra "
         "superior** ou militar de serviço, **desrespeito** a superior, **insubordinação**, **deserção** e outros do art. 88", "Em **tempo de guerra** (art. "
         "96); em tempo de paz, crimes como **motim, revolta**, aliciação, incitamento e violência contra superior exigem **2/3** da pena (art. 97)"),
    ]),
    bl("O sursis **não se estende** às **penas acessórias** (art. 84, § 1º).",
       "**Revogação obrigatória** do sursis: condenação irrecorrível por **crime doloso**, na Justiça Militar ou comum, ou não reparação do dano sem "
       "motivo justificado. **Facultativa**: descumprimento de condição ou **punição disciplinar grave** do militar (art. 86)."),

    h2("5. Penas acessórias e efeitos da condenação"),
    tb(["Pena acessória (art. 98)", "Quando se aplica"], [0.3, 0.7], [
        ("**Perda do posto e da patente**", "**Oficial** condenado a pena privativa **superior a 2 anos**, por crime comum ou militar, desde que submetido ao "
         "julgamento do art. 142, § 3º, VI, da CF (**tribunal militar permanente**, ou **tribunal especial** em guerra) (art. 99); importa perda das "
         "condecorações"),
        ("**Indignidade** para o oficialato", "Qualquer que seja a pena, nos crimes de **traição, espionagem, cobardia** e em outros listados, como furto, "
         "roubo, estelionato e peculato (art. 100)"),
        ("**Incompatibilidade** com o oficialato", "Crimes contra a segurança externa dos arts. **141 e 142** (art. 101)"),
        ("**Exclusão das Forças Armadas**", "**Praça** condenada a pena privativa **superior a 2 anos** (art. 102)"),
        ("**Perda da função pública**", "Condenado por crime com **abuso de poder** ou violação de dever da função, ou a pena **superior a 2 anos** (art. 103)"),
        ("**Inabilitação** para função pública", "De **2 a 20 anos**, para condenado a **reclusão superior a 4 anos** em crime com abuso de poder ou violação de "
         "dever (art. 104)"),
        ("**Incapacidade** para poder familiar, tutela ou curatela", "Crime doloso punido com reclusão contra outro titular do poder familiar, filho, "
         "tutelado ou curatelado (art. 105)"),
        ("**Suspensão dos direitos políticos**", "Durante a execução da pena ou da medida de segurança (art. 106)"),
    ]),
    bl("A pena acessória deve constar **expressamente da sentença**, salvo nos casos dos arts. 99, 103, II, e 106 (art. 107).",
       "A execução das penas acessórias é **imprescritível** (art. 130).",
       "**Efeitos da condenação** (art. 109): tornar certa a obrigação de **reparar o dano** e a **perda**, em favor da Fazenda, dos instrumentos ilícitos e do "
       "**produto ou proveito** do crime, ressalvado o direito do lesado ou do terceiro de boa-fé."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Morte**: só em guerra declarada, **fuzilamento**, **7 dias** após comunicação ao Presidente.",
       "**Limites**: reclusão **1 a 30**; detenção **30 dias a 10 anos**; unificação **30** (reclusão) e **15** (detenção).",
       "**Prisão**: conversão da pena **até 2 anos** do **militar**.",
       "**Revogadas**: suspensão do exercício do posto e **reforma** como penas principais.",
       "**Concurso formal**: **1/6 até metade**; continuado: **1/6 a 2/3** (até o **triplo** com violência).",
       "**Sursis**: até **2 anos**; **não cabe** em guerra nem em deserção, insubordinação e violência contra superior.",
       "**Perda do posto**: oficial, pena **> 2 anos**, julgado pelo **tribunal militar**."),
]

QUIZ = quiz([
    ("C", "A pena de morte no CPM é executada por fuzilamento.", "Art. 56."),
    ("E", "A sentença definitiva de condenação à morte pode ser executada imediatamente em qualquer caso.", "Só 7 dias após a comunicação ao Presidente, salvo em zona de operações de guerra (art. 57)."),
    ("C", "A reclusão no CPM tem limite mínimo de um ano e máximo de trinta anos.", "Art. 58."),
    ("E", "A detenção no CPM varia de seis meses a cinco anos.", "Varia de 30 dias a 10 anos (art. 58)."),
    ("C", "A pena de reclusão ou de detenção de até dois anos aplicada a militar converte-se em pena de prisão, quando não cabível o sursis.", "Art. 59."),
    ("E", "A reforma continua prevista como pena principal no CPM.", "Foi revogada pela Lei 14.688/2023."),
    ("C", "O impedimento obriga o condenado a permanecer no recinto da unidade, sem prejuízo da instrução militar.", "Art. 63."),
    ("E", "No CPM, a aplicação da pena não segue o sistema trifásico.", "O art. 77, com a redação da Lei 14.688/2023, adota as três fases."),
    ("C", "Ser o agente menor de vinte e um ou maior de setenta anos é circunstância atenuante.", "Art. 72, I."),
    ("E", "A embriaguez voluntária agrava a pena de qualquer agente, civil ou militar.", "Agrava só quando praticada por militar (art. 70, parágrafo único)."),
    ("C", "Para efeito de reincidência, não prevalece a condenação anterior se decorreram mais de cinco anos entre o cumprimento ou a extinção da pena e a infração posterior.", "Art. 71, § 1º."),
    ("E", "No concurso formal do CPM, aplica-se a pena mais grave aumentada de um terço até o dobro.", "Aumento de 1/6 até a metade (art. 79-A)."),
    ("C", "No crime continuado doloso com violência contra vítimas diferentes, a pena pode ser aumentada até o triplo.", "Art. 80, parágrafo único."),
    ("E", "A pena unificada de detenção pode chegar a trinta anos.", "O limite da detenção é de 15 anos (art. 81)."),
    ("C", "O sursis pode ser concedido para pena privativa de liberdade não superior a dois anos.", "Art. 84."),
    ("E", "O sursis é cabível no crime de deserção, desde que o réu seja primário.", "Não se aplica à deserção (art. 88, II)."),
    ("C", "Em tempo de guerra, não se aplicam o sursis nem o livramento condicional.", "Arts. 88, I, e 96."),
    ("E", "O livramento condicional exige o cumprimento de um terço da pena pelo condenado primário, em regra.", "Exige metade (primário) ou dois terços (reincidente) (art. 89)."),
    ("C", "O oficial condenado a pena privativa de liberdade superior a dois anos perde o posto e a patente, desde que submetido ao julgamento previsto no art. 142, § 3º, VI, da Constituição.", "Art. 99."),
    ("E", "A praça condenada a pena privativa de liberdade de um ano é excluída das Forças Armadas.", "A exclusão exige pena superior a 2 anos (art. 102)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 55 a 109, com a redação da Lei 14.688/2023; CF, arts. 5º, XLVII, e 142, § 3º.", SRC_A]
