# -- coding: utf-8 --
"""Legislação Penal Especial · Crimes de trânsito (Lei 9.503/1997) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:crimes-de-transito-lei-9-503-1997"

MATERIAL = material(
    "lpe-transito-02", "LPE", TOPIC, "aprofundado",
    "Crimes de trânsito (Lei 9.503/1997)", "Legislação Penal Especial · Código de Trânsito",
    "legislacao_penal_transito_aprofundado", "Legislacao_Penal_Crimes_Transito_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  CTB, arts. 291 a 312-B",
    ["Crimes de", "trânsito"],
    ["Disposições gerais, Lei 9.099 na lesão culposa, flagrante do art. 301, homicídio e lesão culposos, omissão de socorro,",
     "fuga do local, embriaguez ao volante, racha e demais crimes do CTB, com 20 questões no estilo Cebraspe."],
    [("01", "Disposições gerais", "CP, CPP e Lei 9.099; suspensão da habilitação; agravantes"),
     ("02", "Homicídio e lesão culposos", "penas, aumentos e as formas com álcool"),
     ("03", "Socorro e fuga", "arts. 304 e 305 e o flagrante do art. 301"),
     ("04", "Embriaguez e racha", "arts. 306 e 308: perigo abstrato e resultados"),
     ("05", "Demais crimes", "arts. 307 e 309 a 312; súmulas 720 STF e 575 STJ"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes de trânsito (Lei 9.503/1997) — Legislação Penal Especial",
    "Base: CTB, arts. 291 a 312-B; Súmula 720 do STF; Súmula 575 do STJ; STF, Tema 907.", 90)

THEORY = [
    exam("Como estudar este material",
         "O oficial da PM lida com crimes de trânsito no **policiamento ostensivo**. A banca cobra as **penas** (quais são de **reclusão**), as **exceções da "
         "Lei 9.099/1995** na lesão culposa (álcool, racha e **50 km/h** acima do limite), o **flagrante** do art. 301, a diferença entre crimes de **perigo "
         "abstrato** (306, 310) e **concreto** (309, 311) e as súmulas **720 do STF** e **575 do STJ**."),

    h2("1. Disposições gerais (arts. 291 a 301)"),
    bl("Aos crimes cometidos **na direção de veículo automotor** aplicam-se o **CP**, o **CPP** e, no que couber, a **Lei 9.099/1995** (art. 291).",
       "Na **lesão corporal culposa** valem a composição civil, a transação penal e a **representação**, **exceto** se o agente estiver: sob influência de "
       "**álcool** ou substância psicoativa; participando de **racha**; ou trafegando **50 km/h acima** da velocidade máxima. Nesses casos, instaura-se "
       "**inquérito policial** (art. 291, §§ 1º e 2º).",
       "A **suspensão ou proibição** de obter a habilitação dura de **2 meses a 5 anos** (art. 293) e pode ser decretada **cautelarmente** pelo juiz, de ofício, "
       "a requerimento do MP ou por **representação da autoridade policial** (art. 294).",
       "**Multa reparatória** (art. 297): em favor da vítima, limitada ao prejuízo material demonstrado.",
       "**Agravantes** (art. 298): dano potencial a **duas ou mais pessoas**; veículo **sem placas** ou com placas falsas; condutor **sem habilitação** ou com "
       "categoria diferente; profissional do transporte; veículo adulterado; crime sobre **faixa de pedestres**."),
    key("Art. 301: flagrante e fiança",
        "Ao condutor que se envolve em sinistro **com vítima** **não se imporá prisão em flagrante, nem se exigirá fiança**, se ele **prestar pronto e integral "
        "socorro** à vítima."),

    h2("2. Homicídio e lesão corporal culposos (arts. 302 e 303)"),
    tb(["Crime", "Pena"], [0.55, 0.45], [
        ("**Homicídio culposo** na direção de veículo automotor (art. 302)", "**Detenção, 2 a 4 anos**, e suspensão ou proibição"),
        ("**Homicídio culposo** com capacidade psicomotora alterada por **álcool ou droga** (§ 3º)", "**Reclusão, 5 a 8 anos**"),
        ("**Lesão corporal culposa** (art. 303)", "**Detenção, 6 meses a 2 anos**"),
        ("**Lesão grave ou gravíssima** sob efeito de **álcool ou droga** (§ 2º)", "**Reclusão, 2 a 5 anos**"),
    ]),
    bl("**Aumento de 1/3 à metade**: condutor **sem habilitação**; crime **na faixa de pedestres ou na calçada**; **deixar de prestar socorro** podendo fazê-lo "
       "sem risco pessoal; motorista de **transporte de passageiros** no exercício da profissão.",
       "Nos crimes com álcool ou droga (302, § 3º, e 303, § 2º), **não cabe** a substituição por restritiva de direitos do art. 44, I, do CP (art. 312-B)."),

    h2("3. Omissão de socorro e fuga do local (arts. 304 e 305)"),
    bl("**Art. 304**: deixar o condutor de prestar **imediato socorro** à vítima ou, havendo justa causa, de **solicitar auxílio** da autoridade: detenção de **6 "
       "meses a 1 ano**, ou multa. Responde **ainda que** terceiros tenham socorrido ou que a vítima tenha **morte instantânea** ou ferimentos leves.",
       "O art. 304 é **subsidiário**: se o condutor **causou** culposamente a morte ou a lesão, responde pelo art. 302 ou 303 **com aumento**, e não pelo 304.",
       "**Art. 305**: **afastar-se do local** do sinistro para **fugir à responsabilidade** penal ou civil: detenção de **6 meses a 1 ano**, ou multa. O STF "
       "declarou o tipo **constitucional** (Tema 907)."),

    h2("4. Embriaguez ao volante e racha (arts. 306 e 308)"),
    key("Art. 306",
        "Conduzir veículo automotor com **capacidade psicomotora alterada** em razão de **álcool ou outra substância psicoativa**: detenção de **6 meses a 3 "
        "anos**, multa e suspensão ou proibição. Constata-se por **6 dg/L de sangue**, **0,3 mg/L de ar alveolar** ou **sinais** de alteração, provados por "
        "**exame, vídeo, prova testemunhal** ou outros meios. Crime de **perigo abstrato**."),
    bl("**Racha** (art. 308): participar de **corrida, disputa ou competição** não autorizada em via pública, **gerando situação de risco**: detenção de **6 meses a "
       "3 anos**; com **lesão grave** culposa, reclusão de **3 a 6 anos**; com **morte** culposa, reclusão de **5 a 10 anos**.",
       "Em casos extremos (álcool + velocidade + racha), a jurisprudência pode reconhecer **dolo eventual**, e o caso vai ao **júri** como homicídio do CP; "
       "isso depende das circunstâncias concretas."),

    h2("5. Demais crimes (arts. 307 e 309 a 312)"),
    tb(["Crime", "Pena e observações"], [0.5, 0.5], [
        ("**Art. 307**: violar a **suspensão ou proibição** de dirigir imposta com base no CTB", "Detenção de **6 meses a 1 ano** e multa, com nova suspensão"),
        ("**Art. 309**: dirigir **sem habilitação** ou com o direito **cassado**, **gerando perigo de dano**", "Detenção de **6 meses a 1 ano**, ou multa. Perigo "
         "**concreto**. **Súmula 720 do STF**: o art. 309 derrogou o art. 32 da LCP nas vias terrestres"),
        ("**Art. 310**: **permitir, confiar ou entregar** a direção a não habilitado, inabilitado ou **embriagado**", "Detenção de **6 meses a 1 ano**, ou multa. "
         "**Súmula 575 do STJ**: perigo **abstrato**"),
        ("**Art. 311**: velocidade **incompatível** perto de escolas, hospitais e aglomerações, **gerando perigo de dano**", "Detenção de **6 meses a 1 ano**, ou "
         "multa. Perigo **concreto**"),
        ("**Art. 312**: **inovar artificiosamente** o local, a coisa ou a pessoa, em sinistro com vítima, para induzir a erro o policial, o perito ou o juiz",
         "Detenção de **6 meses a 1 ano**, ou multa, ainda que não iniciado o inquérito"),
    ]),
    trap("Pegadinha: 309 x 310",
         "Quem **dirige** sem habilitação só comete crime se **gerar perigo de dano** (art. 309); sem perigo, é infração administrativa. Quem **entrega** o "
         "veículo ao não habilitado comete crime **mesmo sem perigo** concreto (art. 310 e Súmula 575 do STJ)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Lesão culposa: Lei 9.099 e representação, **salvo** álcool, racha ou **50 km/h** acima.",
       "Socorro pronto e integral: **sem flagrante e sem fiança** (art. 301).",
       "Homicídio culposo **2 a 4** (detenção); com álcool **5 a 8** (reclusão).",
       "Embriaguez: **perigo abstrato**; prova por exame, vídeo ou testemunha.",
       "Racha com morte: **5 a 10** (reclusão).",
       "309: perigo **concreto**; 310: perigo **abstrato** (Súm. 575)."),
]

QUIZ = quiz([
    ("C", "Aos crimes cometidos na direção de veículos automotores aplicam-se, no que couber, as normas gerais do CP, do CPP e da Lei 9.099/1995.", "Art. 291."),
    ("E", "Na lesão corporal culposa na direção de veículo, a transação penal é sempre cabível, ainda que o condutor esteja embriagado.",
     "Não se aplica se houver álcool, racha ou excesso de 50 km/h (art. 291, § 1º)."),
    ("C", "Ao condutor que presta pronto e integral socorro à vítima não se impõe prisão em flagrante nem se exige fiança.", "Art. 301."),
    ("E", "O homicídio culposo na direção de veículo automotor é punido com reclusão de dois a quatro anos.", "Detenção de 2 a 4 anos (art. 302)."),
    ("C", "O homicídio culposo na direção de veículo com capacidade psicomotora alterada por álcool é punido com reclusão de cinco a oito anos.", "Art. 302, § 3º."),
    ("E", "A lesão corporal culposa grave praticada sob efeito de álcool é punida com detenção de seis meses a dois anos.", "Reclusão de 2 a 5 anos (art. 303, § 2º)."),
    ("C", "A pena do homicídio culposo de trânsito aumenta de um terço à metade se o agente não possui habilitação.", "Art. 302, § 1º, I."),
    ("E", "O condutor que causou culposamente a lesão e não prestou socorro responde em concurso pelos arts. 303 e 304.",
     "Responde pelo art. 303 com aumento; o 304 é subsidiário."),
    ("C", "O crime de omissão de socorro do CTB subsiste ainda que a vítima tenha morte instantânea.", "Art. 304, parágrafo único."),
    ("E", "O STF declarou inconstitucional o crime de fuga do local do acidente, por ofensa ao direito de não produzir prova contra si.", "Declarou-o constitucional (Tema 907)."),
    ("C", "A embriaguez ao volante é crime de perigo abstrato.", "Art. 306."),
    ("E", "A embriaguez ao volante só pode ser provada por exame de sangue ou etilômetro.", "Admite vídeo, prova testemunhal e outros meios (art. 306, § 2º)."),
    ("C", "No racha do qual resulta morte culposa, a pena é de reclusão de cinco a dez anos.", "Art. 308, § 2º."),
    ("E", "Dirigir sem habilitação em via pública é crime ainda que não gere perigo de dano.", "Exige perigo de dano (art. 309)."),
    ("C", "Entregar a direção de veículo a pessoa não habilitada é crime de perigo abstrato.", "Súmula 575 do STJ."),
    ("E", "O art. 309 do CTB não afetou a contravenção de direção perigosa do art. 32 da LCP nas vias terrestres.", "Derrogou-a (Súmula 720 do STF)."),
    ("C", "Inovar artificiosamente o local de sinistro com vítima para induzir a erro o perito é crime, ainda que não iniciado o inquérito.", "Art. 312."),
    ("E", "Nos crimes de homicídio culposo com embriaguez, cabe a substituição da pena por restritiva de direitos se a pena for inferior a quatro anos.",
     "É vedada (art. 312-B)."),
    ("C", "A suspensão da habilitação pode ser decretada cautelarmente mediante representação da autoridade policial.", "Art. 294."),
    ("E", "A velocidade incompatível perto de escolas é crime de perigo abstrato.", "Exige perigo de dano (art. 311)."),
], 20)

SOURCES = ["CTB (Lei 9.503/1997), arts. 291 a 312-B; Súmula 720 do STF; Súmula 575 do STJ; STF, RE 971.959 (Tema 907).", SRC_A]
