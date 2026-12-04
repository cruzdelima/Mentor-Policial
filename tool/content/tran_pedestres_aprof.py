# -- coding: utf-8 --
"""Legislação de Trânsito · Pedestres e condutores de veículos não motorizados — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-03"

MATERIAL = material(
    "tran-pedestres-02", "TRAN", TOPIC, "aprofundado",
    "Pedestres e condutores de veículos não motorizados", "Legislação de Trânsito · CTB",
    "transito_pedestres_aprofundado", "Transito_Pedestres_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 58, 59 e 68 a 71",
    ["Pedestres e", "ciclistas"],
    ["Circulação de pedestres e bicicletas, travessia, prioridade nas faixas",
     "e as infrações ligadas ao tema, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos", "calçada, passeio, ciclovia, ciclofaixa, bicicleta"),
     ("02", "Bicicletas", "arts. 58 e 59 e equipamentos obrigatórios"),
     ("03", "Pedestres", "art. 68: passeio, acostamento e pista"),
     ("04", "Travessia e prioridade", "arts. 69 a 71"),
     ("05", "Infrações ligadas ao tema", "arts. 201, 214, 220, 244, 247, 254 e 255"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Pedestres e condutores de veículos não motorizados — Legislação de Trânsito",
    "Base: CTB, arts. 58, 59, 68 a 71, 105, VI, e infrações correlatas; Anexo I.", 80)

THEORY = [
    exam("Como estudar este material",
         "Tópico curto e muito cobrado em **situações**: pedestre em rodovia sem acostamento, ciclista desmontado, travessia com o semáforo "
         "abrindo. Grave os **sentidos**: a bicicleta anda **no mesmo sentido** dos carros; o pedestre na **via rural** anda **contra** o "
         "fluxo. E os números: **50 metros** até a faixa e **1,50 m** de distância lateral do ciclista."),

    h2("1. Conceitos do Anexo I"),
    tb(["Termo", "Definição (resumida)"], [0.22, 0.78], [
        ("**Calçada**", "Parte da via, normalmente **segregada e em nível diferente**, não destinada a veículos, reservada aos **pedestres** e, "
         "quando possível, a mobiliário urbano, sinalização e vegetação"),
        ("**Passeio**", "Parte da calçada **ou da pista**, separada por pintura ou elemento físico, livre de interferências, para circulação "
         "**exclusiva de pedestres** e, **excepcionalmente**, de ciclistas"),
        ("**Ciclovia**", "Pista própria para ciclos, **separada fisicamente** do tráfego comum"),
        ("**Ciclofaixa**", "Parte da **pista de rolamento** destinada aos ciclos, delimitada por **sinalização específica**"),
        ("**Bicicleta**", "Veículo de **propulsão humana**, de duas rodas, **não similar** à motocicleta, à motoneta e ao ciclomotor"),
        ("**Ciclo**", "Veículo de pelo menos duas rodas a **propulsão humana**"),
    ]),
    trap("Pegadinha: calçada x passeio",
         "Os dois não são sinônimos perfeitos: o **passeio** é a parte da calçada (ou da pista) **livre** para a circulação de pedestres. Ciclovia "
         "é **separada fisicamente**; ciclofaixa é só **pintada** na pista."),

    h2("2. Bicicletas (arts. 58 e 59)"),
    key("Art. 58",
        "Nas vias urbanas e nas rurais de pista dupla, a bicicleta circula nas **ciclovias, ciclofaixas ou acostamentos**; na falta deles, nos "
        "**bordos da pista de rolamento**, **no mesmo sentido** de circulação regulamentado para a via, com **preferência sobre os veículos "
        "automotores**."),
    bl("**Parágrafo único**: a autoridade de trânsito pode autorizar a circulação de bicicletas **em sentido contrário** ao fluxo dos "
       "automotores, desde que o trecho tenha **ciclofaixa**.",
       "**Art. 59**: desde que **autorizada e sinalizada** pelo órgão com circunscrição sobre a via, é permitida a circulação de bicicletas "
       "**nos passeios**.",
       "**Art. 68, § 1º**: o **ciclista desmontado** empurrando a bicicleta **equipara-se ao pedestre** em direitos e deveres.",
       "**Equipamentos obrigatórios (art. 105, VI)**: **campainha**, sinalização noturna **dianteira, traseira, lateral e nos pedais**, e "
       "**espelho retrovisor do lado esquerdo**.",
       "Bicicletas elétricas e equipamentos **autopropelidos** (patinetes) são disciplinados pelo CONTRAN (velocidade de fabricação de até "
       "**32 km/h**); o **ciclomotor**, ao contrário, é veículo automotor e exige **ACC ou categoria A**."),

    h2("3. Circulação de pedestres (art. 68)"),
    tb(["Situação", "Onde o pedestre circula"], [0.32, 0.68], [
        ("**Regra (caput)**", "**Passeios** ou passagens apropriadas das vias **urbanas** e **acostamentos** das vias **rurais**"),
        ("**Área urbana sem passeio (§ 2º)**", "Na pista, com **prioridade** sobre os veículos, pelos **bordos**, em **fila única**, salvo locais "
         "proibidos pela sinalização ou situação de insegurança"),
        ("**Via rural sem acostamento (§ 3º)**", "Na pista, com **prioridade**, pelos **bordos**, em **fila única**, em **sentido contrário** ao "
         "deslocamento dos veículos"),
        ("**Trechos urbanos de vias rurais e obras de arte (§ 5º)**", "Deve ser previsto **passeio**; nessas condições, o pedestre **não** usa o "
         "acostamento"),
        ("**Calçada obstruída (§ 6º)**", "O órgão deve assegurar **sinalização e proteção** para a circulação dos pedestres"),
    ]),
    bl("A autoridade pode permitir o uso de **parte da calçada** para outros fins, desde que **não prejudique** o fluxo de pedestres (caput)."),
    trap("Pegadinha: sentido do pedestre",
         "Só na **via rural** sem acostamento a lei manda o pedestre andar em **sentido contrário** ao dos veículos (para ver quem vem). Na "
         "área **urbana** sem passeio, a lei fala em bordos e fila única, **sem** fixar o sentido."),

    h2("4. Travessia e prioridade (arts. 69 a 71)"),
    key("Art. 69",
        "Para cruzar a pista, o pedestre toma precauções levando em conta a **visibilidade, a distância e a velocidade** dos veículos, usando "
        "**sempre** as faixas ou passagens a ele destinadas sempre que existirem numa distância de **até 50 metros**."),
    bl("**Sem faixa**: o cruzamento é feito em **sentido perpendicular** ao eixo da via (inciso I).",
       "**Com semáforo de pedestres**: obedecer às **luzes**; **sem foco de pedestres**: aguardar que o **semáforo ou o agente** interrompa o "
       "fluxo de veículos (inciso II).",
       "**Nas interseções sem faixa**: atravessar **na continuação da calçada**, sem entrar na pista antes de se certificar e, iniciada a "
       "travessia, **sem aumentar o percurso, demorar-se ou parar** sem necessidade (inciso III).",
       "**Art. 70**: quem atravessa **sobre as faixas** tem **prioridade** de passagem, **exceto** nos locais com **semáforo**, onde valem as "
       "indicações luminosas.",
       "**Art. 70, parágrafo único**: com semáforo, dá-se **preferência** ao pedestre que **não concluiu** a travessia, **mesmo** que o sinal "
       "mude e libere os veículos.",
       "**Art. 71**: o órgão com circunscrição sobre a via mantém **obrigatoriamente** as faixas e passagens em boas condições de "
       "**visibilidade, higiene, segurança e sinalização**."),

    h2("5. Infrações ligadas ao tema"),
    tb(["Conduta", "Natureza"], [0.7, 0.3], [
        ("Deixar de guardar **1,50 m** de distância lateral ao passar ou ultrapassar **bicicleta** (art. 201)", "**Média**"),
        ("Não dar preferência a pedestre ou veículo não motorizado **na faixa** a ele destinada (art. 214, I)", "**Gravíssima**"),
        ("... que **não concluiu** a travessia, mesmo com sinal verde para o veículo (art. 214, II)", "**Gravíssima**"),
        ("... **pessoa com deficiência, criança, idoso ou gestante** (art. 214, III)", "**Gravíssima**"),
        ("... que **iniciou** a travessia, mesmo sem sinalização a ele destinada (art. 214, IV)", "**Grave**"),
        ("... que atravessa a **via transversal** para onde o veículo se dirige (art. 214, V)", "**Grave**"),
        ("Deixar de **reduzir a velocidade** ao ultrapassar **ciclista** (art. 220, XIII)", "**Grave**"),
        ("Não conduzir **pelo bordo**, em fila única, veículos de propulsão humana ou tração animal, sem acostamento ou faixa própria (art. 247)",
         "**Média**"),
        ("Conduzir **bicicleta em passeio** onde não é permitido, ou de forma **agressiva** (art. 255)", "**Média** + remoção da bicicleta"),
        ("**Pedestre** (art. 254): andar na pista fora da travessia permitida; cruzar em **viadutos, pontes ou túneis** sem permissão; "
         "atravessar **dentro das áreas de cruzamento** sem sinalização para isso; usar a via para folguedos e agrupamentos sem autorização; "
         "andar fora da faixa, passarela ou passagem; desobedecer à sinalização", "**Leve**, multa de **50%** do valor da leve"),
    ]),
    nt("Para os ciclos, o art. 244, § 1º, também pune conduzir passageiro **fora da garupa** ou do assento especial, transitar em **vias de "
       "trânsito rápido ou rodovias** (salvo onde houver acostamento ou faixa própria) e transportar **crianças** sem condições de cuidar da "
       "própria segurança."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Bicicleta**: mesmo sentido dos carros, com preferência sobre os automotores; contramão só com **ciclofaixa** e autorização; passeio só "
       "se **autorizado e sinalizado**.",
       "**Ciclista desmontado** = pedestre.",
       "**Pedestre em via rural** sem acostamento: bordo, fila única, **contra o fluxo**.",
       "**50 metros**: distância até a faixa que obriga seu uso.",
       "**Semáforo**: prioridade a quem **não concluiu** a travessia.",
       "**1,50 m** de distância da bicicleta; pedestre infrator paga **50%** da multa leve."),
]

QUIZ = quiz([
    ("C", "Na ausência de ciclovia, ciclofaixa ou acostamento, a bicicleta deve circular nos bordos da pista de rolamento, no mesmo sentido de "
     "circulação regulamentado para a via, com preferência sobre os veículos automotores.", "Art. 58."),
    ("E", "A circulação de bicicletas em sentido contrário ao fluxo dos veículos automotores é vedada em qualquer hipótese.",
     "Pode ser autorizada, desde que o trecho tenha ciclofaixa (art. 58, parágrafo único)."),
    ("C", "A circulação de bicicletas nos passeios é permitida desde que autorizada e devidamente sinalizada pelo órgão com circunscrição "
     "sobre a via.", "Art. 59."),
    ("E", "Ciclovia é a parte da pista de rolamento destinada à circulação exclusiva de ciclos, delimitada por sinalização específica.",
     "Essa é a ciclofaixa; a ciclovia é separada fisicamente do tráfego comum."),
    ("C", "O ciclista desmontado empurrando a bicicleta equipara-se ao pedestre em direitos e deveres.", "Art. 68, § 1º."),
    ("E", "Nas vias rurais, os pedestres devem circular preferencialmente pela pista de rolamento, deixando o acostamento livre para paradas de "
     "emergência dos veículos.", "A regra é o acostamento (art. 68, caput)."),
    ("C", "O pedestre deve utilizar a faixa de travessia sempre que ela existir numa distância de até 50 metros dele.", "Art. 69."),
    ("E", "Onde não houver faixa ou passagem, o pedestre deve atravessar a via em diagonal, para reduzir o tempo de exposição.",
     "Deve atravessar em sentido perpendicular ao eixo da via (art. 69, I)."),
    ("C", "São equipamentos obrigatórios da bicicleta a campainha, a sinalização noturna dianteira, traseira, lateral e nos pedais e o "
     "espelho retrovisor do lado esquerdo.", "Art. 105, VI."),
    ("E", "O pedestre que comete infração de trânsito não pode ser multado, pois as penalidades do CTB dirigem-se apenas a condutores e "
     "proprietários de veículos.", "Art. 254: infração leve, multa de 50% do valor da infração leve."),
    ("C", "Um pedestre caminha à noite por rodovia sem acostamento. Ele deve andar pelo bordo da pista, em fila única, em sentido contrário ao "
     "deslocamento dos veículos.", "Art. 68, § 3º."),
    ("E", "Um pedestre começa a atravessar na faixa com o foco verde para ele; no meio da travessia, o semáforo muda e libera os veículos. A "
     "partir desse momento, o pedestre perde a preferência e deve retornar à calçada.",
     "Dá-se preferência a quem não concluiu a travessia (art. 70, parágrafo único)."),
    ("C", "O condutor que, ao ultrapassar um ciclista, deixa de guardar a distância lateral de 1,50 m comete infração de natureza média.",
     "Art. 201."),
    ("E", "Deixar de dar preferência a pedestre que se encontra na faixa a ele destinada é infração grave.", "É gravíssima (art. 214, I)."),
    ("C", "Deixar de dar preferência ao pedestre que iniciou a travessia, ainda que não haja sinalização a ele destinada, é infração grave.",
     "Art. 214, IV."),
    ("E", "Nos trechos urbanos de vias rurais em que houver passeio para pedestres, estes podem optar entre o passeio e o acostamento.",
     "Nessas condições, não devem usar o acostamento (art. 68, § 5º)."),
    ("C", "Um ciclista que circula em velocidade elevada sobre o passeio onde não é permitida a circulação de bicicletas comete infração média, "
     "sujeita à remoção da bicicleta.", "Art. 255."),
    ("E", "Atravessar a pista dentro de um túnel é conduta permitida ao pedestre, desde que tome as precauções de segurança.",
     "Cruzar pistas em viadutos, pontes ou túneis, salvo permissão, é infração (art. 254)."),
    ("C", "Nos locais com sinalização semafórica, a prioridade do pedestre sobre as faixas segue as indicações luminosas, ressalvada a "
     "preferência de quem ainda não concluiu a travessia.", "Art. 70 e parágrafo único."),
    ("E", "O condutor de veículo de tração animal deve circular pelo centro da pista quando não houver acostamento, para ser visto pelos "
     "demais.", "Deve circular pelo bordo, em fila única (arts. 52 e 247)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 52, 58, 59, 68 a 71, 105, VI, 201, 214, 220, 244, 247, 254 e 255; Anexo I.",
    SRC_A,
]
