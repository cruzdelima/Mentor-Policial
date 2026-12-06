# -- coding: utf-8 --
"""Química · Cinética e equilíbrio químico — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:cinetica-e-equilibrio-quimico"

MATERIAL = material(
    "qui-cinetica-02", "QUI", TOPIC, "aprofundado",
    "Cinética e equilíbrio químico", "Química · Transformações da matéria",
    "quimica_cinetica_equilibrio_aprofundado", "Quimica_Cinetica_Equilibrio_APROFUNDADO.pdf",
    "Química  ·  Transformações da matéria",
    ["Cinética e", "equilíbrio químico"],
    ["Velocidade das reações, teoria das colisões, energia de ativação, fatores e catalisadores, constante de equilíbrio,",
     "princípio de Le Chatelier, pH e pOH, hidrólise, soluções-tampão e produto de solubilidade, com 20 questões."],
    [("01", "Cinética", "velocidade, colisões e energia de ativação"),
     ("02", "Fatores", "temperatura, concentração, superfície e catalisador"),
     ("03", "Equilíbrio", "Kc, Kp e o que entra na constante"),
     ("04", "Le Chatelier", "concentração, pressão e temperatura"),
     ("05", "Equilíbrio iônico", "pH, pOH, hidrólise, tampão e Kps"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Cinética e equilíbrio químico — Química",
    "Base: físico-química do ensino médio (Feltre, vol. 2); a 25 °C, Kw = 10 elevado a −14.", 95)

THEORY = [
    exam("Como estudar este material",
         "Em cinética, a banca cobra os **fatores que aceleram** a reação (para o bombeiro: a **superfície de contato** explica por que serragem e pó queimam ou "
         "explodem mais facilmente) e o papel do **catalisador** (diminui a energia de ativação, **não** altera ΔH nem o equilíbrio). Em equilíbrio, **Le "
         "Chatelier** e o **pH**: pH 3 tem **100 vezes** mais H⁺ que pH 5."),

    h2("1. Cinética química"),
    bl("**Velocidade média**: variação da quantidade (concentração, massa, volume) de um participante por unidade de tempo: v = |Δ[ ]|/Δt.",
       "**Teoria das colisões**: para reagir, as partículas precisam **colidir** com **orientação adequada** e **energia suficiente** (colisões **efetivas**).",
       "**Energia de ativação (Ea)**: energia mínima para formar o **complexo ativado** (estado de transição). Quanto **menor** a Ea, **mais rápida** a reação.",
       "**Lei da velocidade**: v = k·[A]^a·[B]^b. Em reações **elementares** (uma só etapa), os expoentes são os **coeficientes**. Ex.: se v = k·[A]², dobrar "
       "[A] **quadruplica** a velocidade. Em reações com várias etapas, a **etapa lenta** determina a velocidade."),

    h2("2. Fatores que alteram a velocidade"),
    tb(["Fator", "Efeito", "Exemplo"], [0.22, 0.38, 0.4], [
        ("**Temperatura**", "**Aumenta** a velocidade (mais colisões e mais energéticas)", "Alimentos na geladeira duram mais"),
        ("**Concentração** (ou pressão, em gases)", "Mais partículas, **mais colisões**", "Fogo se intensifica em atmosfera rica em O2"),
        ("**Superfície de contato**", "Quanto mais **fragmentado**, **mais rápido**", "Graveto acende antes da tora; **explosão de poeira** (farinha, carvão, serragem)"),
        ("**Catalisador**", "Cria caminho com **menor Ea**; não é consumido", "Catalisador automotivo; enzimas"),
        ("**Inibidor**", "Retarda a reação", "Conservantes; agentes extintores que capturam radicais"),
    ]),
    trap("Pegadinha: o que o catalisador não faz",
         "O catalisador **não** altera o **ΔH**, **não** desloca o **equilíbrio** e **não** muda o rendimento: ele só faz o sistema chegar **mais depressa** ao "
         "mesmo equilíbrio, acelerando igualmente as reações direta e inversa."),

    h2("3. Equilíbrio químico"),
    bl("Em sistema **fechado**, uma reação reversível atinge o equilíbrio quando a **velocidade direta = velocidade inversa**. O equilíbrio é **dinâmico** (as "
       "reações continuam) e as concentrações ficam **constantes** (não necessariamente iguais).",
       "**Constante de equilíbrio**: para aA + bB ⇌ cC + dD, **Kc = [C]^c·[D]^d / [A]^a·[B]^b**. **Sólidos** e **líquidos puros** **não entram** na expressão. "
       "Para gases, usa-se também **Kp** (pressões parciais).",
       "**K grande** (≫ 1): equilíbrio favorece os **produtos**. **K pequeno** (≪ 1): favorece os **reagentes**. K só muda com a **temperatura**."),

    h2("4. Princípio de Le Chatelier"),
    p("Perturbado, o equilíbrio se **desloca** no sentido de **diminuir** a perturbação. Exemplo: **N2 + 3 H2 ⇌ 2 NH3**, ΔH < 0 (exotérmica no sentido direto)."),
    tb(["Perturbação", "Deslocamento", "No exemplo"], [0.32, 0.38, 0.3], [
        ("**Adicionar** reagente (ou retirar produto)", "Para os **produtos**", "Mais N2 → mais NH3"),
        ("**Aumentar a pressão**", "Para o lado com **menos mols de gás**", "4 mol → 2 mol: **direita**"),
        ("**Aumentar a temperatura**", "No sentido **endotérmico**", "Sentido inverso: **esquerda**"),
        ("**Catalisador**", "**Nenhum** deslocamento", "Só chega mais rápido"),
    ]),

    h2("5. Equilíbrio iônico: pH, hidrólise, tampão e Kps"),
    bl("**Autoionização da água**: Kw = [H⁺]·[OH⁻] = **1 × 10⁻¹⁴** a 25 °C.",
       "**pH = −log[H⁺]**; **pOH = −log[OH⁻]**; **pH + pOH = 14** (25 °C). **Neutro**: pH 7; **ácido**: pH < 7; **básico**: pH > 7.",
       "Ex.: [H⁺] = 10⁻³ mol/L → **pH 3**. Cada unidade de pH equivale a um fator **10**: uma solução de pH 3 é **100 vezes** mais ácida que uma de pH 5.",
       "**Hidrólise de sais**: sal de ácido **forte** + base **fraca** → solução **ácida** (NH4Cl); ácido **fraco** + base **forte** → **básica** (NaHCO3, "
       "CH3COONa); forte + forte → **neutra** (NaCl).",
       "**Solução-tampão**: ácido fraco + seu sal (ou base fraca + seu sal); **resiste** a variações de pH quando se adiciona pouco ácido ou base. O **sangue** "
       "é tamponado (H2CO3/HCO3⁻) em pH ≈ **7,4**.",
       "**Produto de solubilidade (Kps)**: para AgCl(s) ⇌ Ag⁺ + Cl⁻, **Kps = [Ag⁺]·[Cl⁻]**. Se o produto das concentrações **superar** o Kps, **precipita**. O "
       "**efeito do íon comum** (adicionar Cl⁻) **diminui** a solubilidade do AgCl."),

    h2("6. Como o Cebraspe cobra"),
    bl("Mais **temperatura**, **concentração** e **superfície**: reação mais rápida.",
       "Catalisador: **menor Ea**; sem efeito em ΔH e no equilíbrio.",
       "Sólidos e líquidos puros **fora** do Kc.",
       "Pressão ↑ → lado com **menos mols de gás**; T ↑ → sentido **endotérmico**.",
       "pH + pOH = **14**; cada unidade = fator **10**.",
       "Tampão **resiste** à variação de pH."),
]

QUIZ = quiz([
    ("C", "Segundo a teoria das colisões, para que haja reação, as partículas devem colidir com orientação adequada e energia suficiente.", "Colisões efetivas."),
    ("C", "Quanto menor a energia de ativação, maior a velocidade da reação.", "Mais colisões efetivas."),
    ("E", "O aumento da temperatura diminui a velocidade das reações químicas.", "Aumenta."),
    ("C", "A serragem queima mais rapidamente que um tronco de mesma massa por apresentar maior superfície de contato.", "Fragmentação."),
    ("C", "Explosões de poeira em silos estão relacionadas à grande superfície de contato das partículas.", "Pó combustível em suspensão."),
    ("E", "O catalisador é consumido durante a reação.", "É regenerado."),
    ("E", "O catalisador desloca o equilíbrio no sentido dos produtos.", "Não desloca o equilíbrio."),
    ("C", "Se v = k·[A]², dobrando-se [A], a velocidade quadruplica.", "2² = 4."),
    ("C", "No equilíbrio químico, as velocidades das reações direta e inversa são iguais.", "Equilíbrio dinâmico."),
    ("E", "No equilíbrio, as concentrações de reagentes e produtos são necessariamente iguais.", "São constantes, não iguais."),
    ("E", "Na expressão de Kc, incluem-se as concentrações dos sólidos puros.", "Sólidos e líquidos puros não entram."),
    ("C", "Um valor de K muito maior que 1 indica que o equilíbrio favorece os produtos.", "K ≫ 1."),
    ("C", "No equilíbrio N2 + 3 H2 ⇌ 2 NH3, o aumento da pressão desloca o equilíbrio para a direita.", "Menos mols de gás."),
    ("E", "No equilíbrio N2 + 3 H2 ⇌ 2 NH3 (ΔH < 0), o aumento da temperatura favorece a formação de NH3.", "Favorece o sentido endotérmico (inverso)."),
    ("C", "Uma solução com [H⁺] = 10⁻³ mol/L tem pH 3.", "−log."),
    ("E", "Uma solução de pH 9 é ácida.", "Básica."),
    ("C", "Uma solução de pH 3 tem concentração de H⁺ cem vezes maior que uma de pH 5.", "10²."),
    ("C", "A 25 °C, se o pH de uma solução é 4, seu pOH é 10.", "14 − 4."),
    ("E", "A solução aquosa de cloreto de amônio (NH4Cl) é básica.", "Ácida (ácido forte + base fraca)."),
    ("C", "Uma solução-tampão resiste a variações de pH quando se adicionam pequenas quantidades de ácido ou base.", "Ácido fraco + sal."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 2: Físico-Química. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", SRC_A]
