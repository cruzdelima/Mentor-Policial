# -- coding: utf-8 --
"""Química · Reações químicas e estequiometria — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "QUI-04"

MATERIAL = material(
    "qui-reacoes-02", "QUI", TOPIC, "aprofundado",
    "Reações químicas e estequiometria", "Química · Transformações da matéria",
    "quimica_reacoes_aprofundado", "Quimica_Reacoes_Estequiometria_APROFUNDADO.pdf",
    "Química  ·  Transformações da matéria",
    ["Reações químicas e", "estequiometria"],
    ["Tipos de reação, balanceamento, leis ponderais, mol e massa molar, gases e volume molar, cálculo estequiométrico",
     "com limitante, pureza e rendimento, e termoquímica (entalpia, Hess e energia de ligação), com 20 questões."],
    [("01", "Reações químicas", "evidências e classificação"),
     ("02", "Balanceamento e leis ponderais", "Lavoisier e Proust"),
     ("03", "Mol, massa molar e gases", "6,02 × 10²³ e 22,4 L"),
     ("04", "Cálculo estequiométrico", "proporção, limitante, excesso, pureza e rendimento"),
     ("05", "Termoquímica", "exotérmica, endotérmica, Hess e energia de ligação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Reações químicas e estequiometria — Química",
    "Base: química geral do ensino médio; massas molares: H = 1, C = 12, O = 16, Ca = 40 g/mol; volume molar nas CNTP = 22,4 L.", 110)

THEORY = [
    exam("Como estudar este material",
         "O roteiro de qualquer cálculo estequiométrico é sempre o mesmo: (1) **balancear** a equação; (2) ler a **proporção em mol** dos coeficientes; (3) "
         "converter para **massa** (massa molar), **volume** (22,4 L nas CNTP) ou **número de partículas** (6,02 × 10²³); (4) corrigir por **pureza** e "
         "**rendimento**, se houver. Em termoquímica, lembre que **combustão é exotérmica (ΔH < 0)**."),

    h2("1. Reações químicas"),
    bl("**Evidências**: formação de **gás** (efervescência), de **precipitado** (sólido), mudança de **cor**, liberação ou absorção de **calor** e **luz**.",
       "Uma equação traz **reagentes → produtos**, com estados físicos (s, l, g, aq) e **coeficientes** que indicam a proporção em mol."),
    tb(["Tipo", "Esquema", "Exemplo"], [0.2, 0.25, 0.55], [
        ("**Síntese** (adição)", "A + B → AB", "CaO + H2O → Ca(OH)2"),
        ("**Análise** (decomposição)", "AB → A + B", "CaCO3 → CaO + CO2 (**pirólise**); 2 H2O2 → 2 H2O + O2; eletrólise; fotólise"),
        ("**Simples troca** (deslocamento)", "A + BC → AC + B", "Zn + 2 HCl → ZnCl2 + H2 (o metal **mais reativo** desloca o menos reativo)"),
        ("**Dupla troca**", "AB + CD → AD + CB", "NaCl + AgNO3 → AgCl (precipitado) + NaNO3. Ocorre se formar **precipitado, gás ou água**"),
        ("**Combustão**", "Combustível + O2", "CH4 + 2 O2 → CO2 + 2 H2O"),
    ]),

    h2("2. Balanceamento e leis ponderais"),
    bl("**Lei de Lavoisier** (conservação das massas): em sistema fechado, a massa total dos reagentes é **igual** à dos produtos. Por isso se **balanceia** a "
       "equação: o número de átomos de cada elemento é o mesmo nos dois lados.",
       "**Método das tentativas**: comece pelo elemento que aparece em menos substâncias (em geral, metais), depois ametais, por fim **H** e **O**. Ex.: "
       "C3H8 + **5** O2 → **3** CO2 + **4** H2O.",
       "**Lei de Proust** (proporções definidas): uma substância tem composição **fixa**; a água sempre tem 1 g de H para 8 g de O."),

    h2("3. Mol, massa molar e gases"),
    bl("**1 mol** = **6,02 × 10²³** entidades (constante de Avogadro).",
       "**Massa molar** (g/mol) = soma das massas atômicas. H2O = 2(1) + 16 = **18 g/mol**; CO2 = 12 + 32 = **44 g/mol**; CH4 = **16 g/mol**; CaCO3 = **100 g/mol**.",
       "**Número de mols**: n = m/M. Ex.: 88 g de CO2 = 88/44 = **2 mol**.",
       "**Volume molar**: nas **CNTP** (0 °C e 1 atm), 1 mol de qualquer gás ideal ocupa **22,4 L** (Avogadro: volumes iguais de gases, nas mesmas condições, têm "
       "o mesmo número de moléculas). Fora das CNTP, use PV = nRT."),

    h2("4. Cálculo estequiométrico"),
    key("Exemplo-base: combustão do metano",
        "CH4 + 2 O2 → CO2 + 2 H2O. Proporção: **1 mol** CH4 : **2 mol** O2 : **1 mol** CO2 : **2 mol** H2O. Em massa: **16 g** de CH4 produzem **44 g** de CO2 e "
        "**36 g** de água. Logo, 32 g de CH4 produzem **88 g** de CO2; e 16 g de CH4 liberam **22,4 L** de CO2 nas CNTP."),
    bl("**Reagente limitante**: o que **acaba primeiro** e determina a quantidade de produto; o outro está em **excesso**. Ex.: 2 H2 + O2 → 2 H2O com 4 g de H2 "
       "(2 mol) e 16 g de O2 (0,5 mol): o O2 é o **limitante** (seriam necessários 1 mol). Formam-se **1 mol (18 g)** de água e sobram **2 g de H2**.",
       "**Pureza**: só a parte pura reage. Ex.: 200 g de calcário com **80%** de CaCO3 → 160 g (1,6 mol) de CaCO3 → CaCO3 → CaO + CO2 → **1,6 mol (70,4 g)** de CO2.",
       "**Rendimento**: produto real ÷ produto teórico. Ex.: 100 g de CaCO3 dariam 56 g de CaO; com rendimento de **75%**, obtêm-se **42 g**."),

    h2("5. Termoquímica"),
    bl("**Exotérmica**: **libera** calor; **ΔH < 0** (combustões, neutralização, respiração, CaO + água). **Endotérmica**: **absorve** calor; **ΔH > 0** "
       "(fotossíntese, decomposição do CaCO3, fusão e vaporização).",
       "**Entalpia-padrão de formação**: a de **substâncias simples** no estado mais estável (O2 gasoso, C grafite) vale **zero**. ΔH da reação = ΣHf(produtos) − "
       "ΣHf(reagentes).",
       "**Entalpia de combustão**: calor liberado na queima de 1 mol do combustível. Ex.: metano ≈ −890 kJ/mol.",
       "**Lei de Hess**: o ΔH depende só dos estados **inicial e final**, não do caminho; somam-se equações (invertendo a equação, inverte-se o sinal de ΔH; "
       "multiplicando, multiplica-se ΔH). Ex.: C + O2 → CO2 (−394 kJ) e CO + ½ O2 → CO2 (−283 kJ) → C + ½ O2 → CO: ΔH = −394 + 283 = **−111 kJ**.",
       "**Energia de ligação**: **quebrar** ligações **absorve** energia; **formar** ligações **libera**. ΔH = Σ(ligações rompidas) − Σ(ligações formadas). Ex.: "
       "H2 + Cl2 → 2 HCl, com H–H = 436, Cl–Cl = 243 e H–Cl = 432 kJ/mol → ΔH = 679 − 864 = **−185 kJ**."),
    trap("Pegadinha: sinal do ΔH",
         "Reação que **libera** calor tem ΔH **negativo** (o sistema perde energia). Não confunda com “energia positiva liberada”. E o **catalisador** **não** "
         "altera o ΔH, só a velocidade."),

    h2("6. Como o Cebraspe cobra"),
    bl("Balanceie **antes** de qualquer cálculo.",
       "n = m/M; 1 mol de gás = **22,4 L** nas CNTP.",
       "16 g de CH4 → **44 g** de CO2.",
       "Limitante: o que **acaba primeiro**.",
       "Pureza e rendimento: **multiplique** pela porcentagem.",
       "Exotérmica: ΔH **< 0**; Hess: soma de etapas."),
]

QUIZ = quiz([
    ("C", "A formação de precipitado, a liberação de gás e a mudança de cor são evidências de reação química.", "Evidências."),
    ("C", "A reação CaCO3 → CaO + CO2 é uma reação de decomposição.", "Análise (pirólise)."),
    ("E", "A reação Zn + 2 HCl → ZnCl2 + H2 é uma reação de dupla troca.", "Simples troca."),
    ("C", "A reação NaCl + AgNO3 → AgCl + NaNO3 ocorre porque forma um precipitado.", "AgCl insolúvel."),
    ("C", "Balanceada, a combustão do propano é C3H8 + 5 O2 → 3 CO2 + 4 H2O.", "Átomos conservados."),
    ("E", "Pela lei de Lavoisier, a massa dos produtos de uma reação em sistema fechado é sempre menor que a dos reagentes.", "É igual."),
    ("C", "A massa molar da água é 18 g/mol.", "2 + 16."),
    ("C", "88 g de CO2 correspondem a 2 mol.", "88/44."),
    ("E", "Nas CNTP, 2 mol de um gás ideal ocupam 22,4 L.", "Ocupam 44,8 L."),
    ("C", "Na combustão completa do metano, 16 g de CH4 produzem 44 g de CO2.", "1 : 1 em mol."),
    ("E", "Na combustão completa de 32 g de metano, formam-se 44 g de CO2.", "Formam-se 88 g."),
    ("C", "Reagindo 4 g de H2 com 16 g de O2 para formar água, o O2 é o reagente limitante.", "0,5 mol de O2 para 2 mol de H2."),
    ("E", "Reagindo 4 g de H2 com 16 g de O2, formam-se 36 g de água.", "Formam-se 18 g."),
    ("C", "A decomposição de 200 g de calcário com 80% de pureza em CaCO3 produz 1,6 mol de CO2.", "160 g = 1,6 mol."),
    ("C", "Se 100 g de CaCO3 produzem teoricamente 56 g de CaO, com rendimento de 75% obtêm-se 42 g.", "56 · 0,75."),
    ("C", "As reações de combustão são exotérmicas e têm ΔH negativo.", "Liberam calor."),
    ("E", "A fotossíntese é um processo exotérmico.", "Endotérmico."),
    ("E", "A entalpia-padrão de formação do gás oxigênio (O2) é diferente de zero.", "Substância simples estável: zero."),
    ("C", "Pela lei de Hess, ao inverter uma equação termoquímica, inverte-se o sinal do ΔH.", "Propriedade."),
    ("E", "A quebra de ligações químicas libera energia.", "Absorve; a formação libera."),
], 20)

SOURCES = ["FELTRE, R. Química, vols. 1 e 2. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", SRC_A]
