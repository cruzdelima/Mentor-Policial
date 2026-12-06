# -- coding: utf-8 --
"""Química · Química aplicada: petróleo, polímeros e siderurgia — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:quimica-aplicada-petroleo-polimeros-e-siderurgia"

MATERIAL = material(
    "qui-aplicada-02", "QUI", TOPIC, "aprofundado",
    "Química aplicada: petróleo, polímeros e siderurgia", "Química · Química aplicada",
    "quimica_aplicada_aprofundado", "Quimica_Aplicada_Petroleo_Polimeros_Siderurgia_APROFUNDADO.pdf",
    "Química  ·  Química aplicada",
    ["Petróleo, polímeros", "e siderurgia"],
    ["Petróleo e combustíveis (destilação, craqueamento, octanagem, gás natural e biocombustíveis), polímeros vinílicos,",
     "acrílicos e diênicos, e siderurgia (alto-forno, ferro-gusa e aço), com 20 questões no estilo Cebraspe."],
    [("01", "Petróleo", "frações, destilação fracionada e craqueamento"),
     ("02", "Combustíveis", "gasolina, diesel, GLP, gás natural e biocombustíveis"),
     ("03", "Polímeros", "adição (vinílicos, acrílicos, dienos) e condensação"),
     ("04", "Siderurgia", "alto-forno, ferro-gusa e aço"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Química aplicada: petróleo, polímeros e siderurgia — Química",
    "Base: química orgânica e química industrial do ensino médio (Feltre, vol. 3).", 60)

THEORY = [
    exam("Como estudar este material",
         "As questões são **conceituais**: a ordem das **frações** do petróleo, o que é **craqueamento** e **octanagem**, qual **monômero** forma cada polímero e "
         "a diferença entre **ferro-gusa** e **aço** (o teor de **carbono**). Ligue cada item ao serviço: GLP e gasolina são os combustíveis das ocorrências "
         "mais comuns, e a queima de plásticos como o **PVC** libera gases tóxicos e corrosivos."),

    h2("1. Petróleo"),
    bl("Mistura complexa de **hidrocarbonetos** (com compostos de enxofre, nitrogênio e oxigênio), de origem **fóssil** (matéria orgânica soterrada por milhões "
       "de anos). É menos denso que a água e insolúvel nela.",
       "**Refino**: a **destilação fracionada** separa as frações pelos **pontos de ebulição**: quanto **maior** a cadeia, **maior** a temperatura de ebulição."),
    tb(["Fração (do topo para a base da torre)", "Carbonos (aprox.)", "Uso"], [0.4, 0.2, 0.4], [
        ("**Gás** (GLP)", "C1 a C4", "Gás de cozinha (propano e butano), petroquímica"),
        ("**Gasolina** e nafta", "C5 a C10", "Combustível automotivo; nafta para petroquímica"),
        ("**Querosene**", "C10 a C16", "Combustível de aviação"),
        ("**Óleo diesel**", "C15 a C18", "Caminhões, ônibus, geradores"),
        ("**Óleos lubrificantes** e parafina", "> C18", "Lubrificação, velas"),
        ("**Resíduo** (asfalto, piche)", "Cadeias muito longas", "Pavimentação, impermeabilização"),
    ]),
    bl("**Craqueamento** (cracking): **quebra** de moléculas grandes em menores (com calor e catalisador), aumentando a produção de **gasolina** e de GLP.",
       "**Octanagem**: resistência da gasolina à **detonação** (autoignição precoce no motor). Escala: **isoctano = 100** e **n-heptano = 0**. Gasolina com "
       "octanagem 87 resiste como uma mistura de 87% de isoctano e 13% de heptano. Cadeias **ramificadas** têm octanagem **maior**.",
       "**Enxofre** no combustível gera **SO2** na queima (**chuva ácida**); por isso o diesel atual tem baixo teor de enxofre (S10)."),

    h2("2. Gases combustíveis e biocombustíveis"),
    bl("**GLP** (gás liquefeito de petróleo): **propano e butano**, liquefeitos sob pressão no botijão; **mais denso que o ar** (acumula-se no chão); recebe "
       "**odorizante** (mercaptana) para detectar vazamentos.",
       "**Gás natural** (GNV, gás encanado): principalmente **metano**; **menos denso que o ar** (sobe e se dispersa). Queima mais limpa que a dos derivados líquidos.",
       "**Etanol**: obtido da **fermentação** da cana-de-açúcar (no Brasil); renovável; misturado à gasolina.",
       "**Biodiesel**: obtido por **transesterificação** de óleos vegetais ou gorduras com metanol ou etanol (gera glicerina); misturado ao diesel.",
       "**Biogás**: metano da decomposição anaeróbia de lixo e esgoto."),
    trap("Pegadinha: GLP x gás natural",
         "O **GLP** é **mais denso** que o ar e se **acumula em partes baixas** (ralos, porões); o **gás natural** (metano) é **mais leve** e sobe. Isso muda a "
         "ventilação e a busca de bolsões numa ocorrência de vazamento."),

    h2("3. Polímeros"),
    bl("**Polímeros** são macromoléculas formadas pela união de muitas unidades pequenas, os **monômeros** (polimerização).",
       "**Adição**: o monômero tem **dupla ligação**, que se abre, e **não** há subproduto. **Condensação**: dois monômeros diferentes reagem com **saída** de "
       "uma molécula pequena (geralmente **água**)."),
    tb(["Polímero (adição)", "Monômero", "Usos"], [0.3, 0.3, 0.4], [
        ("**Polietileno (PE)**", "Eteno (etileno)", "Sacolas, garrafas, filmes"),
        ("**Polipropileno (PP)**", "Propeno", "Potes, para-choques, cordas"),
        ("**PVC** (policloreto de vinila)", "Cloreto de vinila (cloroeteno)", "Tubos, fios; na queima libera **HCl**"),
        ("**Poliestireno (PS)**", "Estireno (vinilbenzeno)", "Copos; expandido = **isopor**"),
        ("**Teflon (PTFE)**", "Tetrafluoretileno", "Antiaderentes; muito resistente ao calor"),
        ("**Acrílico (PMMA)**", "Metacrilato de metila", "Placas transparentes, lentes"),
        ("**Borrachas (dienos)**", "Isopreno (natural); butadieno (sintética)", "Pneus, mangueiras; **vulcanização** com enxofre aumenta a resistência"),
    ]),
    bl("**Condensação**: **PET** (poliéster: garrafas, fibras), **náilon** (poliamida: tecidos, cordas), **baquelite** (fenol + formaldeído).",
       "**Termoplásticos** (PE, PP, PVC, PET) amolecem com o calor e podem ser **reciclados**; **termofixos** (baquelite, borracha vulcanizada) não amolecem."),

    h2("4. Siderurgia"),
    bl("**Matérias-primas** do alto-forno: **minério de ferro** (hematita, Fe2O3; magnetita, Fe3O4), **coque** (carvão, combustível e **redutor**) e **calcário** "
       "(CaCO3, **fundente**, que remove impurezas como a sílica, formando a **escória**).",
       "**Reações**: C + O2 → CO2; CO2 + C → 2 CO; **Fe2O3 + 3 CO → 2 Fe + 3 CO2**. O **monóxido de carbono** é o agente **redutor** do minério.",
       "**Ferro-gusa**: produto do alto-forno, com **alto teor de carbono** (cerca de 3,5% a 4,5%) e impurezas; é **duro e quebradiço**.",
       "**Aço**: obtido do gusa no **conversor** (com injeção de **oxigênio**, que queima o excesso de carbono); contém **menos de cerca de 2%** de carbono; é "
       "**resistente e maleável**.",
       "**Aço inoxidável**: liga de ferro com **cromo** (e níquel), que forma película protetora contra a corrosão."),

    h2("5. Como o Cebraspe cobra"),
    bl("Destilação fracionada: cadeias **maiores** saem **embaixo**.",
       "Craqueamento: **quebra** de cadeias para mais gasolina.",
       "Octanagem: resistência à **detonação** (isoctano = 100).",
       "GLP **pesado**; gás natural **leve**.",
       "PE: eteno; PVC: cloreto de vinila; isopor: **poliestireno**.",
       "Gusa: **muito** carbono; aço: **pouco**; CO reduz o minério."),
]

QUIZ = quiz([
    ("C", "O petróleo é uma mistura de hidrocarbonetos, separada em frações por destilação fracionada.", "Pontos de ebulição."),
    ("E", "Na destilação fracionada do petróleo, as frações de cadeias mais longas são recolhidas no topo da torre.", "No topo saem as mais leves."),
    ("C", "O GLP é constituído principalmente de propano e butano.", "C3 e C4."),
    ("C", "O craqueamento consiste na quebra de moléculas grandes em moléculas menores.", "Aumenta a gasolina."),
    ("E", "A octanagem indica a quantidade de octano presente na gasolina.", "Indica a resistência à detonação."),
    ("C", "Na escala de octanagem, atribui-se 100 ao isoctano e 0 ao n-heptano.", "Padrões."),
    ("E", "O GLP é menos denso que o ar e, em caso de vazamento, acumula-se junto ao teto.", "É mais denso e acumula-se nas partes baixas."),
    ("C", "O gás natural é composto principalmente de metano.", "GNV."),
    ("C", "O biodiesel é obtido por transesterificação de óleos ou gorduras.", "Com metanol ou etanol."),
    ("E", "O etanol brasileiro é obtido principalmente da destilação do petróleo.", "Fermentação da cana."),
    ("C", "O polietileno é obtido pela polimerização do eteno.", "Adição."),
    ("C", "A combustão do PVC pode liberar cloreto de hidrogênio, gás tóxico e corrosivo.", "Contém cloro."),
    ("E", "O isopor é formado por polietileno expandido.", "Poliestireno expandido."),
    ("C", "Nas reações de polimerização por condensação, há liberação de uma molécula pequena, como a água.", "Ex.: PET, náilon."),
    ("E", "A vulcanização da borracha consiste na adição de cloro, tornando-a mais frágil.", "Adição de enxofre; mais resistente."),
    ("C", "Os termoplásticos amolecem com o aquecimento e podem ser reciclados.", "PE, PP, PET."),
    ("C", "No alto-forno, o monóxido de carbono atua como agente redutor do óxido de ferro.", "Fe2O3 + 3 CO."),
    ("E", "O calcário é adicionado ao alto-forno como principal agente redutor do minério.", "É fundente; forma escória."),
    ("C", "O ferro-gusa tem maior teor de carbono que o aço.", "Gusa ≈ 4%; aço < 2%."),
    ("E", "O aço é obtido pela adição de carbono ao ferro-gusa no conversor.", "Retira-se carbono com oxigênio."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 3. Moderna.", "PETROBRAS e ANP: materiais institucionais sobre refino e combustíveis.", SRC_A]
