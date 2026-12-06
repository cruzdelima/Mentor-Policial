# -- coding: utf-8 --
"""Química · Funções inorgânicas — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "QUI-03"

MATERIAL = material(
    "qui-funcoes-02", "QUI", TOPIC, "aprofundado",
    "Funções inorgânicas", "Química · Funções inorgânicas",
    "quimica_funcoes_inorganicas_aprofundado", "Quimica_Funcoes_Inorganicas_APROFUNDADO.pdf",
    "Química  ·  Funções inorgânicas",
    ["Funções", "inorgânicas"],
    ["Ácidos, bases, sais e óxidos: conceitos de Arrhenius, Brønsted-Lowry e Lewis, nomenclatura, força, neutralização,",
     "indicadores, chuva ácida e substâncias do cotidiano, com 20 questões no estilo Cebraspe."],
    [("01", "Teorias ácido-base", "Arrhenius, Brønsted-Lowry e Lewis"),
     ("02", "Ácidos", "classificação, nomenclatura e força"),
     ("03", "Bases", "classificação, força e solubilidade"),
     ("04", "Sais e neutralização", "reação ácido + base e sais do cotidiano"),
     ("05", "Óxidos", "ácidos, básicos, anfóteros e neutros; chuva ácida"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Funções inorgânicas — Química",
    "Base: química geral do ensino médio (Feltre; Usberco e Salvador).", 80)

THEORY = [
    exam("Como estudar este material",
         "As questões pedem para **classificar** a substância (ácido, base, sal ou óxido), dar o **nome** ou a **fórmula**, comparar a **força** de ácidos e "
         "bases, completar uma **neutralização** e reconhecer **óxidos ácidos** (os da chuva ácida). Saiba também os compostos do cotidiano: soda cáustica, cal, "
         "bicarbonato, água sanitária, ácido muriático."),

    h2("1. Teorias ácido-base"),
    tb(["Teoria", "Ácido", "Base"], [0.24, 0.38, 0.38], [
        ("**Arrhenius** (em água)", "Libera **H⁺** (forma H3O⁺): HCl → H⁺ + Cl⁻", "Libera **OH⁻**: NaOH → Na⁺ + OH⁻"),
        ("**Brønsted-Lowry**", "**Doa** próton (H⁺)", "**Recebe** próton. Ex.: NH3 + H2O ⇌ NH4⁺ + OH⁻"),
        ("**Lewis**", "**Recebe** par de elétrons", "**Doa** par de elétrons (NH3, H2O)"),
    ]),
    bl("Em Brønsted-Lowry, cada ácido tem uma **base conjugada** (HCl/Cl⁻) e cada base um **ácido conjugado** (NH3/NH4⁺).",
       "A água é **anfótera**: age como ácido ou como base."),

    h2("2. Ácidos"),
    bl("**Hidrácidos** (sem oxigênio): **ácido + nome do elemento + ídrico**: HCl (clorídrico), HF (fluorídrico), H2S (sulfídrico), HCN (cianídrico).",
       "**Oxiácidos** (com oxigênio): **-ico** para o de maior Nox e **-oso** para o de menor: H2SO4 (sulfúrico) e H2SO3 (sulfuroso); HNO3 (nítrico) e HNO2 "
       "(nitroso). Prefixos **per-** e **hipo-**: HClO4 (perclórico), HClO (hipocloroso).",
       "**Força dos hidrácidos**: **fortes** HCl, HBr, HI; **moderado** HF; **fracos** os demais (H2S, HCN).",
       "**Força dos oxiácidos**: calcule (n.º de O) − (n.º de H ionizáveis): **≥ 2 forte** (H2SO4, HNO3, HClO4); **= 1 moderado** (H3PO4); **= 0 fraco** (HClO). "
       "Exceção: **H2CO3 é fraco** (instável, decompõe-se em CO2 e água).",
       "**Cotidiano**: H2SO4 em baterias automotivas (muito corrosivo e desidratante); HCl comercial (**ácido muriático**, limpeza) e no suco gástrico; H3PO4 em "
       "refrigerantes de cola; ácido acético (orgânico) no vinagre.",
       "Ao **diluir** ácido sulfúrico concentrado, **adicione o ácido à água**, devagar, e nunca o contrário: a reação libera muito calor e pode projetar o "
       "líquido."),

    h2("3. Bases (hidróxidos)"),
    bl("Nome: **hidróxido de** + cátion: NaOH (hidróxido de sódio, **soda cáustica**), Ca(OH)2 (**cal hidratada**, cal extinta), Mg(OH)2 (**leite de magnésia**, "
       "antiácido), NH4OH (hidróxido de amônio, solução aquosa de amônia), Al(OH)3 (antiácido; formado no tratamento de água).",
       "**Fortes**: hidróxidos dos **metais alcalinos** (grupo 1) e **alcalinoterrosos** (grupo 2), exceto Be e Mg. **Fracas**: as demais, incluindo **NH4OH**.",
       "**Solubilidade**: os hidróxidos alcalinos e o NH4OH são **solúveis**; os alcalinoterrosos, **pouco solúveis**; os demais, praticamente insolúveis.",
       "Bases fortes são **cáusticas**: destroem tecidos e exigem os mesmos cuidados dos ácidos fortes."),

    h2("4. Sais e neutralização"),
    bl("**Neutralização**: ácido + base → **sal + água**. HCl + NaOH → **NaCl + H2O**; H2SO4 + 2 NaOH → Na2SO4 + 2 H2O.",
       "Nome do sal: troca-se a terminação do ácido: **-ídrico → -eto**, **-ico → -ato**, **-oso → -ito** (memorize: “o mosquito tem bico de pato”: -oso → -ito; -ico → -ato). "
       "Ex.: ácido sulfúrico → **sulfato**; ácido nitroso → **nitrito**; ácido clorídrico → **cloreto**.",
       "**Sais do cotidiano**: NaCl (sal de cozinha); **NaHCO3** (bicarbonato de sódio: fermento, antiácido e base de **pó químico** para extintores); **CaCO3** "
       "(calcário, mármore); **NaClO** (hipoclorito de sódio, **água sanitária**); CaSO4 (gesso); NaF (flúor em pasta de dente); KNO3 (salitre, pólvora).",
       "Sal **hidrogenado** (ácido): NaHCO3. **Hidroxilado** (básico): Mg(OH)Cl. **Hidratado**: CuSO4·5H2O."),
    key("Indicadores ácido-base",
        "**Fenolftaleína**: **incolor** em meio ácido ou neutro e **rosa** em meio básico. **Papel de tornassol**: azul fica **vermelho** no ácido; vermelho fica "
        "**azul** na base. O extrato de repolho roxo também muda de cor com o pH."),

    h2("5. Óxidos"),
    tb(["Tipo", "Comportamento", "Exemplos"], [0.18, 0.44, 0.38], [
        ("**Ácidos**", "Reagem com **água** formando **ácido** e com bases formando sal + água", "**CO2, SO2, SO3, NO2** (em geral, de ametais)"),
        ("**Básicos**", "Reagem com água formando **base** e com ácidos formando sal + água", "**CaO** (cal viva), Na2O, MgO (metais alcalinos e alcalinoterrosos)"),
        ("**Anfóteros**", "Reagem com ácidos **e** com bases", "Al2O3, ZnO"),
        ("**Neutros**", "Não reagem com água, ácidos ou bases", "**CO**, NO, N2O"),
        ("**Peróxidos**", "Oxigênio com Nox −1", "H2O2 (água oxigenada), Na2O2"),
    ]),
    bl("**Chuva ácida**: SO2 e SO3 (queima de combustíveis com enxofre) e NO2 (motores) reagem com a água da atmosfera formando H2SO4 e HNO3. Corrói "
       "monumentos de mármore (CaCO3), metais e acidifica solos e lagos. A chuva **normal** já é levemente ácida (pH ≈ 5,6) pelo CO2 dissolvido.",
       "**CaO + H2O → Ca(OH)2**: a cal viva reage com água liberando **muito calor** (risco de queimaduras e de incêndio em contato com materiais combustíveis).",
       "**Monóxido de carbono (CO)**: óxido **neutro**, incolor e inodoro, produzido na **combustão incompleta**; liga-se à hemoglobina e é a principal causa de "
       "morte por intoxicação em incêndios."),

    h2("6. Como o Cebraspe cobra"),
    bl("Arrhenius: ácido libera **H⁺**; base, **OH⁻**. Brønsted: ácido **doa** H⁺.",
       "HCl, HBr, HI: **fortes**; HF moderado; H2CO3 fraco.",
       "Ácido + base → **sal + água**.",
       "-ídrico → **-eto**; -ico → **-ato**; -oso → **-ito**.",
       "CO2, SO2, NO2: **óxidos ácidos**; CaO: **básico**; CO: **neutro**.",
       "Fenolftaleína: **rosa** em base."),
]

QUIZ = quiz([
    ("C", "Segundo Arrhenius, ácido é toda substância que, em água, libera íons H⁺ como único cátion.", "Forma H3O⁺."),
    ("C", "Segundo Brønsted-Lowry, base é a espécie que recebe prótons.", "Receptor de H⁺."),
    ("E", "Segundo Lewis, ácido é a espécie que doa um par de elétrons.", "Ácido de Lewis recebe par de elétrons."),
    ("C", "O HCl é um ácido forte, e o HF é um ácido moderado.", "Hidrácidos."),
    ("E", "O ácido carbônico (H2CO3) é um ácido forte.", "É fraco e instável."),
    ("C", "O ácido sulfúrico (H2SO4) é um oxiácido forte.", "4 − 2 = 2."),
    ("E", "O ácido sulfídrico é um oxiácido.", "H2S não tem oxigênio: hidrácido."),
    ("C", "Na diluição do ácido sulfúrico concentrado, deve-se adicionar o ácido à água, lentamente.", "Reação muito exotérmica."),
    ("C", "O hidróxido de sódio, conhecido como soda cáustica, é uma base forte.", "Metal alcalino."),
    ("E", "O hidróxido de amônio é uma base forte e insolúvel.", "Fraca e solúvel."),
    ("C", "A reação HCl + NaOH → NaCl + H2O é uma neutralização.", "Ácido + base."),
    ("E", "O sal derivado do ácido nítrico (HNO3) é chamado de nitrito.", "Nitrato (-ico → -ato)."),
    ("C", "O bicarbonato de sódio (NaHCO3) é utilizado na composição de pós químicos para extintores.", "Pó químico seco."),
    ("C", "O hipoclorito de sódio é o princípio ativo da água sanitária.", "NaClO."),
    ("E", "A fenolftaleína fica rosa em meio ácido.", "Rosa em meio básico."),
    ("C", "O CO2 e o SO2 são óxidos ácidos.", "Formam ácidos com água."),
    ("E", "O óxido de cálcio (CaO) é um óxido ácido.", "É básico (cal viva)."),
    ("C", "O monóxido de carbono é um óxido neutro.", "Não reage com água, ácidos ou bases."),
    ("C", "A chuva ácida está associada à emissão de óxidos de enxofre e de nitrogênio.", "Formam H2SO4 e HNO3."),
    ("E", "A reação da cal viva com a água é endotérmica.", "É fortemente exotérmica."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 1. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", SRC_A]
