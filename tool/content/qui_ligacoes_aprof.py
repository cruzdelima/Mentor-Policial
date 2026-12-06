# -- coding: utf-8 --
"""Química · Ligações químicas e geometria molecular — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "QUI-02"

MATERIAL = material(
    "qui-ligacoes-02", "QUI", TOPIC, "aprofundado",
    "Ligações químicas e geometria molecular", "Química · Estrutura da matéria",
    "quimica_ligacoes_aprofundado", "Quimica_Ligacoes_Geometria_Molecular_APROFUNDADO.pdf",
    "Química  ·  Estrutura da matéria",
    ["Ligações químicas e", "geometria molecular"],
    ["Regra do octeto, ligações iônica, covalente e metálica, estruturas de Lewis, número de oxidação, geometria e",
     "polaridade das moléculas e forças intermoleculares, com 20 questões no estilo Cebraspe."],
    [("01", "Regra do octeto", "por que os átomos se ligam"),
     ("02", "Ligação iônica", "metal + ametal; propriedades dos compostos"),
     ("03", "Ligação covalente e metálica", "compartilhamento e mar de elétrons"),
     ("04", "Número de oxidação", "regras e cálculo"),
     ("05", "Geometria e polaridade", "linear, angular, trigonal, piramidal, tetraédrica"),
     ("06", "Forças intermoleculares", "London, dipolo-dipolo e ligações de hidrogênio"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ligações químicas e geometria molecular — Química",
    "Base: química geral do ensino médio (Feltre; Usberco e Salvador).", 85)

THEORY = [
    exam("Como estudar este material",
         "Saiba identificar o **tipo de ligação** pelos elementos (metal + ametal = iônica; ametal + ametal = covalente; metal + metal = metálica), prever a "
         "**geometria** (a água é **angular**; o CO2 é **linear**) e decidir se a molécula é **polar**. Depois, ligue a polaridade às **forças intermoleculares** "
         "e às temperaturas de ebulição: as **ligações de hidrogênio** explicam por que a água ferve a 100 °C."),

    h2("1. Regra do octeto"),
    bl("Os átomos tendem a ficar com **8 elétrons na camada de valência** (2, no caso do hidrogênio e do hélio), como os **gases nobres**.",
       "Metais (1, 2 ou 3 elétrons de valência) tendem a **perder** elétrons e formar **cátions**; ametais (5, 6 ou 7) tendem a **ganhar** e formar **ânions** ou a "
       "**compartilhar** elétrons.",
       "Há exceções ao octeto (BF3 com 6 elétrons no boro; PCl5 e SF6 com mais de 8)."),

    h2("2. Ligação iônica"),
    bl("Ocorre entre **metal** e **ametal** (ou hidrogênio), por **transferência** de elétrons: o metal perde, o ametal ganha, e os íons se atraem.",
       "Fórmula: as cargas se compensam. Na⁺ e Cl⁻ → **NaCl**; Ca²⁺ e Cl⁻ → **CaCl2**; Al³⁺ e O²⁻ → **Al2O3**.",
       "**Compostos iônicos**: sólidos **cristalinos** à temperatura ambiente, **altas** temperaturas de fusão e ebulição, duros e quebradiços. **Conduzem "
       "corrente** quando **fundidos** ou **dissolvidos em água** (íons livres), mas **não** no estado sólido."),

    h2("3. Ligação covalente e ligação metálica"),
    bl("**Covalente**: entre **ametais** (e hidrogênio), por **compartilhamento** de pares de elétrons. Pode ser **simples** (H–H), **dupla** (O=O) ou **tripla** "
       "(N≡N). Na ligação **dativa** (coordenada), o par compartilhado vem de um só átomo.",
       "**Estrutura de Lewis**: mostra os elétrons de valência como pontos. Ex.: na água, o oxigênio tem **dois pares não ligantes** e faz duas ligações com H.",
       "**Compostos moleculares**: em geral temperaturas de fusão e ebulição **mais baixas**; não conduzem corrente (exceto ácidos que se ionizam em água).",
       "**Sólidos covalentes** (diamante, grafite, sílica) formam redes enormes e têm temperaturas de fusão muito **altas**.",
       "**Metálica**: entre **metais**; cátions mergulhados num **“mar de elétrons”** livres, o que explica **condutividade**, **brilho**, **maleabilidade** e "
       "**ductilidade**. **Ligas**: aço (Fe + C), bronze (Cu + Sn), latão (Cu + Zn), ouro 18 quilates (Au + Cu/Ag)."),

    h2("4. Número de oxidação (Nox)"),
    tb(["Regra", "Nox"], [0.6, 0.4], [
        ("Substância simples (O2, Fe, Cl2)", "**0**"),
        ("Hidrogênio em compostos (exceto hidretos metálicos, −1)", "**+1**"),
        ("Oxigênio em compostos (exceto peróxidos, −1)", "**−2**"),
        ("Metais alcalinos / alcalinoterrosos", "**+1** / **+2**"),
        ("Soma dos Nox", "**0** na molécula; igual à **carga** no íon"),
    ]),
    bl("Ex.: H2SO4 → 2(+1) + S + 4(−2) = 0 → **S = +6**. KMnO4 → +1 + Mn − 8 = 0 → **Mn = +7**. Íon NH4⁺ → N + 4 = +1 → **N = −3**."),

    h2("5. Geometria e polaridade"),
    tb(["Geometria", "Exemplos", "Ângulo", "Polaridade"], [0.2, 0.3, 0.2, 0.3], [
        ("**Linear**", "CO2, BeH2, HCl", "180°", "CO2 **apolar** (simétrica); HCl **polar**"),
        ("**Angular**", "**H2O**, SO2", "≈ 104,5° (água)", "**Polar**"),
        ("**Trigonal plana**", "BF3, SO3", "120°", "Apolar (ligantes iguais)"),
        ("**Piramidal**", "**NH3**, PH3", "≈ 107°", "**Polar**"),
        ("**Tetraédrica**", "**CH4**, CCl4", "109,5°", "Apolar (ligantes iguais)"),
    ]),
    bl("A geometria depende dos **pares de elétrons** ao redor do átomo central (teoria da repulsão dos pares, VSEPR): os pares **não ligantes** da água e da "
       "amônia “dobram” a molécula.",
       "**Ligação polar**: entre átomos de **eletronegatividades diferentes**. **Molécula polar**: os vetores das ligações **não se anulam** (geometria "
       "assimétrica). Uma molécula pode ter ligações polares e ser **apolar** (CO2, CH4).",
       "**Semelhante dissolve semelhante**: substâncias polares se dissolvem em solventes polares (sal e açúcar em água); apolares em apolares (gordura em "
       "gasolina)."),

    h2("6. Forças intermoleculares"),
    tb(["Força", "Onde ocorre", "Intensidade"], [0.28, 0.42, 0.3], [
        ("**Dipolo induzido** (London)", "Moléculas **apolares** (O2, CO2, CH4, hidrocarbonetos)", "Mais **fraca**"),
        ("**Dipolo-dipolo** (permanente)", "Moléculas **polares** (HCl, H2S)", "Intermediária"),
        ("**Ligação de hidrogênio**", "H ligado a **F, O ou N** (H2O, NH3, HF, álcoois)", "Mais **forte**"),
    ]),
    bl("Quanto **mais intensas** as forças intermoleculares, **maior** a temperatura de ebulição. Por isso a água (ligações de hidrogênio) ferve a 100 °C, "
       "enquanto o H2S, de massa maior, é gás à temperatura ambiente.",
       "Entre moléculas do mesmo tipo de força, o **tamanho** (massa) maior aumenta a temperatura de ebulição: na série dos alcanos, metano < etano < propano."),
    trap("Pegadinha: ligação de hidrogênio não é ligação covalente",
         "A **ligação de hidrogênio** é uma força **entre moléculas** (intermolecular). A ligação O–H **dentro** da molécula de água é **covalente** "
         "(intramolecular). Ferver a água rompe as ligações de hidrogênio, **não** as covalentes."),

    h2("7. Como o Cebraspe cobra"),
    bl("Metal + ametal: **iônica**; ametal + ametal: **covalente**.",
       "Iônico conduz **fundido ou em solução**, não sólido.",
       "Água: **angular** e **polar**; CO2: **linear** e **apolar**.",
       "CH4: **tetraédrica**; NH3: **piramidal**.",
       "Ligação de hidrogênio: H com **F, O ou N**.",
       "Forças mais intensas → ebulição **mais alta**."),
]

QUIZ = quiz([
    ("C", "Segundo a regra do octeto, os átomos tendem a adquirir oito elétrons na camada de valência.", "Configuração de gás nobre."),
    ("C", "A ligação entre sódio e cloro no NaCl é iônica.", "Metal + ametal."),
    ("E", "A fórmula do composto formado por Ca²⁺ e Cl⁻ é CaCl.", "CaCl2."),
    ("C", "A fórmula do óxido de alumínio, formado por Al³⁺ e O²⁻, é Al2O3.", "Cargas compensadas."),
    ("E", "Os compostos iônicos conduzem corrente elétrica no estado sólido.", "Só fundidos ou em solução."),
    ("C", "Na molécula de N2, há uma ligação covalente tripla.", "N≡N."),
    ("E", "A ligação covalente ocorre pela transferência definitiva de elétrons de um átomo para outro.", "Por compartilhamento."),
    ("C", "A condutividade elétrica dos metais é explicada pelos elétrons livres da ligação metálica.", "Mar de elétrons."),
    ("C", "O aço é uma liga metálica constituída principalmente de ferro e carbono.", "Fe + C."),
    ("C", "No H2SO4, o número de oxidação do enxofre é +6.", "2 + S − 8 = 0."),
    ("E", "No KMnO4, o número de oxidação do manganês é +4.", "É +7."),
    ("E", "Em peróxidos, como o H2O2, o oxigênio tem número de oxidação −2.", "Nos peróxidos, −1."),
    ("C", "A molécula de água tem geometria angular e é polar.", "Pares não ligantes."),
    ("E", "A molécula de CO2 é polar, pois suas ligações C=O são polares.", "Linear e simétrica: apolar."),
    ("C", "A molécula de metano (CH4) tem geometria tetraédrica.", "109,5°."),
    ("E", "A amônia (NH3) tem geometria trigonal plana.", "É piramidal."),
    ("C", "Entre moléculas de água, ocorrem ligações de hidrogênio.", "H ligado a O."),
    ("E", "As forças de dipolo induzido (London) são as interações intermoleculares mais intensas.", "São as mais fracas."),
    ("C", "A temperatura de ebulição relativamente alta da água deve-se às ligações de hidrogênio entre suas moléculas.", "Forças intensas."),
    ("E", "Durante a ebulição da água, rompem-se as ligações covalentes entre hidrogênio e oxigênio.", "Rompem-se as ligações de hidrogênio."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 1. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", SRC_A]
