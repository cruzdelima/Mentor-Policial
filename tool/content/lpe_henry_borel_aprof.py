# -- coding: utf-8 --
"""Legislação Penal Especial · Lei Henry Borel (Lei 14.344/2022) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:lei-henry-borel-lei-14-344-2022"

MATERIAL = material(
    "lpe-henry-borel-02", "LPE", TOPIC, "aprofundado",
    "Lei Henry Borel (Lei 14.344/2022)", "Legislação Penal Especial · Violência contra criança e adolescente",
    "legislacao_penal_henry_borel_aprofundado", "Legislacao_Penal_Lei_Henry_Borel_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 14.344/2022",
    ["Lei", "Henry Borel"],
    ["Violência doméstica e familiar contra criança e adolescente, atuação policial, afastamento do agressor,",
     "medidas protetivas, crimes dos arts. 25 e 26 e alterações no CP, na Lei 8.072 e no ECA, com 20 questões."],
    [("01", "Conceito e alcance", "violência doméstica e familiar contra criança e adolescente"),
     ("02", "Atuação policial", "atendimento imediato e afastamento do agressor do lar"),
     ("03", "Medidas protetivas", "quem pede, prazo de 24 horas, medidas ao agressor e à vítima"),
     ("04", "Crimes", "descumprimento de medida (art. 25) e omissão de comunicação (art. 26)"),
     ("05", "Outras leis alteradas", "CP, hediondos, ECA (sem Lei 9.099) e LEP"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei Henry Borel (Lei 14.344/2022) — Legislação Penal Especial",
    "Base: Lei 14.344/2022 (com a Lei 14.826/2024); CP, arts. 111 e 121; Lei 8.072/1990; ECA, art. 226.", 80)

THEORY = [
    exam("Como estudar este material",
         "A Lei Henry Borel é a \"Maria da Penha\" da **criança e do adolescente**. A banca cobra **quem pode afastar o agressor do lar** (juiz, delegado ou "
         "policial, conforme a comarca), o prazo de **24 horas**, os **dois crimes** da lei, a vedação da **Lei 9.099/1995** e as mudanças no CP (homicídio "
         "contra **menor de 14** qualificado e hediondo)."),

    h2("1. Conceito e alcance"),
    bl("A lei cria mecanismos para **prevenir e enfrentar** a violência doméstica e familiar contra **criança e adolescente** (art. 1º).",
       "**Violência doméstica e familiar** é qualquer **ação ou omissão** que cause **morte, lesão, sofrimento físico, sexual, psicológico ou dano patrimonial**, no "
       "âmbito do **domicílio**, da **família** ou de **qualquer relação doméstica e familiar** em que o agressor conviva ou tenha convivido com a vítima, "
       "**independentemente de coabitação** (art. 2º).",
       "Essa violência constitui forma de **violação dos direitos humanos** (art. 3º).",
       "Aplicam-se subsidiariamente o **ECA**, a **Lei Maria da Penha** e a **Lei 13.431/2017** (escuta especializada e depoimento especial) (art. 33).",
       "O **dia 3 de maio** é o Dia Nacional de Combate à Violência Doméstica e Familiar contra a Criança e o Adolescente."),

    h2("2. Atuação policial e afastamento do agressor"),
    p("A autoridade policial que tomar conhecimento da violência deve **agir de imediato** (art. 11): encaminhar a vítima ao **SUS** e ao **IML**, comunicar o "
      "**Conselho Tutelar** e, se necessário, garantir **proteção policial** e transporte (art. 13)."),
    tb(["Quem afasta o agressor do lar (art. 14)", "Quando"], [0.4, 0.6], [
        ("**Autoridade judicial**", "Regra"),
        ("**Delegado de polícia**", "Quando o município **não for sede de comarca**"),
        ("**Policial**", "Quando o município **não for sede de comarca** e **não houver delegado** disponível no momento da denúncia"),
    ]),
    nt("O afastamento exige **risco atual ou iminente** à vida ou à integridade da vítima. Quando feito pelo delegado ou pelo policial, o **juiz** é comunicado em "
       "até **24 horas** e decide, em igual prazo, sobre a manutenção ou a revogação da medida (art. 14, § 2º). É a mesma lógica do art. 12-C da Maria da Penha."),

    h2("3. Medidas protetivas de urgência (arts. 15 a 21)"),
    bl("Recebido o pedido, o juiz tem **24 horas** para decidir e comunicar o **MP** (art. 15).",
       "Podem requerer as medidas: o **MP**, a **autoridade policial**, o **Conselho Tutelar** ou a pessoa que atue em favor da criança ou do adolescente; "
       "podem ser concedidas **de imediato**, independentemente de audiência das partes (art. 16).",
       "Cabe **prisão preventiva** do agressor em **qualquer fase** do inquérito ou da instrução, a requerimento do **MP** ou por **representação da "
       "autoridade policial** (art. 17).",
       "**Medidas que obrigam o agressor** (art. 20): suspensão da **posse ou do porte de arma**; **afastamento do lar**; proibição de **aproximação** e de "
       "**contato**; restrição ou suspensão de **visitas**; **alimentos** provisionais; comparecimento a programas de **reeducação**; acompanhamento "
       "**psicossocial**.",
       "**Medidas à vítima** (art. 21): proibição de contato com o agressor, inclusão em **programas de proteção**, matrícula em **escola** próxima, entre outras.",
       "**Dever de comunicar** (art. 23): **qualquer pessoa** que tenha conhecimento ou presencie a violência deve comunicar o fato imediatamente (Disque 100, "
       "Conselho Tutelar ou autoridade policial)."),

    h2("4. Crimes da Lei 14.344/2022"),
    tb(["Crime", "Pena e pontos-chave"], [0.3, 0.7], [
        ("**Descumprimento de medida protetiva** (art. 25)", "Descumprir decisão judicial que defere medida protetiva de urgência: **detenção de 3 meses a 2 anos**. "
         "No **flagrante**, **apenas o juiz** pode conceder **fiança**"),
        ("**Omissão de comunicação** (art. 26)", "Deixar de comunicar à autoridade pública a prática de violência, tratamento cruel ou degradante ou formas violentas "
         "de educação contra criança ou adolescente, ou o abandono de incapaz: **detenção de 6 meses a 3 anos**. Aumenta-se de **metade** se resulta **lesão "
         "grave** e **triplica-se** se resulta **morte**; aplica-se **em dobro** se o omitente for **ascendente**, parente consanguíneo até o 3º grau, "
         "responsável legal, tutor, guardião, **padrasto ou madrasta**"),
    ]),
    trap("Pegadinha: fiança no art. 25",
         "No descumprimento de medida protetiva, a autoridade policial **não** arbitra fiança: só o **juiz** pode concedê-la (art. 25, parágrafo único), como no "
         "art. 24-A da Maria da Penha."),

    h2("5. Alterações em outras leis"),
    tb(["Lei alterada", "Mudança"], [0.25, 0.75], [
        ("**Código Penal**", "Homicídio contra **menor de 14 anos** passa a ser **qualificado** (art. 121, § 2º, IX), com aumentos se a vítima tem deficiência ou se o "
         "autor é ascendente, padrasto, madrasta, tio, irmão ou tem autoridade sobre ela (§ 2º-B); a **prescrição** dos crimes contra a dignidade sexual ou "
         "com violência contra criança e adolescente corre a partir dos **18 anos** da vítima (art. 111, V)"),
        ("**Lei 8.072/1990**", "O homicídio qualificado contra menor de 14 anos é **hediondo**"),
        ("**ECA, art. 226**", "Nos crimes contra **criança e adolescente**, **não se aplica a Lei 9.099/1995**, **independentemente da pena**; na violência doméstica "
         "contra eles, são **vedadas** penas de **cesta básica**, prestação pecuniária e **multa isolada**"),
        ("**LEP, art. 152**", "O juiz pode determinar o comparecimento obrigatório do agressor a programas de **recuperação e reeducação**"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Violência no âmbito doméstico ou familiar, **independe de coabitação**.",
       "Afasta o agressor: **juiz**; sem comarca, **delegado**; sem comarca e sem delegado, **policial**; juiz comunicado em **24 h**.",
       "Juiz decide as medidas em **24 h**; MP, polícia e Conselho Tutelar podem pedir.",
       "Art. 25: descumprir medida, **3 meses a 2 anos**; fiança **só pelo juiz**.",
       "Art. 26: omitir a comunicação, **6 meses a 3 anos**; parente ou responsável: **dobro**.",
       "Crimes contra criança e adolescente: **sem Lei 9.099**."),
]

QUIZ = quiz([
    ("C", "A Lei 14.344/2022 considera violência doméstica e familiar contra a criança e o adolescente a ação ou omissão que lhes cause morte, lesão ou sofrimento físico, sexual ou psicológico, ou dano patrimonial.",
     "Art. 2º."),
    ("E", "A Lei Henry Borel só se aplica se o agressor residir com a vítima no momento do fato.", "Basta que conviva ou tenha convivido, independentemente de coabitação."),
    ("C", "Quando o município não for sede de comarca, o delegado de polícia pode afastar imediatamente o agressor do lar, havendo risco atual ou iminente à vida da vítima.",
     "Art. 14, II."),
    ("E", "O policial pode afastar o agressor do lar mesmo que o município seja sede de comarca e haja juiz disponível.",
     "Só quando não for sede de comarca e não houver delegado disponível (art. 14, III)."),
    ("C", "Afastado o agressor pelo delegado ou pelo policial, o juiz deve ser comunicado em até vinte e quatro horas.", "Art. 14, § 2º."),
    ("E", "Recebido o pedido de medida protetiva, o juiz tem quarenta e oito horas para decidir.", "Vinte e quatro horas (art. 15)."),
    ("C", "O Conselho Tutelar pode requerer medidas protetivas de urgência em favor da criança.", "Art. 16."),
    ("E", "As medidas protetivas da Lei Henry Borel só podem ser concedidas após a oitiva do agressor.", "Podem ser concedidas de imediato (art. 16)."),
    ("C", "A suspensão da posse ou da restrição do porte de armas é medida protetiva que obriga o agressor.", "Art. 20, I."),
    ("E", "Descumprir decisão judicial que defere medida protetiva da Lei Henry Borel não é crime, mas infração administrativa.", "É crime (art. 25)."),
    ("C", "No flagrante pelo descumprimento de medida protetiva da Lei Henry Borel, apenas a autoridade judicial pode conceder fiança.", "Art. 25, parágrafo único."),
    ("E", "O crime de descumprimento de medida protetiva da Lei Henry Borel é punido com reclusão de dois a cinco anos.", "Detenção de 3 meses a 2 anos (art. 25)."),
    ("C", "Deixar de comunicar à autoridade a violência contra criança ou adolescente é crime punido com detenção de seis meses a três anos.", "Art. 26."),
    ("E", "No crime de omissão de comunicação, a pena é reduzida se o omitente for padrasto da vítima.", "Aplica-se em dobro (art. 26, § 2º)."),
    ("C", "A pena do crime de omissão de comunicação é triplicada se da omissão resulta a morte da vítima.", "Art. 26, § 1º."),
    ("E", "Aos crimes praticados contra criança e adolescente aplica-se a Lei 9.099/1995 quando a pena máxima não supera dois anos.",
     "Não se aplica, independentemente da pena (ECA, art. 226, § 1º)."),
    ("C", "A Lei Henry Borel tornou qualificado o homicídio contra menor de catorze anos.", "CP, art. 121, § 2º, IX."),
    ("E", "O homicídio qualificado contra menor de catorze anos não é crime hediondo.", "É hediondo (Lei 8.072/1990, art. 1º, I)."),
    ("C", "Qualquer pessoa que tenha conhecimento de violência doméstica contra criança tem o dever de comunicá-la imediatamente.", "Art. 23."),
    ("E", "Nos casos de violência doméstica contra criança, admite-se a aplicação isolada de pena de multa.", "É vedada (ECA, art. 226, § 2º)."),
], 20)

SOURCES = ["Lei 14.344/2022 (com a Lei 14.826/2024); CP, arts. 111, V, e 121, § 2º, IX, e § 2º-B; Lei 8.072/1990, art. 1º; ECA, art. 226; LEP, art. 152.", SRC_A]
