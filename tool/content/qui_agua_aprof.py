# -- coding: utf-8 --
"""Química · Química da água — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:quimica-da-agua"

MATERIAL = material(
    "qui-agua-02", "QUI", TOPIC, "aprofundado",
    "Química da água", "Química · Água",
    "quimica_agua_aprofundado", "Quimica_Agua_APROFUNDADO.pdf",
    "Química  ·  Água",
    ["Química da água"],
    ["Estrutura e propriedades físico-químicas da água, ciclo hidrológico, dureza, poluição e eutrofização, e as etapas",
     "do tratamento para consumo humano (coagulação, floculação, decantação, filtração, desinfecção), com 20 questões."],
    [("01", "Estrutura e propriedades", "polaridade, ligações de hidrogênio e anomalias"),
     ("02", "Água na natureza", "ciclo, dureza e parâmetros de qualidade"),
     ("03", "Poluição", "esgoto, DBO, eutrofização e metais"),
     ("04", "Tratamento", "etapas da estação de tratamento de água"),
     ("05", "A água no combate ao fogo", "por que ela é o principal agente extintor"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Química da água — Química",
    "Base: química do ensino médio; Ministério da Saúde, padrão de potabilidade (Portaria GM/MS 888/2021).", 60)

THEORY = [
    exam("Como estudar este material",
         "Dois blocos caem sempre: as **propriedades** que vêm das **ligações de hidrogênio** (alto ponto de ebulição, alto calor específico, gelo que flutua) e "
         "a **sequência do tratamento** (coagulação → floculação → decantação → filtração → desinfecção → fluoretação), com o **produto químico** de cada etapa."),

    h2("1. Estrutura e propriedades"),
    bl("Molécula **angular** (≈ 104,5°) e **polar**; entre as moléculas formam-se **ligações de hidrogênio**.",
       "Consequências: **ponto de ebulição alto** (100 °C ao nível do mar) para uma molécula tão pequena; **alto calor específico** (1 cal/g·°C: aquece e esfria "
       "devagar, regulando o clima); **alto calor latente de vaporização** (≈ 540 cal/g); **alta tensão superficial**.",
       "**Anomalia da água**: a densidade é **máxima a 4 °C**; ao congelar, a água **expande** (cerca de 9%) e o **gelo é menos denso**, por isso **flutua** e lagos "
       "congelam de cima para baixo, preservando a vida no fundo. A expansão também rompe canos e rochas.",
       "**“Solvente universal”**: por ser polar, dissolve muitas substâncias iônicas e polares (mas não óleos e gorduras).",
       "**Autoionização**: H2O ⇌ H⁺ + OH⁻; água pura a 25 °C tem **pH 7**."),

    h2("2. Água na natureza"),
    bl("**Ciclo hidrológico**: evaporação, transpiração, condensação (nuvens), precipitação, infiltração e escoamento; movido pela **energia solar**.",
       "Cerca de **97%** da água do planeta é **salgada**; da água doce, a maior parte está em **geleiras** e **aquíferos**.",
       "**Água dura**: rica em íons **Ca²⁺ e Mg²⁺**; dificulta a formação de espuma do sabão e forma **incrustações** em caldeiras e canos.",
       "**Parâmetros de qualidade**: pH, turbidez, cor, **oxigênio dissolvido (OD)**, **coliformes** (indicam contaminação fecal), cloro residual, metais.",
       "**Potável**: própria para consumo humano, dentro dos limites do padrão de potabilidade do Ministério da Saúde (Portaria GM/MS 888/2021)."),

    h2("3. Poluição"),
    bl("**Esgoto doméstico** lançado sem tratamento traz matéria orgânica, que é decomposta por bactérias que **consomem oxigênio**.",
       "**DBO** (demanda bioquímica de oxigênio): quantidade de O2 que os microrganismos consomem para decompor a matéria orgânica. **DBO alta** = água **mais "
       "poluída** e **menos oxigênio** para os peixes.",
       "**Eutrofização**: excesso de **nutrientes** (nitrogênio e **fósforo**, de esgoto, detergentes e fertilizantes) → **proliferação de algas** → morte e "
       "decomposição das algas → **queda do oxigênio** → mortandade de peixes e mau cheiro.",
       "**Metais pesados** (mercúrio, chumbo, cádmio) acumulam-se ao longo da cadeia alimentar (**bioacumulação**). O mercúrio do garimpo é um exemplo.",
       "**Poluição térmica**: água aquecida dissolve **menos oxigênio**."),

    h2("4. Tratamento para consumo humano (ETA)"),
    tb(["Etapa", "O que acontece"], [0.25, 0.75], [
        ("**Captação e gradeamento**", "Retirada da água do manancial e remoção de materiais grandes"),
        ("**Coagulação**", "Adição de **sulfato de alumínio** (ou cloreto férrico) e, se preciso, **cal** para ajustar o pH; forma-se o **hidróxido de alumínio**, "
         "gelatinoso, que agrega as impurezas"),
        ("**Floculação**", "Agitação lenta: as partículas se juntam em **flocos** maiores"),
        ("**Decantação** (sedimentação)", "Os flocos, mais densos, **depositam-se** no fundo dos tanques"),
        ("**Filtração**", "Passagem por camadas de **areia**, **cascalho** e **carvão** (antracito), que retêm partículas restantes"),
        ("**Desinfecção**", "**Cloração** (cloro gasoso ou hipoclorito): Cl2 + H2O → HCl + **HClO** (ácido hipocloroso, bactericida). Mantém-se **cloro residual** "
         "na rede para proteger a água até a torneira. Alternativas: ozônio, radiação ultravioleta"),
        ("**Fluoretação**", "Adição de compostos de **flúor** para prevenir **cáries**"),
        ("**Correção de pH**", "Adição de **cal** para evitar corrosão das tubulações"),
    ]),
    bl("**Dessalinização** da água do mar: **osmose reversa** (membranas sob pressão) ou destilação.",
       "**Tratamento de esgoto (ETE)**: remove sólidos e matéria orgânica (processos biológicos com bactérias) antes de devolver a água ao rio."),
    trap("Pegadinha: filtração não desinfeta",
         "A filtração remove **partículas**, mas **não** garante a eliminação de microrganismos: a etapa que **mata** bactérias e vírus é a **desinfecção** "
         "(cloração). E ferver a água em casa desinfeta, mas **não** remove substâncias químicas dissolvidas."),

    h2("5. A água no combate ao fogo"),
    bl("É o agente mais usado por ser **abundante, barata** e muito eficiente no **resfriamento**: absorve muito calor ao aquecer (alto calor específico) e, "
       "sobretudo, ao **vaporizar** (≈ 540 cal/g).",
       "Ao virar vapor, **expande-se** muito (cerca de 1.700 vezes), ajudando a **abafar** (deslocando o oxigênio).",
       "Limitações: **conduz eletricidade** (com sais dissolvidos) — não usar em equipamentos energizados; **reage** com metais alcalinos e outros produtos "
       "(classe D, painéis com X); **não** se mistura com óleos e gasolina, que flutuam sobre ela e podem se **espalhar**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Água: **angular, polar**, ligações de hidrogênio.",
       "Densidade máxima a **4 °C**; gelo **flutua**.",
       "Água dura: **Ca²⁺ e Mg²⁺**.",
       "DBO alta = **mais poluída**; eutrofização: **N e P** → algas → falta de O2.",
       "Coagulação com **sulfato de alumínio**; desinfecção com **cloro** (HClO).",
       "Ordem: coagulação, floculação, decantação, filtração, desinfecção, fluoretação."),
]

QUIZ = quiz([
    ("C", "A molécula de água é polar e tem geometria angular.", "≈ 104,5°."),
    ("C", "As ligações de hidrogênio explicam o elevado ponto de ebulição da água em relação a moléculas de tamanho semelhante.", "Forças intensas."),
    ("E", "A água atinge sua densidade máxima a 0 °C.", "A 4 °C."),
    ("C", "O gelo flutua na água líquida porque é menos denso que ela.", "Expansão ao congelar."),
    ("C", "O alto calor específico da água contribui para a regulação da temperatura do planeta.", "1 cal/g·°C."),
    ("E", "A água dissolve facilmente óleos e gorduras, por ser o solvente universal.", "Óleos são apolares."),
    ("C", "A dureza da água está associada à presença de íons cálcio e magnésio.", "Água dura."),
    ("E", "Quanto maior a DBO de um rio, maior a quantidade de oxigênio disponível para os peixes.", "DBO alta = menos oxigênio."),
    ("C", "A eutrofização está associada ao excesso de nutrientes, como nitrogênio e fósforo.", "Proliferação de algas."),
    ("E", "Na eutrofização, a proliferação de algas aumenta permanentemente o oxigênio dissolvido no fundo do lago.", "A decomposição consome O2."),
    ("C", "O mercúrio é um metal pesado que se acumula ao longo da cadeia alimentar.", "Bioacumulação."),
    ("C", "Na coagulação, adiciona-se sulfato de alumínio, que forma hidróxido de alumínio gelatinoso.", "Agrega impurezas."),
    ("E", "Na floculação, a água é agitada vigorosamente para separar os flocos.", "Agitação lenta para juntá-los."),
    ("C", "Na decantação, os flocos formados depositam-se no fundo do tanque.", "Sedimentação."),
    ("E", "A filtração é a etapa responsável pela eliminação dos microrganismos patogênicos.", "É a desinfecção."),
    ("C", "Na cloração, forma-se ácido hipocloroso, de ação bactericida.", "HClO."),
    ("C", "A fluoretação da água tem por objetivo prevenir cáries.", "Saúde bucal."),
    ("E", "A ordem correta das etapas da ETA é filtração, coagulação, decantação e floculação.", "Coagulação, floculação, decantação, filtração."),
    ("C", "A osmose reversa pode ser usada para dessalinizar a água do mar.", "Membranas."),
    ("C", "Na vaporização, a água absorve grande quantidade de calor, o que a torna eficiente no resfriamento do fogo.", "≈ 540 cal/g."),
], 20)

SOURCES = ["BRASIL. Ministério da Saúde. Portaria GM/MS nº 888/2021 (padrão de potabilidade).", "FELTRE, R. Química. Moderna.", SRC_A]
