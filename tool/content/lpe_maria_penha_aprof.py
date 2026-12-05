# -- coding: utf-8 --
"""Legislação Penal Especial · Lei Maria da Penha (Lei 11.340/2006) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-07"

MATERIAL = material(
    "lpe-maria-penha-02", "LPE", TOPIC, "aprofundado",
    "Violência doméstica: Lei Maria da Penha (Lei 11.340/2006)", "Legislação Penal Especial · Violência doméstica",
    "lpe_maria_da_penha_aprofundado", "LPE_Maria_da_Penha_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 11.340/2006",
    ["Lei Maria", "da Penha"],
    ["Conceito e formas de violência (com a violência vicária), atendimento policial, afastamento do lar, monitoração eletrônica,",
     "medidas protetivas, descumprimento e súmulas, atualizada pelas sete leis de 2026, com 20 questões no estilo Cebraspe."],
    [("01", "Âmbito de aplicação", "gênero, unidade doméstica, família e relação íntima de afeto"),
     ("02", "Formas de violência", "física, psicológica, sexual, patrimonial, moral e vicária"),
     ("03", "Atendimento policial", "arts. 10 a 12-D: afastamento e monitoração imediatos"),
     ("04", "Medidas protetivas", "arts. 18 a 24: concessão, espécies e vigência"),
     ("05", "Crime e regras penais", "art. 24-A, retratação, prazo de 12 meses, súmulas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 11.340/2006 (Violência doméstica e familiar contra a mulher) — Legislação Penal Especial",
    "Base: Lei 11.340/2006 (com as Leis 14.550/2023, 14.994/2024, 15.125/2025, 15.380, 15.383, 15.384, 15.411, 15.412, 15.438 e 15.455 de 2026); "
    "súmulas do STJ.", 140)

THEORY = [
    exam("Como estudar este material",
         "A Lei Maria da Penha mudou **sete vezes** só em 2026, e o policial é quem primeiro atende a ocorrência. A banca cobra: **quem** é protegido "
         "(qualquer mulher, sem exigir coabitação), **o que o policial pode fazer** sem o juiz (afastamento do lar e monitoração, nos municípios sem "
         "comarca), as **medidas protetivas** e o crime de **descumprimento** (reclusão de 2 a 5 anos, com fiança só pelo juiz)."),

    h2("1. Âmbito de aplicação (art. 5º)"),
    p("Configura violência doméstica e familiar contra a mulher qualquer ação ou omissão **baseada no gênero** que lhe cause morte, lesão, sofrimento "
      "físico, sexual ou psicológico e dano moral ou patrimonial:"),
    tb(["Âmbito", "Alcance"], [0.28, 0.72], [
        ("**Unidade doméstica** (I)", "Espaço de convívio permanente de pessoas, **com ou sem vínculo familiar**, inclusive as esporadicamente agregadas "
         "(por exemplo, a empregada doméstica)"),
        ("**Família** (II)", "Indivíduos que são ou se consideram aparentados, por laços naturais, afinidade ou vontade expressa"),
        ("**Relação íntima de afeto** (III)", "Em que o agressor conviva ou tenha convivido com a ofendida, **independentemente de coabitação** (namoro, "
         "ex-namoro). **Súmula 600 do STJ**: não se exige coabitação"),
    ]),
    bl("As relações pessoais independem de **orientação sexual** (parágrafo único): a lei protege a mulher agredida pela companheira.",
       "**Sujeito passivo**: a **mulher**, incluídas as **mulheres trans e travestis** (STJ e STF). O STF também estendeu a proteção a **casais "
       "homoafetivos masculinos** em situação de vulnerabilidade (2025).",
       "**Sujeito ativo**: homem **ou mulher** (mãe, irmã, companheira).",
       "A **motivação de gênero** é presumida nas relações domésticas, familiares e de afeto (Lei 14.550/2023): a aplicação da lei independe da "
       "causa ou da motivação dos atos de violência e da condição do ofensor ou da ofendida."),

    h2("2. Formas de violência (art. 7º)"),
    tb(["Forma", "Exemplos"], [0.2, 0.8], [
        ("**Física**", "Ofensa à integridade ou saúde corporal"),
        ("**Psicológica**", "Dano emocional, controle, humilhação, perseguição, isolamento, chantagem, violação da intimidade (crime do CP, art. 147-B)"),
        ("**Sexual**", "Constranger a presenciar, manter ou participar de relação sexual não desejada; impedir o uso de contraceptivo; forçar casamento, "
         "gravidez, aborto ou prostituição"),
        ("**Patrimonial**", "Retenção, subtração ou destruição de objetos, documentos, bens e recursos econômicos"),
        ("**Moral**", "Calúnia, difamação ou injúria"),
        ("**Vicária** (VI, Lei 15.384/2026)", "Violência contra **familiares, dependentes ou pessoas da rede de apoio** da mulher, com a finalidade de **atingi-la**. "
         "O homicídio com essa finalidade é o **vicaricídio** (CP, art. 121-B), crime **hediondo**"),
    ]),

    h2("3. Atendimento pela autoridade policial (arts. 10 a 12-D)"),
    bl("A autoridade que tomar conhecimento da violência adotará **de imediato** as providências cabíveis, inclusive diante de **iminência** da agressão e "
       "de **descumprimento** de medida protetiva (art. 10). O atendimento deve ser especializado, preferencialmente por **servidoras do sexo feminino** "
       "(art. 10-A), evitando a **revitimização**.",
       "**Art. 11**: garantir **proteção policial**; encaminhar ao **hospital** e ao IML; fornecer **transporte** para abrigo seguro; **acompanhar** a ofendida "
       "para retirar seus pertences; informar seus **direitos**. Havendo indícios de **trabalho em condição análoga à de escravo**, a autoridade deve comunicar "
       "os órgãos competentes (parágrafo único, Lei 15.455/2026).",
       "**Art. 12**: ouvir a ofendida e lavrar o **boletim**; tomar a **representação** a termo, se apresentada; colher provas; remeter, em **48 horas**, "
       "expediente apartado ao juiz com o **pedido de medidas protetivas**; requisitar **exame de corpo de delito**; ouvir agressor e testemunhas; juntar "
       "antecedentes; verificar se o agressor tem **registro ou porte de arma** e comunicar a instituição responsável.",
       "**Afastamento imediato do lar** (art. 12-C): havendo risco atual ou iminente à vida ou à integridade **física, psicológica, sexual, moral ou "
       "patrimonial** da mulher ou de seus dependentes (redação da Lei 15.411/2026), o agressor é afastado pelo **juiz**; pelo **delegado**, quando o "
       "município **não** for sede de comarca; ou pelo **policial**, quando o município não for sede de comarca e **não houver delegado** disponível. O juiz "
       "é comunicado em **24 horas** e decide, no mesmo prazo, sobre a manutenção, ciente o MP. Enquanto houver risco, **não** se concede liberdade "
       "provisória ao preso.",
       "**Monitoração eletrônica imediata** (art. 12-D, Lei 15.383/2026): havendo o mesmo risco, o agressor fica sujeito de imediato a **monitoração "
       "eletrônica**, determinada pelo juiz ou, onde o município não for sede de comarca, pelo **delegado**, que comunica o juiz em 24 horas."),

    h2("4. Medidas protetivas de urgência (arts. 18 a 24)"),
    bl("Requeridas pelo MP ou pela ofendida (inclusive por meio da polícia); o juiz decide em **48 horas** e pode concedê-las **de imediato**, "
       "independentemente de audiência e de manifestação do MP.",
       "Desde a Lei 14.550/2023, são concedidas em **cognição sumária**, a partir do **depoimento da ofendida** à autoridade policial ou de suas alegações "
       "escritas, e **independem** da tipificação penal da violência, do ajuizamento de ação, da existência de inquérito ou do **registro de boletim de "
       "ocorrência**. Vigoram **enquanto persistir o risco**.",
       "**Medidas que obrigam o agressor** (art. 22): suspensão da **posse** ou restrição do **porte** de armas; **afastamento do lar**; **proibição de "
       "aproximação** (com distância mínima), de **contato** e de frequentar lugares; restrição ou suspensão de **visitas** aos dependentes menores; "
       "**alimentos** provisionais; comparecimento a **programas de recuperação**; **acompanhamento psicossocial**; e **monitoração eletrônica** com "
       "dispositivo que **alerta a vítima** da aproximação (inciso VIII, Lei 15.383/2026, com prioridade quando houve descumprimento anterior ou risco "
       "iminente).",
       "As medidas protetivas de natureza **cível**, inclusive alimentos, constituem **título executivo judicial** de pleno direito, sem necessidade de ação "
       "principal (art. 22, § 10, Lei 15.412/2026).",
       "Há também medidas **à ofendida** (encaminhamento a programas de proteção, recondução ao lar, afastamento sem prejuízo de direitos) e **patrimoniais** "
       "(restituição de bens, proibição de venda, caução)."),

    h2("5. Crime de descumprimento e regras penais"),
    key("Art. 24-A",
        "Descumprir decisão judicial que defere medidas protetivas de urgência: **reclusão de 2 a 5 anos** e multa (Lei 14.994/2024). O crime existe "
        "**independentemente** da competência civil ou criminal do juiz que deferiu as medidas. Na prisão em flagrante, **apenas a autoridade judicial** "
        "pode conceder **fiança**. A pena aumenta de **1/3 até a metade** se o descumprimento envolver a violação de **zonas de exclusão** monitoradas ou a "
        "**remoção, violação ou alteração** do dispositivo de monitoração sem autorização judicial (§ 4º, Lei 15.383/2026)."),
    bl("**Retratação** (art. 16): nas ações condicionadas, só **perante o juiz**, em **audiência** designada para esse fim, **antes do recebimento** da "
       "denúncia, ouvido o MP. Desde a Lei 15.380/2026, a audiência só é designada se a **vítima manifestar expressamente** a vontade de se retratar, por "
       "escrito ou oralmente; não serve para “confirmar” a representação.",
       "**Prazo decadencial** de **12 meses** para queixa ou representação (art. 16-A, Lei 15.438/2026; CP, art. 103; CPP, art. 38, § 2º).",
       "**Art. 17**: é vedada a aplicação de pena de **cesta básica** ou outras de prestação pecuniária, bem como a substituição que implique o pagamento "
       "**isolado de multa**.",
       "**Art. 41**: aos crimes praticados com violência doméstica contra a mulher **não se aplica a Lei 9.099/1995** (sem transação penal e sem suspensão "
       "condicional do processo, Súmula 536 do STJ), ainda que se trate de contravenção, segundo o STJ.",
       "**Súmulas do STJ**: **542** (lesão corporal, ainda que leve, é de ação pública **incondicionada**); **588** (violência ou grave ameaça impede a "
       "substituição por restritivas de direitos); **589** (não se aplica o princípio da **insignificância**); **600** (dispensa coabitação).",
       "**Preventiva** (art. 20 da lei e CPP, art. 313, III): cabe para garantir as medidas protetivas, mas não pode ser decretada de ofício após o Pacote "
       "Anticrime.",
       "Competência: **Juizados de Violência Doméstica e Familiar contra a Mulher**, com competência **cível e criminal**; onde não houver, as varas criminais."),

    h2("6. Como o Cebraspe cobra"),
    bl("Coabitação desnecessária; protege mulher trans; agressor pode ser mulher.",
       "Afastamento pelo delegado ou policial só onde o município não for sede de comarca; juiz decide em 24 horas.",
       "Protetivas independem de boletim, inquérito ou tipificação; vigoram enquanto houver risco.",
       "Descumprimento: reclusão 2 a 5; fiança só pelo juiz; aumento por violar a tornozeleira.",
       "Sem Lei 9.099, sem insignificância, sem cesta básica; retratação só perante o juiz; prazo de 12 meses."),
]

QUIZ = quiz([
    ("C", "A configuração da violência doméstica em relação íntima de afeto independe de coabitação entre agressor e vítima.", "Súmula 600 do STJ."),
    ("E", "O sujeito ativo da violência doméstica prevista na Lei Maria da Penha deve ser, necessariamente, homem.", "Pode ser mulher."),
    ("C", "A Lei Maria da Penha aplica-se às mulheres trans, segundo a jurisprudência do STJ e do STF.", "Gênero."),
    ("E", "A violência vicária, recentemente incluída na lei, é a praticada exclusivamente contra a própria mulher em ambiente virtual.",
     "É contra familiares ou rede de apoio, para atingir a mulher."),
    ("C", "Nos municípios que não forem sede de comarca, o delegado pode afastar imediatamente o agressor do lar, comunicando o juiz em 24 horas.",
     "Art. 12-C, II."),
    ("E", "O policial pode afastar o agressor do lar mesmo em município sede de comarca, sempre que o juiz estiver ausente.",
     "Só onde não for sede de comarca e sem delegado disponível."),
    ("C", "A autoridade policial deve remeter ao juiz, em 48 horas, expediente apartado com o pedido de medidas protetivas da ofendida.", "Art. 12, III."),
    ("E", "As medidas protetivas de urgência dependem do prévio registro de boletim de ocorrência e da instauração de inquérito.",
     "Independem (Lei 14.550/2023)."),
    ("C", "As medidas protetivas vigoram enquanto persistir risco à integridade da ofendida ou de seus dependentes.", "Art. 19, § 6º."),
    ("E", "O juiz só pode conceder medidas protetivas após ouvir o Ministério Público.", "Pode concedê-las de imediato."),
    ("C", "A monitoração eletrônica do agressor, com dispositivo que alerta a vítima sobre sua aproximação, é medida protetiva prevista na lei.",
     "Art. 22, VIII."),
    ("E", "O descumprimento de medida protetiva é punido com detenção de 3 meses a 2 anos.", "Reclusão de 2 a 5 anos (Lei 14.994/2024)."),
    ("C", "Na prisão em flagrante pelo descumprimento de medida protetiva, somente a autoridade judicial pode conceder fiança.", "Art. 24-A, § 2º."),
    ("E", "A remoção da tornozeleira eletrônica sem autorização judicial não altera a pena do descumprimento de medida protetiva.",
     "Aumento de 1/3 até a metade (§ 4º)."),
    ("C", "Nos crimes de violência doméstica e familiar contra a mulher, não se aplicam a transação penal nem a suspensão condicional do processo.",
     "Súmula 536 do STJ."),
    ("E", "A lesão corporal leve praticada contra a mulher no âmbito doméstico depende de representação da ofendida.", "Súmula 542: incondicionada."),
    ("C", "É vedada a aplicação de pena de cesta básica nos casos de violência doméstica contra a mulher.", "Art. 17."),
    ("E", "A audiência de retratação da Lei Maria da Penha deve ser designada em todos os casos, para que a vítima confirme a representação.",
     "Só se a vítima manifestar a vontade de se retratar (Lei 15.380/2026)."),
    ("C", "O princípio da insignificância não se aplica aos crimes e contravenções praticados contra a mulher no âmbito das relações domésticas.",
     "Súmula 589 do STJ."),
    ("E", "As medidas protetivas de natureza cível dependem do ajuizamento de ação principal para serem executadas.",
     "São título executivo judicial (Lei 15.412/2026)."),
], 20)

SOURCES = ["Lei 11.340/2006, arts. 5º, 7º, 10 a 24-A, 41 (com as Leis 14.550/2023, 14.994/2024, 15.125/2025, 15.380/2026, 15.383/2026, 15.384/2026, "
           "15.411/2026, 15.412/2026, 15.438/2026 e 15.455/2026); Súmulas 536, 542, 588, 589 e 600 do STJ.", SRC_A]
