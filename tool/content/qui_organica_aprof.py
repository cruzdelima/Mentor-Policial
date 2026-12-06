# -- coding: utf-8 --
"""Química · Química orgânica: cadeias e funções — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "QUI-06"

MATERIAL = material(
    "qui-organica-02", "QUI", TOPIC, "aprofundado",
    "Química orgânica: cadeias e funções", "Química · Química orgânica",
    "quimica_organica_aprofundado", "Quimica_Organica_Cadeias_Funcoes_APROFUNDADO.pdf",
    "Química  ·  Química orgânica",
    ["Química orgânica:", "cadeias e funções"],
    ["Características do carbono, classificação das cadeias, hidrocarbonetos, nomenclatura IUPAC e usual, funções",
     "oxigenadas e nitrogenadas, isomeria plana e espacial, acidez e basicidade e reações orgânicas, com 20 questões."],
    [("01", "Carbono e cadeias", "tetravalência e classificação das cadeias"),
     ("02", "Hidrocarbonetos e nomenclatura", "alcanos, alcenos, alcinos e aromáticos"),
     ("03", "Funções orgânicas", "álcool, aldeído, cetona, ácido, éster, éter, amina, amida"),
     ("04", "Isomeria", "plana e espacial (geométrica e óptica)"),
     ("05", "Reações orgânicas", "substituição, adição, eliminação, combustão e oxidação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Química orgânica: cadeias e funções — Química",
    "Base: química orgânica do ensino médio (Feltre, vol. 3); IUPAC.", 95)

THEORY = [
    exam("Como estudar este material",
         "A banca pede para **reconhecer a função** pelo grupo funcional, **dar o nome** IUPAC de compostos simples, **classificar a cadeia** e identificar o tipo "
         "de **isomeria**. Para o bombeiro, as **combustões** (completa e incompleta) e os **solventes** e **gases combustíveis** (metano, propano, butano, "
         "acetileno) são os pontos de ligação com o serviço."),

    h2("1. Carbono e cadeias"),
    bl("O carbono é **tetravalente** (faz 4 ligações), forma **cadeias** longas e pode fazer ligações **simples, duplas e triplas**.",
       "**Carbono primário** (ligado a 1 carbono), **secundário** (2), **terciário** (3), **quaternário** (4).",
       "**Cadeias**: **aberta** (acíclica) ou **fechada** (cíclica); **normal** ou **ramificada**; **saturada** (só simples entre carbonos) ou **insaturada** "
       "(dupla ou tripla); **homogênea** ou **heterogênea** (heteroátomo, como O ou N, **entre** carbonos); **aromática** (anel benzênico) ou alicíclica."),

    h2("2. Hidrocarbonetos e nomenclatura"),
    tb(["Classe", "Fórmula geral", "Exemplos"], [0.2, 0.25, 0.55], [
        ("**Alcanos**", "CnH2n+2 (só simples)", "Metano CH4 (gás natural, biogás), propano e butano (**GLP**), octano (gasolina)"),
        ("**Alcenos**", "CnH2n (uma dupla)", "Eteno (etileno): amadurecimento de frutas, matéria-prima do polietileno"),
        ("**Alcinos**", "CnH2n−2 (uma tripla)", "Etino (**acetileno**): maçarico oxiacetilênico (solda e corte)"),
        ("**Ciclanos**", "CnH2n (anel saturado)", "Ciclo-hexano"),
        ("**Aromáticos**", "Anel benzênico", "Benzeno (cancerígeno), tolueno, naftaleno (naftalina)"),
    ]),
    bl("**Nomenclatura IUPAC** = **prefixo** (nº de carbonos) + **infixo** (tipo de ligação) + **sufixo** (função).",
       "Prefixos: **met** (1), **et** (2), **prop** (3), **but** (4), **pent** (5), **hex** (6), **hept** (7), **oct** (8), **non** (9), **dec** (10).",
       "Infixos: **an** (só simples), **en** (dupla), **in** (tripla). Sufixos: **o** (hidrocarboneto), **ol** (álcool), **al** (aldeído), **ona** (cetona), **oico** "
       "(ácido carboxílico).",
       "Ex.: CH3–CH2–CH3 = **propano**; CH2=CH2 = **eteno**; CH3–CH2–OH = **etanol**; CH3–CO–CH3 = **propanona** (acetona)."),

    h2("3. Funções orgânicas"),
    tb(["Função", "Grupo", "Exemplo e uso"], [0.2, 0.3, 0.5], [
        ("**Álcool**", "–OH em carbono **saturado**", "**Etanol** (combustível, bebidas); metanol (tóxico)"),
        ("**Fenol**", "–OH ligado ao **anel aromático**", "Fenol comum (desinfetante, corrosivo)"),
        ("**Aldeído**", "–CHO (carbonila na ponta)", "**Metanal** (formol, formaldeído); etanal"),
        ("**Cetona**", "C=O **entre** carbonos", "**Propanona** (acetona, solvente inflamável)"),
        ("**Ácido carboxílico**", "–COOH", "**Ácido etanoico** (acético, vinagre); ácido metanoico (fórmico)"),
        ("**Éster**", "–COO–C", "Aromas de frutas; gorduras e óleos; biodiesel"),
        ("**Éter**", "C–O–C", "Etoxietano (éter comum; muito volátil e inflamável)"),
        ("**Amina**", "–NH2, –NH–, –N– (derivada da amônia)", "Metilamina; caráter **básico**"),
        ("**Amida**", "–CONH2", "Ureia; náilon (poliamida)"),
        ("**Haletos** e **nitrocompostos**", "–X (F, Cl, Br, I); –NO2", "Clorofórmio; **TNT** (trinitrotolueno, explosivo)"),
    ]),
    bl("**Acidez**: ácidos carboxílicos > fenóis > água > álcoois. **Basicidade**: as **aminas** são bases orgânicas (o par de elétrons do nitrogênio recebe H⁺)."),

    h2("4. Isomeria"),
    bl("**Isômeros** têm a **mesma fórmula molecular** e estruturas diferentes.",
       "**Plana**: de **cadeia** (butano e metilpropano), de **posição** (propan-1-ol e propan-2-ol), de **função** (etanol e metoximetano, álcool × éter; "
       "aldeído × cetona; ácido × éster), **metameria** (posição do heteroátomo) e **tautomeria** (equilíbrio aldo-enólico ou ceto-enólico).",
       "**Geométrica (cis-trans)**: em duplas ligações (ou ciclos) em que **cada carbono** da dupla tem **ligantes diferentes** entre si. **Cis**: ligantes iguais "
       "do mesmo lado; **trans**: em lados opostos.",
       "**Óptica**: moléculas com **carbono quiral** (assimétrico), ligado a **4 grupos diferentes**, formam **enantiômeros** (imagens especulares não "
       "sobreponíveis) que desviam a **luz polarizada** em sentidos opostos (dextrógiro e levógiro). A mistura 50%/50% é a **racêmica** (opticamente inativa)."),

    h2("5. Reações orgânicas"),
    tb(["Reação", "O que acontece", "Exemplo"], [0.2, 0.4, 0.4], [
        ("**Substituição**", "Troca de um átomo (em geral H) por outro grupo", "Halogenação de alcanos; nitração do benzeno"),
        ("**Adição**", "Quebra da dupla ou tripla, adicionando átomos", "Hidrogenação de óleos (margarina); propeno + HBr (regra de Markovnikov)"),
        ("**Eliminação**", "Saída de átomos formando dupla", "Desidratação de álcoois (formam alcenos)"),
        ("**Combustão**", "Completa: **CO2 + H2O**; incompleta: **CO** e/ou **fuligem (C)**", "Chama azul (completa) x chama amarela e fumaça preta (incompleta)"),
        ("**Oxidação de álcoois**", "Primário → aldeído → ácido; secundário → cetona; **terciário não oxida**", "Etanol → etanal → ácido acético (vinho que vira vinagre)"),
        ("**Esterificação** / **saponificação**", "Ácido + álcool → éster + água / éster (gordura) + base → **sabão** + glicerol", "Fabricação de sabão"),
    ]),
    key("Solventes orgânicos",
        "Hexano, acetona, éter, tolueno, xileno e thinner são **apolares ou pouco polares**, **voláteis** e **inflamáveis**; seus vapores costumam ser **mais densos "
        "que o ar**, acumulando-se em locais baixos. Vários são **tóxicos** (o benzeno é cancerígeno)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Carbono **tetravalente**; heteroátomo **entre** carbonos: cadeia **heterogênea**.",
       "an / en / in; met, et, prop, but.",
       "–OH em C saturado: **álcool**; no anel: **fenol**.",
       "C=O na ponta: **aldeído**; no meio: **cetona**.",
       "Isômeros: **mesma fórmula molecular**; carbono com 4 ligantes diferentes: **quiral**.",
       "Combustão incompleta: **CO** e **fuligem**."),
]

QUIZ = quiz([
    ("C", "O carbono é tetravalente, isto é, realiza quatro ligações covalentes.", "Tetravalência."),
    ("C", "Uma cadeia carbônica com um átomo de oxigênio entre dois carbonos é classificada como heterogênea.", "Heteroátomo."),
    ("E", "Uma cadeia que apresenta ligação dupla entre carbonos é classificada como saturada.", "Insaturada."),
    ("C", "O GLP é constituído principalmente de propano e butano.", "Alcanos."),
    ("E", "O acetileno (etino) é um alceno.", "Tem ligação tripla: alcino."),
    ("C", "A fórmula geral dos alcanos é CnH2n+2.", "Só ligações simples."),
    ("C", "O composto CH3–CH2–OH chama-se etanol.", "et + an + ol."),
    ("E", "A propanona pertence à função aldeído.", "É cetona (C=O entre carbonos)."),
    ("C", "O metanal é conhecido como formol ou formaldeído.", "Aldeído."),
    ("E", "No fenol, o grupo –OH está ligado a um carbono saturado de cadeia aberta.", "Ligado ao anel aromático."),
    ("C", "Os ésteres podem ser obtidos pela reação entre ácido carboxílico e álcool.", "Esterificação."),
    ("C", "As aminas apresentam caráter básico.", "Par de elétrons do N."),
    ("E", "Os álcoois são mais ácidos que os ácidos carboxílicos.", "Ácidos carboxílicos são mais ácidos."),
    ("C", "Etanol e metoximetano são isômeros de função.", "Mesma fórmula C2H6O."),
    ("E", "Isômeros são compostos com fórmulas moleculares diferentes.", "Mesma fórmula molecular."),
    ("C", "O carbono quiral está ligado a quatro grupos diferentes.", "Assimétrico."),
    ("E", "A mistura racêmica desvia a luz polarizada para a direita.", "É opticamente inativa."),
    ("C", "A hidrogenação de óleos vegetais é uma reação de adição.", "Quebra da dupla."),
    ("C", "A combustão incompleta de hidrocarbonetos pode produzir monóxido de carbono e fuligem.", "Pouco oxigênio."),
    ("E", "Álcoois terciários oxidam-se facilmente a ácidos carboxílicos.", "Terciários não oxidam."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 3: Química Orgânica. Moderna.", "IUPAC. Nomenclature of Organic Chemistry.", SRC_A]
