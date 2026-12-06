# -- coding: utf-8 --
"""Física · Magnetismo e eletromagnetismo — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:magnetismo-e-eletromagnetismo"

MATERIAL = material(
    "fis-magnetismo-02", "FIS", TOPIC, "aprofundado",
    "Magnetismo e eletromagnetismo", "Física · Eletromagnetismo",
    "fisica_magnetismo_aprofundado", "Fisica_Magnetismo_Eletromagnetismo_APROFUNDADO.pdf",
    "Física  ·  Eletromagnetismo",
    ["Magnetismo e", "eletromagnetismo"],
    ["Ímãs e campo magnético terrestre, campo criado por correntes, força magnética sobre cargas e fios, indução",
     "eletromagnética (Faraday e Lenz), geradores, motores, transformadores e corrente alternada, com 20 questões."],
    [("01", "Ímãs", "polos, inseparabilidade e campo terrestre"),
     ("02", "Campo de correntes", "fio, espira, solenoide e eletroímã"),
     ("03", "Força magnética", "sobre cargas em movimento e sobre fios"),
     ("04", "Indução eletromagnética", "fluxo, Faraday e Lenz"),
     ("05", "Aplicações", "geradores, motores, transformadores, CC e CA"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Magnetismo e eletromagnetismo — Física",
    "Base: física do ensino médio (magnetismo e indução eletromagnética).", 80)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra mais **conceitos** do que contas: polos **inseparáveis**, o **norte geográfico** como **sul magnético**, corrente elétrica **cria** campo "
         "magnético, campo magnético **variável** induz corrente (Faraday) e o **transformador só funciona com corrente alternada**. Das contas, a mais comum é a "
         "do transformador: **Up/Us = Np/Ns**."),

    h2("1. Ímãs e campo magnético terrestre"),
    bl("Todo ímã tem **polo norte** e **polo sul**. Polos **iguais se repelem** e **opostos se atraem**.",
       "**Inseparabilidade**: ao quebrar um ímã, cada pedaço vira um **novo ímã**, com norte e sul. Não existe monopolo magnético isolado.",
       "As **linhas de campo** saem do polo **norte** e entram no polo **sul** (por fora do ímã); onde estão mais próximas, o campo é **mais intenso**.",
       "A Terra se comporta como um grande ímã: o **polo norte geográfico** fica perto do **polo sul magnético**. Por isso o norte da **bússola** aponta para o "
       "norte geográfico.",
       "**Materiais**: **ferromagnéticos** (ferro, níquel, cobalto) são fortemente atraídos e podem ser imantados; **paramagnéticos** fracamente; "
       "**diamagnéticos** são levemente repelidos. Acima da **temperatura de Curie**, o ímã perde a magnetização."),

    h2("2. Campo magnético criado por correntes (Oersted)"),
    tb(["Fonte", "Campo", "Observação"], [0.22, 0.38, 0.4], [
        ("**Fio retilíneo**", "B = μ0·i/(2π·d)", "Linhas **circulares** em torno do fio; sentido pela **regra da mão direita**"),
        ("**Espira circular**", "B = μ0·i/(2R) no centro", "Comporta-se como um ímã pequeno"),
        ("**Solenoide**", "B = μ0·n·i (n = espiras por metro)", "Campo **uniforme** no interior; com núcleo de ferro vira **eletroímã**"),
    ]),
    bl("Ex.: fio com i = 10 A, a 0,2 m: B = (4π × 10⁻⁷ · 10)/(2π · 0,2) = **1 × 10⁻⁵ T**.",
       "Unidade de campo magnético no SI: **tesla (T)**.",
       "**Eletroímã**: liga e desliga com a corrente; usado em guindastes de sucata, campainhas, relés, fechaduras eletromagnéticas e ressonância magnética."),

    h2("3. Força magnética"),
    bl("**Sobre carga em movimento**: F = |q|·v·B·sen θ (θ entre v e B). Se a carga está **parada** ou se move **paralelamente** ao campo, **F = 0**.",
       "A força magnética é **perpendicular** à velocidade: **não altera o módulo** da velocidade (não realiza trabalho), só a **direção**. Por isso, numa carga "
       "lançada perpendicularmente a um campo uniforme, o movimento é **circular uniforme**, com raio r = m·v/(|q|·B).",
       "Ex.: q = 2 × 10⁻⁶ C, v = 3 × 10⁴ m/s, B = 0,5 T, perpendiculares → F = **3 × 10⁻² N**.",
       "**Sobre fio com corrente**: F = B·i·L·sen θ. É o princípio do **motor elétrico**.",
       "**Fios paralelos**: correntes no **mesmo sentido se atraem**; em sentidos **opostos se repelem**."),

    h2("4. Indução eletromagnética"),
    bl("**Fluxo magnético**: Φ = B·A·cos θ (unidade: weber, Wb).",
       "**Lei de Faraday**: surge força eletromotriz (e corrente, se o circuito estiver fechado) quando o **fluxo magnético varia**: ε = −ΔΦ/Δt. Quanto **mais "
       "rápida** a variação, **maior** a fem.",
       "O fluxo varia mudando o **campo**, a **área** ou o **ângulo** (girando a espira). Ímã **parado** perto de uma espira parada **não** induz corrente.",
       "**Lei de Lenz** (o sinal de menos): a corrente induzida tem sentido tal que **se opõe à variação** de fluxo que a produziu (conservação da energia)."),
    trap("Pegadinha: só variação induz",
         "Um ímã forte **parado** dentro de uma bobina **não** gera corrente. É preciso **movimento relativo** ou variação do campo. E o transformador **não "
         "funciona com corrente contínua** constante, porque ela não produz fluxo variável."),

    h2("5. Aplicações: geradores, motores e transformadores"),
    tb(["Dispositivo", "Transforma", "Princípio"], [0.22, 0.38, 0.4], [
        ("**Gerador** (dínamo, usina)", "Energia **mecânica → elétrica**", "Indução (espira girando no campo)"),
        ("**Motor elétrico**", "Energia **elétrica → mecânica**", "Força magnética sobre corrente"),
        ("**Transformador**", "Muda a **tensão** de corrente **alternada**", "Indução mútua entre duas bobinas"),
    ]),
    bl("**Transformador ideal**: **Up/Us = Np/Ns** e a potência se conserva (Up·ip = Us·is). Ex.: Up = 120 V, Np = 600, Ns = 100 → Us = **20 V** (abaixador). "
       "Se a tensão **cai**, a corrente **sobe** na mesma proporção.",
       "**Corrente contínua (CC)**: sentido constante (pilhas, baterias, painéis solares). **Corrente alternada (CA)**: sentido muda periodicamente; no Brasil, "
       "**60 Hz** (60 ciclos por segundo). A CA é usada na distribuição porque sua tensão pode ser **elevada e reduzida por transformadores**, diminuindo as "
       "perdas por efeito Joule na transmissão."),

    h2("6. Como o Cebraspe cobra"),
    bl("Quebrou o ímã: **dois ímãs**.",
       "Norte geográfico = **sul magnético**.",
       "Corrente **cria** campo (Oersted).",
       "Carga parada ou paralela ao campo: **F = 0**.",
       "Fluxo **variável** induz corrente (Faraday); Lenz: **oposição**.",
       "Transformador: **Up/Us = Np/Ns**; só **CA**."),
]

QUIZ = quiz([
    ("C", "Ao se partir um ímã ao meio, obtêm-se dois novos ímãs, cada um com polo norte e polo sul.", "Inseparabilidade."),
    ("E", "Polos magnéticos de mesmo nome se atraem.", "Iguais se repelem."),
    ("C", "Fora do ímã, as linhas de campo magnético saem do polo norte e entram no polo sul.", "Convenção."),
    ("E", "O polo norte geográfico da Terra coincide com o seu polo norte magnético.", "Fica próximo do sul magnético."),
    ("C", "Ferro, níquel e cobalto são materiais ferromagnéticos.", "Fortemente atraídos."),
    ("C", "Uma corrente elétrica em um fio retilíneo cria campo magnético com linhas circulares em torno do fio.", "Oersted."),
    ("C", "Um fio percorrido por corrente de 10 A cria, a 0,2 m de distância, campo magnético de 1 × 10⁻⁵ T.", "μ0·i/(2πd)."),
    ("E", "No interior de um solenoide longo, o campo magnético é nulo.", "É praticamente uniforme e intenso."),
    ("C", "Uma carga elétrica em repouso em um campo magnético não sofre força magnética.", "v = 0."),
    ("E", "Uma carga que se move paralelamente às linhas de campo magnético sofre força magnética máxima.", "sen 0° = 0: força nula."),
    ("C", "A força magnética sobre uma carga em movimento não altera o módulo de sua velocidade.", "É perpendicular a v."),
    ("C", "Fios paralelos percorridos por correntes de mesmo sentido se atraem.", "Mesmo sentido: atração."),
    ("C", "Segundo a lei de Faraday, a força eletromotriz induzida é proporcional à rapidez da variação do fluxo magnético.", "ε = −ΔΦ/Δt."),
    ("E", "Um ímã parado no interior de uma bobina fechada induz corrente contínua constante.", "Sem variação de fluxo, não há indução."),
    ("C", "Pela lei de Lenz, a corrente induzida se opõe à variação de fluxo que a originou.", "Conservação da energia."),
    ("E", "O motor elétrico transforma energia mecânica em energia elétrica.", "Elétrica em mecânica; o gerador faz o inverso."),
    ("C", "Um transformador ideal com 600 espiras no primário e 100 no secundário, ligado a 120 V, fornece 20 V.", "Up/Us = Np/Ns."),
    ("E", "Em um transformador abaixador ideal, a corrente no secundário é menor que no primário.", "A potência se conserva: a corrente aumenta."),
    ("E", "Transformadores funcionam normalmente com corrente contínua constante.", "Exigem fluxo variável (CA)."),
    ("C", "No Brasil, a frequência da corrente alternada da rede é de 60 Hz.", "Padrão nacional."),
], 20)

SOURCES = ["Física do ensino médio (eletromagnetismo).", SRC_A]
