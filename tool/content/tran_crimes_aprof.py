# -- coding: utf-8 --
"""Legislação de Trânsito · Crimes de trânsito — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-10"

MATERIAL = material(
    "tran-crimes-02", "TRAN", TOPIC, "aprofundado",
    "Crimes de trânsito", "Legislação de Trânsito · CTB",
    "transito_crimes_aprofundado", "Transito_Crimes_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 291 a 312-B",
    ["Crimes", "de trânsito"],
    ["Disposições gerais, suspensão judicial, agravantes, flagrante e os onze crimes",
     "do CTB com penas e súmulas, com 20 questões no estilo Cebraspe."],
    [("01", "Disposições gerais", "arts. 291 a 301: Lei 9.099/1995, suspensão, multa reparatória"),
     ("02", "Homicídio e lesão culposos", "arts. 302 e 303, com aumentos e qualificadoras"),
     ("03", "Omissão de socorro e fuga", "arts. 304 e 305"),
     ("04", "Embriaguez e racha", "arts. 306 e 308"),
     ("05", "Demais crimes", "arts. 307, 309 a 312-B"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 291 a 312-B (Leis 12.971/2014, 13.546/2017, 14.071/2020 e 14.599/2023); Súmulas 720 do STF e 575 do STJ.", 120)

THEORY = [
    exam("Como estudar este material",
         "Os crimes de trânsito caem em **toda** prova policial. O Cebraspe cobra: as **penas** (sobretudo quais são de **reclusão**), as "
         "**exceções da Lei 9.099/1995** na lesão culposa (álcool, racha e **50 km/h** acima), o **flagrante** do art. 301, a diferença entre "
         "crimes de **perigo abstrato** (306, 310) e **concreto** (309, 311) e as súmulas **720 do STF** e **575 do STJ**."),

    h2("1. Disposições gerais (arts. 291 a 301)"),
    bl("**Art. 291**: aos crimes cometidos **na direção de veículos automotores** aplicam-se o **CP**, o **CPP** e, no que couber, a **Lei "
       "9.099/1995**.",
       "**§ 1º**: na **lesão corporal culposa** aplicam-se a **composição civil**, a **transação penal** e a **representação** (arts. 74, 76 e "
       "88 da Lei 9.099/1995), **exceto** se o agente estiver: **I** — sob influência de **álcool** ou substância psicoativa; **II** — "
       "participando de **racha** ou exibição não autorizada; **III** — em velocidade superior à máxima da via em **50 km/h**. Nessas "
       "hipóteses, instaura-se **inquérito policial** (§ 2º).",
       "**Arts. 292 e 293**: a **suspensão ou proibição** de obter a Permissão ou a CNH pode ser imposta **isolada ou cumulativamente**, com "
       "duração de **2 meses a 5 anos**. Transitada em julgado, o réu entrega o documento em **48 horas**. A penalidade **não corre** enquanto "
       "o condenado estiver **preso**.",
       "**Art. 294**: em qualquer fase, para garantia da **ordem pública**, o juiz pode decretar **cautelarmente** a suspensão ou proibição, "
       "**de ofício**, a requerimento do **MP** ou por **representação da autoridade policial**; cabe **recurso em sentido estrito**, **sem "
       "efeito suspensivo**.",
       "**Art. 296**: se o réu for **reincidente** em crime do CTB, o juiz **aplicará** a suspensão, sem prejuízo das demais sanções.",
       "**Art. 297**: **multa reparatória**, depositada em favor da **vítima**, quando houver **prejuízo material**; não pode superar o "
       "prejuízo demonstrado e é **descontada** da indenização civil."),
    tb(["Art. 298: agravantes", "O crime é cometido..."], [0.12, 0.88], [
        ("**I**", "Com dano potencial para **duas ou mais pessoas** ou grande risco de grave dano patrimonial"),
        ("**II**", "Com veículo **sem placas** ou com placas **falsas ou adulteradas**"),
        ("**III e IV**", "**Sem** Permissão ou CNH, ou com habilitação de **categoria diferente**"),
        ("**V**", "Quando a **profissão** exige cuidados especiais com transporte de **passageiros ou carga**"),
        ("**VI**", "Com veículo **adulterado** em equipamentos que afetem a segurança ou a velocidade"),
        ("**VII**", "Sobre **faixa** destinada a **pedestres**"),
    ]),
    key("Art. 301: flagrante e fiança",
        "Ao condutor envolvido em sinistro **com vítima** **não se imporá prisão em flagrante**, **nem se exigirá fiança**, se ele **prestar "
        "pronto e integral socorro** à vítima."),

    h2("2. Homicídio e lesão corporal culposos (arts. 302 e 303)"),
    tb(["Crime", "Pena"], [0.5, 0.5], [
        ("**Homicídio culposo** na direção de veículo automotor (art. 302)", "**Detenção, 2 a 4 anos**, e suspensão ou proibição"),
        ("**§ 3º**: com capacidade psicomotora alterada por **álcool ou droga**", "**Reclusão, 5 a 8 anos**, e suspensão ou proibição"),
        ("**Lesão corporal culposa** (art. 303)", "**Detenção, 6 meses a 2 anos**, e suspensão ou proibição"),
        ("**§ 2º**: sob efeito de **álcool ou droga** e lesão **grave ou gravíssima**", "**Reclusão, 2 a 5 anos**"),
    ]),
    bl("**Aumento de 1/3 à metade** (art. 302, § 1º, e art. 303, § 1º) se o agente: **I** — **não possuir** Permissão ou CNH; **II** — praticar o "
       "crime **em faixa de pedestres ou na calçada**; **III** — **deixar de prestar socorro**, quando possível sem risco pessoal; **IV** — no "
       "exercício da profissão, conduzir veículo de **transporte de passageiros**.",
       "**Art. 312-B**: nos crimes dos arts. **302, § 3º**, e **303, § 2º** (álcool ou droga), **não** cabe a substituição da pena por "
       "restritiva de direitos do art. 44, I, do CP.",
       "**Art. 312-A**: quando cabível a substituição, a prestação de serviço é em atividades de **resgate, atendimento e recuperação de "
       "vítimas de trânsito** (bombeiros, pronto-socorro, clínicas de recuperação)."),
    trap("Pegadinha: álcool e homicídio",
         "O § 3º do art. 302 é **culposo qualificado**, com **reclusão** de 5 a 8 anos; não exige que o agente quisesse o resultado. Em casos "
         "extremos, a jurisprudência pode reconhecer **dolo eventual** (homicídio doloso do CP, júri), mas isso depende das circunstâncias, não "
         "da simples embriaguez."),

    h2("3. Omissão de socorro e fuga do local (arts. 304 e 305)"),
    bl("**Art. 304**: deixar o condutor, na ocasião do sinistro, de prestar **imediato socorro** à vítima ou, não podendo fazê-lo por justa "
       "causa, de **solicitar auxílio** da autoridade: **detenção, 6 meses a 1 ano, ou multa**, se o fato não constituir crime mais grave.",
       "**Parágrafo único**: responde **ainda que** a omissão seja **suprida por terceiros** ou que a vítima tenha **morte instantânea** ou "
       "**ferimentos leves**.",
       "O art. 304 é **subsidiário**: se o condutor **causou culposamente** a morte ou a lesão e não socorreu, responde pelo art. 302 ou 303 "
       "**com aumento** (§ 1º, III), e não pelo 304.",
       "**Art. 305**: **afastar-se do local** do sinistro para **fugir à responsabilidade penal ou civil**: **detenção, 6 meses a 1 ano, ou "
       "multa**. O STF declarou o tipo **constitucional** (Tema 907): não viola o direito de não produzir prova contra si."),

    h2("4. Embriaguez ao volante e racha (arts. 306 e 308)"),
    key("Art. 306",
        "Conduzir veículo automotor com **capacidade psicomotora alterada** em razão de **álcool ou outra substância psicoativa**: **detenção, 6 "
        "meses a 3 anos**, multa e suspensão ou proibição. Constata-se por concentração **igual ou superior a 6 dg de álcool por litro de "
        "sangue** ou **0,3 mg por litro de ar alveolar**, ou por **sinais** de alteração psicomotora (§ 1º)."),
    bl("**Provas (§ 2º)**: teste de alcoolemia ou toxicológico, exame clínico, perícia, **vídeo**, **prova testemunhal** ou outros meios "
       "admitidos, assegurada a **contraprova**.",
       "No etilômetro, com o desconto do erro máximo admissível, o crime se caracteriza a partir da leitura de **0,34 mg/L** (Res. CONTRAN "
       "1.031/2026).",
       "Crime de **perigo abstrato**: não precisa provar que o condutor dirigia de forma anormal ou gerou perigo concreto.",
       "**Art. 308 (racha)**: participar, na direção de veículo automotor, em via pública, de **corrida, disputa ou competição** ou de "
       "**exibição de perícia** não autorizada, **gerando situação de risco** à incolumidade: **detenção, 6 meses a 3 anos**, multa e "
       "suspensão ou proibição. Se resultar **lesão grave** (culposa): **reclusão, 3 a 6 anos**; se resultar **morte** (culposa): **reclusão, 5 a "
       "10 anos**."),

    h2("5. Demais crimes (arts. 307 e 309 a 312)"),
    tb(["Crime", "Pena e observações"], [0.5, 0.5], [
        ("**Art. 307**: **violar a suspensão ou proibição** de obter a habilitação imposta com fundamento no CTB; ou **não entregar** o "
         "documento em 48 horas", "**Detenção, 6 meses a 1 ano**, e multa, com **nova** suspensão por **idêntico prazo**. Para o STJ, só a "
         "suspensão **judicial** configura o crime"),
        ("**Art. 309**: dirigir **sem Permissão ou CNH**, ou com o direito de dirigir **cassado**, **gerando perigo de dano**",
         "**Detenção, 6 meses a 1 ano, ou multa**. Perigo **concreto**: sem perigo, só infração administrativa. **Súmula 720 do STF**: derrogou o "
         "art. 32 da LCP nas vias terrestres"),
        ("**Art. 310**: **permitir, confiar ou entregar** a direção a não habilitado, cassado, suspenso, ou a quem não tem condições de saúde "
         "ou está **embriagado**", "**Detenção, 6 meses a 1 ano, ou multa**. **Súmula 575 do STJ**: crime de perigo **abstrato**, "
         "independe de lesão ou perigo concreto"),
        ("**Art. 311**: velocidade **incompatível** perto de **escolas, hospitais**, estações, logradouros estreitos ou concentração de pessoas, "
         "**gerando perigo de dano**", "**Detenção, 6 meses a 1 ano, ou multa**. Perigo **concreto**"),
        ("**Art. 312**: **inovar artificiosamente** o lugar, a coisa ou a pessoa, em sinistro **com vítima**, para induzir a erro o policial, o "
         "perito ou o juiz", "**Detenção, 6 meses a 1 ano, ou multa**; vale **ainda que** o inquérito ou o processo não tenham começado"),
    ]),
    trap("Pegadinha: 309 x 310",
         "Quem **dirige** sem habilitação só comete crime se **gerar perigo de dano** (art. 309). Quem **entrega** o carro ao não habilitado "
         "comete crime **mesmo sem perigo** (art. 310 e Súmula 575 do STJ). E o art. 309 não fala em habilitação **suspensa**: dirigir suspenso "
         "por decisão judicial é o art. **307**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Reclusão** só em: 302, § 3º (5 a 8); 303, § 2º (2 a 5); 308, §§ 1º e 2º (3 a 6; 5 a 10). O resto é **detenção**.",
       "**Lei 9.099/1995** na lesão culposa, salvo álcool, racha e **50 km/h** acima.",
       "**Socorro** pronto e integral: sem flagrante e sem fiança.",
       "**Suspensão judicial**: 2 meses a 5 anos; cautelar de ofício, a pedido do MP ou da autoridade policial; RESE sem efeito suspensivo.",
       "**Perigo abstrato**: 306 e 310. **Perigo concreto**: 309 e 311.",
       "**Súmula 575 do STJ** (entregar a direção) e **Súmula 720 do STF** (309 x LCP)."),
]

QUIZ = quiz([
    ("C", "O homicídio culposo na direção de veículo automotor é punido com detenção de dois a quatro anos e suspensão ou proibição de se "
     "obter a permissão ou a habilitação.", "Art. 302."),
    ("E", "O homicídio culposo praticado por condutor com capacidade psicomotora alterada pelo álcool é punido com detenção de dois a quatro "
     "anos, aumentada de metade.", "Reclusão de 5 a 8 anos (art. 302, § 3º)."),
    ("C", "A pena do homicídio culposo de trânsito é aumentada de um terço à metade se o crime for praticado em faixa de pedestres ou na "
     "calçada.", "Art. 302, § 1º, II."),
    ("E", "A suspensão ou proibição de se obter a habilitação, como pena, tem duração de seis meses a dez anos.", "De 2 meses a 5 anos (art. 293)."),
    ("C", "Ao condutor que presta pronto e integral socorro à vítima não se impõe prisão em flagrante nem se exige fiança.", "Art. 301."),
    ("E", "Aplica-se a transação penal à lesão corporal culposa praticada por condutor que trafegava a 60 km/h acima da velocidade máxima da "
     "via.", "Exceção do art. 291, § 1º, III: mais de 50 km/h acima."),
    ("C", "O crime de omissão de socorro do art. 304 do CTB se configura ainda que a vítima tenha morte instantânea.", "Art. 304, parágrafo único."),
    ("E", "O crime de embriaguez ao volante exige prova de que o condutor dirigia de forma anormal, gerando perigo concreto.",
     "É crime de perigo abstrato; basta a capacidade alterada comprovada pelos meios do § 1º."),
    ("C", "A embriaguez ao volante pode ser comprovada por vídeo e prova testemunhal, assegurada a contraprova.", "Art. 306, § 2º."),
    ("E", "O racha que resulta culposamente em morte é punido com detenção de seis meses a três anos.", "Reclusão de 5 a 10 anos (art. 308, § 2º)."),
    ("C", "Um condutor não habilitado é flagrado dirigindo em linha reta, em velocidade compatível, sem colocar ninguém em risco. Não há o "
     "crime do art. 309, mas há infração administrativa.", "O art. 309 exige perigo de dano; resta o art. 162, I."),
    ("E", "Um pai empresta o carro ao filho de 16 anos, que dirige com cuidado e sem gerar perigo. Por não ter havido perigo concreto, não há "
     "crime.", "Súmula 575 do STJ: o art. 310 é de perigo abstrato."),
    ("C", "Um motorista atropela culposamente um pedestre e foge sem prestar socorro, podendo fazê-lo. Ele responde pela lesão culposa com "
     "aumento de pena, e não pelo crime autônomo de omissão de socorro do art. 304.", "Arts. 303, § 1º, e 302, § 1º, III."),
    ("E", "O juiz só pode decretar a suspensão cautelar da habilitação a requerimento do Ministério Público.",
     "Também de ofício ou por representação da autoridade policial (art. 294)."),
    ("C", "O condutor que, logo após o sinistro com vítima, altera a posição do veículo para induzir o perito a erro comete crime, ainda que o "
     "inquérito não tenha sido instaurado.", "Art. 312 e parágrafo único."),
    ("E", "Um condutor com a CNH suspensa por decisão administrativa do DETRAN, por pontos, é flagrado dirigindo. Para o STJ, ele comete o "
     "crime do art. 307 do CTB.", "O STJ exige suspensão imposta judicialmente; há infração gravíssima e cassação."),
    ("C", "Ao homicídio culposo cometido por condutor sob influência de álcool não se aplica a substituição da pena privativa de liberdade por "
     "restritiva de direitos prevista no art. 44, I, do CP.", "Art. 312-B."),
    ("E", "Dirigir em velocidade incompatível nas proximidades de uma escola é crime de perigo abstrato, configurado independentemente de "
     "perigo de dano.", "O art. 311 exige perigo de dano (perigo concreto)."),
    ("C", "A multa reparatória é paga em favor da vítima quando houver prejuízo material e não pode superar o valor do prejuízo demonstrado.",
     "Art. 297."),
    ("E", "Os crimes do CTB alcançam qualquer veículo, inclusive a bicicleta, conduzida em via pública.",
     "Aplicam-se aos crimes cometidos na direção de veículos automotores (art. 291)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 291 a 312-B, com as Leis 12.971/2014, 13.546/2017, 14.071/2020 e 14.599/2023.",
    "Súmula 720 do STF; Súmula 575 do STJ; STF, RE 971.959 (Tema 907); Res. CONTRAN 1.031/2026.",
    SRC_A,
]
