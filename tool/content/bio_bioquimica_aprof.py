# -- coding: utf-8 --
"""Biologia · Bioquímica: proteínas, lipídios e ácidos nucleicos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "BIO-02"

MATERIAL = material(
    "bio-bioquimica-02", "BIO", TOPIC, "aprofundado",
    "Bioquímica: proteínas, lipídios e ácidos nucleicos", "Biologia · Moléculas da vida",
    "biologia_bioquimica_aprofundado", "Biologia_Bioquimica_APROFUNDADO.pdf",
    "Biologia  ·  Moléculas da vida",
    ["Bioquímica celular"],
    ["Água e sais minerais, carboidratos, lipídios, proteínas e enzimas, vitaminas, ácidos nucleicos (DNA e RNA),",
     "código genético e síntese de proteínas, com 20 questões no estilo Cebraspe."],
    [("01", "Água e sais minerais", "funções no organismo"),
     ("02", "Carboidratos e lipídios", "energia, reserva e estrutura"),
     ("03", "Proteínas e enzimas", "aminoácidos, estrutura e desnaturação"),
     ("04", "Vitaminas", "funções e carências"),
     ("05", "Ácidos nucleicos", "DNA, RNA e duplicação"),
     ("06", "Código genético e síntese proteica", "transcrição e tradução"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Bioquímica: proteínas, lipídios e ácidos nucleicos — Biologia",
    "Base: biologia do ensino médio (Amabis e Martho; Lopes e Rosso).", 85)

MATERIAL["header"] = "Biologia · Bioquímica celular"

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **associações**: qual molécula dá energia rápida (**carboidrato**), qual é reserva de longo prazo (**lipídio**), quem catalisa reações "
         "(**enzimas**, que são proteínas) e as diferenças entre **DNA e RNA**. O ponto mais cobrado é a **síntese de proteínas**: transcrição no núcleo, tradução "
         "no ribossomo, com códons e anticódons."),

    h2("1. Água e sais minerais"),
    bl("A **água** é a substância mais abundante nos seres vivos (cerca de 60% a 70% do corpo humano). Funções: **solvente**, meio das reações, **transporte** de "
       "substâncias, **regulação térmica** (alto calor específico; suor) e lubrificação. A taxa de água varia com a **idade** (maior no embrião) e com o "
       "**tecido**.",
       "**Sais minerais**: **cálcio** (ossos, dentes, contração muscular, coagulação), **ferro** (hemoglobina; sua falta causa **anemia**), **iodo** (hormônios da "
       "tireoide; falta causa **bócio**), **sódio e potássio** (impulso nervoso, equilíbrio hídrico), **fósforo** (ossos, ATP, DNA), **magnésio** (clorofila)."),

    h2("2. Carboidratos e lipídios"),
    tb(["Molécula", "Exemplos", "Função"], [0.2, 0.42, 0.38], [
        ("**Monossacarídeos**", "**Glicose**, frutose, galactose; ribose e desoxirribose", "**Energia imediata** (glicose); compõem os ácidos nucleicos"),
        ("**Dissacarídeos**", "Sacarose (glicose + frutose), lactose, maltose", "Energia"),
        ("**Polissacarídeos**", "**Amido** (reserva vegetal), **glicogênio** (reserva animal, no fígado e músculos), **celulose** (parede vegetal), quitina", "Reserva e estrutura"),
        ("**Lipídios**", "Gorduras e óleos (triglicerídeos), fosfolipídios, **colesterol**, ceras", "**Reserva energética** de longo prazo, **isolante térmico**, membranas, hormônios"),
    ]),
    bl("Lipídios são **insolúveis em água** e fornecem cerca do **dobro** de energia por grama em relação a carboidratos e proteínas.",
       "**Fosfolipídios** formam a **membrana plasmática**; o **colesterol** compõe membranas animais e é precursor de hormônios esteroides (sexuais, "
       "cortisol) e da vitamina D."),

    h2("3. Proteínas e enzimas"),
    bl("**Proteínas** são polímeros de **aminoácidos** unidos por **ligações peptídicas**. Há **20** tipos de aminoácidos; os **essenciais** precisam vir da "
       "**dieta**.",
       "Estrutura: **primária** (sequência de aminoácidos), **secundária** (hélice ou folha), **terciária** (dobramento tridimensional) e **quaternária** (várias "
       "cadeias, como a hemoglobina). A **função depende da forma**.",
       "Funções: **estrutural** (colágeno, queratina), **transporte** (hemoglobina), **defesa** (anticorpos), **hormonal** (insulina), **contração** (actina e "
       "miosina) e **catalisadora** (enzimas).",
       "**Desnaturação**: perda da forma por **calor**, pH extremo ou agentes químicos, com perda da função (a clara do ovo cozida). A sequência primária se "
       "mantém."),
    key("Enzimas",
        "São **catalisadores biológicos** (em geral proteínas): **aceleram** reações diminuindo a **energia de ativação**, **não** são consumidas e são "
        "**específicas** (modelo chave-fechadura). Cada enzima tem **temperatura** e **pH ótimos**: a pepsina do estômago age em pH ácido; a amilase da saliva, "
        "em pH próximo do neutro. A **febre muito alta** pode desnaturar enzimas."),

    h2("4. Vitaminas"),
    tb(["Vitamina", "Função", "Carência"], [0.18, 0.42, 0.4], [
        ("**A** (lipossolúvel)", "Visão, pele e mucosas", "**Cegueira noturna**, xeroftalmia"),
        ("**D** (lipossolúvel)", "Absorção de **cálcio**; produzida na pele com **sol**", "**Raquitismo** (crianças), osteomalácia"),
        ("**K** (lipossolúvel)", "**Coagulação** do sangue", "Hemorragias"),
        ("**C** (hidrossolúvel)", "Colágeno, antioxidante, imunidade", "**Escorbuto** (sangramento gengival)"),
        ("**B1, B12** e ácido fólico (hidrossolúveis)", "Metabolismo, sistema nervoso, formação de hemácias", "Beribéri (B1); anemia (B12, ácido fólico)"),
    ]),

    h2("5. Ácidos nucleicos"),
    tb(["", "DNA", "RNA"], [0.22, 0.39, 0.39], [
        ("**Açúcar**", "**Desoxirribose**", "**Ribose**"),
        ("**Bases**", "A, **T**, C, G", "A, **U** (uracila), C, G"),
        ("**Fitas**", "**Dupla hélice** (Watson e Crick)", "Fita **simples**"),
        ("**Pareamento**", "**A–T** e **C–G**", "A–U no pareamento com o DNA"),
        ("**Função**", "Guarda a informação genética (genes)", "Executa: **RNAm** (mensagem), **RNAt** (transporta aminoácidos), **RNAr** (ribossomos)"),
    ]),
    bl("Unidade: **nucleotídeo** = fosfato + açúcar + base nitrogenada.",
       "**Duplicação** do DNA é **semiconservativa**: cada nova molécula tem **uma fita antiga** e uma nova. Ocorre antes da divisão celular.",
       "Se 30% das bases de um DNA são adenina, há 30% de timina e 20% de citosina e 20% de guanina (regra de Chargaff)."),

    h2("6. Código genético e síntese de proteínas"),
    bl("**Transcrição** (no **núcleo**, em eucariotos): o DNA serve de molde para o **RNAm**. Ex.: DNA TAC → RNAm **AUG**.",
       "**Tradução** (no **ribossomo**, no citoplasma): cada **códon** (trinca de bases do RNAm) corresponde a um aminoácido, trazido pelo **RNAt**, que tem o "
       "**anticódon** complementar.",
       "O **código genético** é **degenerado** (vários códons para o mesmo aminoácido) e **quase universal** (o mesmo em quase todos os seres vivos, o que "
       "permite a **transgenia**). **AUG** é o códon de **início** (metionina); há três códons de **parada**.",
       "**Mutação**: alteração na sequência do DNA; pode trocar um aminoácido (ex.: anemia falciforme) ou não ter efeito (por causa da degeneração do código)."),

    h2("7. Como o Cebraspe cobra"),
    bl("Glicose: energia **imediata**; glicogênio: reserva **animal**; amido: reserva **vegetal**.",
       "Lipídio: **reserva** e isolante; colesterol forma **hormônios**.",
       "Enzima: catalisador **específico**; calor e pH alteram a atividade.",
       "DNA: desoxirribose, **timina**, dupla fita; RNA: ribose, **uracila**, fita simples.",
       "Transcrição no **núcleo**; tradução no **ribossomo**.",
       "Código **degenerado** e **universal**."),
]

QUIZ = quiz([
    ("C", "A água atua como solvente e participa da regulação térmica dos seres vivos.", "Alto calor específico."),
    ("E", "A carência de iodo na alimentação causa raquitismo.", "Causa bócio; raquitismo é falta de vitamina D."),
    ("C", "O ferro é componente da hemoglobina, e sua carência pode causar anemia.", "Transporte de O2."),
    ("C", "O glicogênio é o polissacarídeo de reserva dos animais, armazenado no fígado e nos músculos.", "Reserva animal."),
    ("E", "A celulose é o polissacarídeo de reserva energética dos animais.", "É estrutural, da parede vegetal."),
    ("C", "Os lipídios fornecem mais energia por grama do que os carboidratos.", "Cerca do dobro."),
    ("C", "O colesterol é precursor dos hormônios esteroides.", "Hormônios sexuais."),
    ("E", "As proteínas são formadas por nucleotídeos unidos por ligações peptídicas.", "Por aminoácidos."),
    ("C", "Aminoácidos essenciais são aqueles que o organismo não produz e devem ser obtidos na dieta.", "Essenciais."),
    ("E", "Na desnaturação, a proteína perde sua sequência de aminoácidos.", "Perde a forma; a sequência primária se mantém."),
    ("C", "As enzimas diminuem a energia de ativação das reações e não são consumidas.", "Catalisadores."),
    ("E", "Todas as enzimas do corpo humano atuam no mesmo pH ótimo.", "A pepsina age em pH ácido; a amilase, perto do neutro."),
    ("C", "A vitamina D participa da absorção de cálcio, e sua síntese depende da exposição ao sol.", "Pele."),
    ("E", "O escorbuto é causado pela carência de vitamina A.", "Vitamina C."),
    ("C", "O DNA contém desoxirribose e a base timina; o RNA contém ribose e a base uracila.", "Diferenças."),
    ("E", "No DNA, a adenina pareia com a citosina.", "A–T e C–G."),
    ("C", "A duplicação do DNA é semiconservativa.", "Uma fita antiga e uma nova."),
    ("C", "Na transcrição, o DNA serve de molde para a síntese de RNA mensageiro.", "No núcleo."),
    ("E", "A tradução ocorre no núcleo da célula eucariótica.", "Ocorre nos ribossomos."),
    ("C", "O código genético é degenerado, pois um mesmo aminoácido pode ser codificado por mais de um códon.", "Degeneração."),
], 20)

SOURCES = ["AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", "LOPES, S.; ROSSO, S. Bio. Saraiva.", SRC_A]
