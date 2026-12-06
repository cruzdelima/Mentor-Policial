# -- coding: utf-8 --
"""Química · Oxirredução e eletroquímica — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:oxirreducao-e-eletroquimica"

MATERIAL = material(
    "qui-oxirreducao-02", "QUI", TOPIC, "aprofundado",
    "Oxirredução e eletroquímica", "Química · Eletroquímica",
    "quimica_oxirreducao_aprofundado", "Quimica_Oxirreducao_Eletroquimica_APROFUNDADO.pdf",
    "Química  ·  Eletroquímica",
    ["Oxirredução e", "eletroquímica"],
    ["Oxidação e redução, agentes oxidante e redutor, balanceamento por oxirredução, pilhas, potenciais-padrão, eletrólise",
     "ígnea e aquosa, leis de Faraday e corrosão, com 20 questões no estilo Cebraspe."],
    [("01", "Oxirredução", "Nox, oxidação, redução e agentes"),
     ("02", "Balanceamento", "pela variação do Nox"),
     ("03", "Pilhas", "ânodo, cátodo, ponte salina e ddp"),
     ("04", "Eletrólise", "ígnea, aquosa e prioridade de descarga"),
     ("05", "Leis de Faraday", "carga, mol de elétrons e massa depositada"),
     ("06", "Corrosão", "ferrugem, galvanização e metal de sacrifício"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Oxirredução e eletroquímica — Química",
    "Base: físico-química do ensino médio (Feltre, vol. 2); 1 faraday = 96.500 C.", 90)

THEORY = [
    exam("Como estudar este material",
         "Decore os pares que mais caem: **oxidação = perda** de elétrons (Nox **sobe**); **redução = ganho** (Nox **desce**); o **oxidante** sofre redução e o "
         "**redutor** sofre oxidação. Na **pilha**, o **ânodo** é o polo **negativo**; na **eletrólise**, o **ânodo** é o polo **positivo** (mas em ambos o ânodo é "
         "onde ocorre a **oxidação**). Em corrosão, o **zinco** protege o ferro porque se oxida **primeiro**."),

    h2("1. Oxidação, redução e agentes"),
    bl("**Oxidação**: **perda** de elétrons; o Nox **aumenta**. **Redução**: **ganho** de elétrons; o Nox **diminui**. As duas ocorrem **juntas**.",
       "**Agente oxidante**: a espécie que **sofre redução** (provoca a oxidação da outra). **Agente redutor**: a espécie que **sofre oxidação**.",
       "Ex.: **Zn + Cu²⁺ → Zn²⁺ + Cu**. O zinco vai de 0 a +2: **oxida** e é o **redutor**. O Cu²⁺ vai de +2 a 0: **reduz** e é o **oxidante**.",
       "Combustões são reações de **oxirredução**: o O2 é o **oxidante** (comburente) e o combustível, o **redutor**."),

    h2("2. Balanceamento por oxirredução"),
    bl("(1) Calcule os Nox e identifique quem oxida e quem reduz. (2) Calcule a **variação** (Δ) de cada um multiplicada pela atomicidade. (3) Use o Δ de um como "
       "coeficiente do outro (troca cruzada). (4) Complete por tentativas.",
       "O total de elétrons **perdidos** é **igual** ao total de elétrons **ganhos**.",
       "Ex.: em 2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu, o alumínio perde 2 × 3 = 6 elétrons e o cobre ganha 3 × 2 = 6 elétrons."),

    h2("3. Pilhas (células galvânicas)"),
    bl("A pilha transforma energia **química em elétrica** por uma reação **espontânea**.",
       "**Ânodo**: onde ocorre a **oxidação**; é o polo **negativo**; a placa **se desgasta** (perde massa).",
       "**Cátodo**: onde ocorre a **redução**; polo **positivo**; a placa pode **ganhar massa** (metal depositado).",
       "Os **elétrons** fluem pelo fio do **ânodo para o cátodo**. A **ponte salina** mantém a neutralidade elétrica das soluções, permitindo o fluxo de íons.",
       "**Potencial-padrão de redução (E°)**: quanto **maior**, maior a tendência de **reduzir**. **ddp = E°(cátodo) − E°(ânodo)** (sempre positiva na pilha).",
       "**Pilha de Daniell**: Zn/Zn²⁺ (E° = −0,76 V) e Cu²⁺/Cu (E° = +0,34 V). O cobre reduz (cátodo) e o zinco oxida (ânodo): ddp = 0,34 − (−0,76) = **1,10 V**.",
       "Exemplos: pilhas alcalinas, **baterias de chumbo** (automotivas, com H2SO4) e de **íons de lítio** (celulares, veículos elétricos; risco de incêndio por "
       "**fuga térmica** quando danificadas)."),

    h2("4. Eletrólise"),
    bl("Transforma energia **elétrica em química**: força uma reação **não espontânea** com um gerador.",
       "**Ânodo** = **polo positivo** = **oxidação** (ânions vão para ele). **Cátodo** = **polo negativo** = **redução** (cátions vão para ele).",
       "**Ígnea**: com o composto **fundido**, sem água. Ex.: NaCl fundido → **sódio metálico** no cátodo e **Cl2** no ânodo. A produção de **alumínio** a partir "
       "da alumina também é eletrolítica.",
       "**Aquosa**: compete com a água. **Cátodo**: metais alcalinos, alcalinoterrosos e Al³⁺ **não** se reduzem; reduz a água e forma **H2**. **Ânodo**: ânions "
       "oxigenados (SO4²⁻, NO3⁻) e F⁻ **não** se oxidam; oxida a água e forma **O2**; já os **haletos** (Cl⁻, Br⁻, I⁻) se oxidam antes da água.",
       "Ex.: **NaCl em solução** → **H2** no cátodo, **Cl2** no ânodo e **NaOH** na solução (indústria cloro-soda).",
       "Aplicações: **galvanoplastia** (cromagem, niquelação, douração), **refino** do cobre."),
    trap("Pegadinha: sinais dos polos",
         "Na **pilha**, o ânodo é **negativo**; na **eletrólise**, o ânodo é **positivo**. O que **não muda**: **ânodo = oxidação** e **cátodo = redução** nos dois "
         "casos."),

    h2("5. Leis de Faraday"),
    bl("Carga elétrica: **Q = i·t** (coulombs = ampères × segundos).",
       "**1 faraday = 96.500 C** = carga de **1 mol de elétrons**.",
       "A massa depositada é **proporcional à carga**. Ex.: Cu²⁺ + 2 e⁻ → Cu. Com i = 9,65 A durante 1.000 s, Q = 9.650 C = **0,1 mol de elétrons** → **0,05 mol "
       "de Cu** = 0,05 × 63,5 ≈ **3,2 g** de cobre."),

    h2("6. Corrosão e proteção"),
    bl("A **ferrugem** é a oxidação do ferro na presença de **oxigênio e água** (forma óxido de ferro III hidratado). **Sal** (maresia) e ácidos **aceleram** a "
       "corrosão, porque aumentam a condutividade do meio.",
       "**Proteção**: pintura, graxas, plásticos (barreira); **galvanização** (revestir o ferro com **zinco**); **estanhagem** (folha de flandres das latas).",
       "**Metal de sacrifício** (proteção catódica): liga-se ao ferro um metal **mais reativo** (menor E° de redução), como **zinco** ou **magnésio**, que se oxida "
       "**no lugar** do ferro: cascos de navios, tubulações enterradas, tanques.",
       "O **alumínio** forma uma película de óxido (Al2O3) aderente que o protege (**passivação**)."),

    h2("7. Como o Cebraspe cobra"),
    bl("Oxida: **perde** e⁻ e Nox **sobe**; reduz: **ganha** e⁻ e Nox **desce**.",
       "Oxidante **sofre redução**; redutor **sofre oxidação**.",
       "Pilha: ânodo **negativo** e se **desgasta**; elétrons do ânodo para o cátodo.",
       "ddp = E°(maior) − E°(menor); Daniell = **1,10 V**.",
       "Eletrólise: ânodo **positivo**; NaCl aquoso dá **H2, Cl2 e NaOH**.",
       "Metal de sacrifício: **mais reativo** que o ferro (Zn, Mg)."),
]

QUIZ = quiz([
    ("C", "Na oxidação, a espécie química perde elétrons e seu número de oxidação aumenta.", "Definição."),
    ("E", "O agente oxidante é a espécie que sofre oxidação.", "Sofre redução."),
    ("C", "Na reação Zn + Cu²⁺ → Zn²⁺ + Cu, o zinco é o agente redutor.", "Oxida-se."),
    ("E", "Na reação Zn + Cu²⁺ → Zn²⁺ + Cu, o íon Cu²⁺ sofre oxidação.", "Sofre redução."),
    ("C", "Em uma reação de oxirredução, o número de elétrons perdidos é igual ao número de elétrons ganhos.", "Conservação de carga."),
    ("C", "Na combustão, o oxigênio atua como agente oxidante.", "Comburente."),
    ("C", "A pilha converte energia química em energia elétrica por meio de reação espontânea.", "Célula galvânica."),
    ("E", "Na pilha, o ânodo é o polo positivo.", "É o negativo."),
    ("C", "Na pilha, os elétrons fluem pelo circuito externo do ânodo para o cátodo.", "Sentido."),
    ("E", "Na pilha de Daniell, a placa de cobre sofre corrosão.", "A de zinco (ânodo) se desgasta."),
    ("C", "A ddp da pilha de Daniell, com E°(Cu) = +0,34 V e E°(Zn) = −0,76 V, é 1,10 V.", "0,34 + 0,76."),
    ("C", "A ponte salina permite o fluxo de íons e mantém a neutralidade elétrica das soluções.", "Função."),
    ("E", "A eletrólise é um processo espontâneo que gera energia elétrica.", "Não espontâneo; consome energia."),
    ("C", "Na eletrólise, o ânodo é o polo positivo e nele ocorre oxidação.", "Polaridade da eletrólise."),
    ("C", "Na eletrólise da solução aquosa de NaCl, formam-se H2, Cl2 e NaOH.", "Cloro-soda."),
    ("E", "Na eletrólise aquosa do NaCl, deposita-se sódio metálico no cátodo.", "Reduz a água: H2."),
    ("C", "A carga de um mol de elétrons é de aproximadamente 96.500 C.", "1 faraday."),
    ("E", "Uma corrente de 9,65 A durante 1.000 s fornece 1 mol de elétrons.", "9.650 C = 0,1 mol."),
    ("C", "A maresia acelera a corrosão do ferro.", "Sais aumentam a condutividade."),
    ("E", "Para proteger o casco de aço de um navio, usa-se como metal de sacrifício um metal menos reativo que o ferro, como o cobre.", "Mais reativo: zinco ou magnésio."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 2: Físico-Química. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", SRC_A]
