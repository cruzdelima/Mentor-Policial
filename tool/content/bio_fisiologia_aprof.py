# -- coding: utf-8 --
"""Biologia · Fisiologia humana — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "BIO-06"

MATERIAL = material(
    "bio-fisiologia-02", "BIO", TOPIC, "aprofundado",
    "Fisiologia humana", "Biologia · Corpo humano",
    "biologia_fisiologia_aprofundado", "Biologia_Fisiologia_Humana_APROFUNDADO.pdf",
    "Biologia  ·  Corpo humano",
    ["Fisiologia humana"],
    ["Sistemas digestório, respiratório, circulatório, imunológico, excretor, nervoso, endócrino, locomotor e reprodutor,",
     "com noções de embriologia e as relações com o atendimento pré-hospitalar, e 20 questões no estilo Cebraspe."],
    [("01", "Digestão", "enzimas, órgãos e absorção"),
     ("02", "Respiração e circulação", "trocas gasosas, coração, vasos e pressão"),
     ("03", "Defesa e excreção", "imunidade, vacina x soro, rins e néfron"),
     ("04", "Nervoso e endócrino", "SNC, SNP, reflexos e hormônios"),
     ("05", "Locomoção e reprodução", "ossos, músculos, gametogênese e embriologia"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Fisiologia humana — Biologia",
    "Base: biologia do ensino médio (Amabis e Martho; Lopes e Rosso); Guyton, Fisiologia (consulta).", 120)

THEORY = [
    exam("Como estudar este material",
         "É o maior assunto de Biologia. Priorize as **associações** que a banca troca: onde começa a digestão de cada nutriente, o caminho do sangue (**artérias "
         "saem** do coração; **veias chegam**), **vacina** (imunidade ativa) x **soro** (passiva), **insulina** x **glucagon**, **simpático** x **parassimpático**. "
         "Muitos conceitos aparecem no atendimento pré-hospitalar do bombeiro."),

    h2("1. Sistema digestório"),
    tb(["Local", "Secreção / enzima", "Ação"], [0.2, 0.35, 0.45], [
        ("**Boca**", "Saliva: **amilase** (ptialina)", "Inicia a digestão do **amido**"),
        ("**Estômago**", "Suco gástrico: **HCl** e **pepsina**", "Inicia a digestão das **proteínas** (pH ácido, ≈ 2)"),
        ("**Duodeno**", "**Bile** (do fígado, guardada na vesícula) e suco **pancreático** (amilase, tripsina, **lipase**)", "Bile **emulsiona** gorduras (não é enzima); "
         "digestão de amido, proteínas e lipídios"),
        ("**Intestino delgado**", "Suco entérico", "Termina a digestão e **absorve** os nutrientes (vilosidades)"),
        ("**Intestino grosso**", "—", "Absorve **água** e sais; forma as fezes; flora bacteriana (vitamina K)"),
    ]),
    bl("O **fígado** produz a bile, armazena **glicogênio**, desintoxica o sangue e produz proteínas do plasma.",
       "**Movimentos peristálticos** (músculo liso) empurram o alimento pelo tubo digestório."),

    h2("2. Sistema respiratório"),
    bl("Caminho do ar: fossas nasais → faringe → laringe (com a **epiglote**, que fecha a passagem durante a deglutição) → traqueia → brônquios → bronquíolos → "
       "**alvéolos**, onde ocorre a **hematose** (troca de gases por **difusão**: O2 entra no sangue e CO2 sai).",
       "**Inspiração**: o **diafragma** **contrai** e desce, o volume torácico aumenta e a pressão diminui: o ar entra. **Expiração**: o diafragma relaxa.",
       "O controle é feito pelo **bulbo**, que responde principalmente ao aumento de **CO2** (e da acidez) no sangue.",
       "O **monóxido de carbono** liga-se à hemoglobina (carboxiemoglobina) e impede o transporte de O2: na fumaça de incêndio, é a principal causa de morte."),

    h2("3. Sistema circulatório"),
    bl("Coração com **4 cavidades** (2 átrios e 2 ventrículos), sem mistura de sangue arterial e venoso. Circulação **dupla e fechada**.",
       "**Pequena circulação** (pulmonar): ventrículo **direito** → artéria pulmonar (sangue **pobre** em O2) → pulmões → veias pulmonares (sangue **rico** em O2) → "
       "átrio **esquerdo**.",
       "**Grande circulação** (sistêmica): ventrículo **esquerdo** (parede mais espessa) → **aorta** → corpo → veias cavas → átrio **direito**.",
       "**Artérias** levam sangue **do coração** para o corpo (paredes grossas, pulsam, maior pressão); **veias** trazem sangue **ao coração** (têm **válvulas**); "
       "**capilares** fazem as trocas com os tecidos.",
       "**Pressão arterial**: sistólica (contração) e diastólica (relaxamento); cerca de 120 × 80 mmHg em adultos.",
       "Hemorragia **arterial**: sangue vermelho vivo, em **jatos**; **venosa**: vermelho-escuro, fluxo **contínuo**."),
    trap("Pegadinha: artéria pulmonar",
         "A **artéria pulmonar** transporta sangue **venoso** (pobre em O2), e as **veias pulmonares** transportam sangue **arterial**. O que define artéria e veia é "
         "o **sentido** (sai ou chega ao coração), não o teor de oxigênio."),

    h2("4. Defesa e excreção"),
    bl("**Imunidade inata**: barreiras (pele, mucosas), fagócitos, inflamação, febre. **Adaptativa**: **linfócitos B** (produzem **anticorpos**) e **linfócitos "
       "T** (os T auxiliares, CD4, são o alvo do **HIV**); gera **memória**.",
       "**Vacina**: contém antígenos (agente atenuado, inativado ou partes dele); estimula o organismo a produzir anticorpos e memória: imunização **ativa**, "
       "**preventiva** e **duradoura**.",
       "**Soro**: contém **anticorpos prontos** (produzidos em outro animal): imunização **passiva**, **imediata** e **temporária**; usado no **tratamento** (soro "
       "antiofídico, antitetânico, antirrábico).",
       "**Excreção**: os **rins** filtram o sangue nos **néfrons** (glomérulo → filtração; túbulos → reabsorção de água, glicose e sais; secreção) e eliminam a "
       "**ureia** na urina. O **ADH** (antidiurético) aumenta a reabsorção de água."),

    h2("5. Sistemas nervoso e endócrino"),
    bl("**Sistema nervoso central (SNC)**: **encéfalo** (cérebro: pensamento e movimentos voluntários; **cerebelo**: equilíbrio e coordenação; **bulbo**: "
       "respiração e batimentos) e **medula espinhal**. **Periférico (SNP)**: nervos e gânglios.",
       "**Ato reflexo**: resposta rápida e involuntária coordenada pela **medula**, sem passar pelo cérebro (retirar a mão de algo quente; reflexo patelar).",
       "**Autônomo**: **simpático** (situações de luta ou fuga: acelera o coração, dilata pupilas e brônquios; noradrenalina) e **parassimpático** (repouso: "
       "desacelera o coração, estimula a digestão; acetilcolina)."),
    tb(["Glândula", "Hormônio", "Efeito"], [0.22, 0.3, 0.48], [
        ("**Hipófise**", "GH, TSH, ACTH, FSH, LH, ADH, ocitocina", "“Glândula mestra”: controla outras glândulas; crescimento; parto e leite"),
        ("**Tireoide**", "**T3 e T4** (com **iodo**)", "Metabolismo; falta de iodo → **bócio**"),
        ("**Pâncreas**", "**Insulina** e **glucagon**", "Insulina **baixa** a glicemia; glucagon **eleva**. Diabetes: falta ou resistência à insulina"),
        ("**Suprarrenais**", "**Adrenalina**, cortisol", "Resposta ao estresse e ao perigo"),
        ("**Gônadas**", "Testosterona; estrógeno e progesterona", "Caracteres sexuais; ciclo menstrual e gestação"),
    ]),

    h2("6. Locomoção, reprodução e embriologia"),
    bl("**Esqueleto**: sustentação, proteção (crânio, costelas), movimento, reserva de cálcio e produção de células do sangue. Adulto: **206 ossos**.",
       "Músculos esqueléticos movem os ossos por meio dos **tendões**; ossos unem-se pelas **articulações** e **ligamentos**.",
       "**Gametogênese**: espermatogênese (testículos; espermatozoides produzidos continuamente) e ovulogênese (ovários). **Fecundação** normalmente na **tuba "
       "uterina**; o embrião se implanta no **útero** (nidação).",
       "**Embriologia**: zigoto → clivagens → **mórula** → **blástula** (blastocisto) → **gástrula**, com três **folhetos germinativos**: **ectoderme** (pele e "
       "**sistema nervoso**), **mesoderme** (músculos, ossos, sangue, coração, rins) e **endoderme** (revestimento do tubo digestório e respiratório).",
       "**Anexos embrionários** em humanos: âmnio (bolsa d’água, proteção), cório, saco vitelino, alantoide e **placenta** (trocas entre mãe e feto)."),

    h2("7. Como o Cebraspe cobra"),
    bl("Amido: boca; proteína: **estômago**; gordura: **duodeno** (bile emulsiona); absorção: **delgado**.",
       "Hematose nos **alvéolos**; bulbo controla a respiração pelo **CO2**.",
       "Artéria **sai** do coração; veia **chega**; artéria pulmonar leva sangue **venoso**.",
       "Vacina: **ativa** e preventiva; soro: **passiva** e imediata.",
       "Reflexo: **medula**; simpático acelera; parassimpático relaxa.",
       "Insulina **baixa** a glicose; ectoderme forma o **sistema nervoso**."),
]

QUIZ = quiz([
    ("C", "A digestão do amido inicia-se na boca, pela ação da amilase salivar.", "Ptialina."),
    ("E", "A bile é uma enzima que digere as gorduras.", "Emulsiona; não é enzima."),
    ("C", "A pepsina atua no estômago, em meio ácido, iniciando a digestão das proteínas.", "Suco gástrico."),
    ("C", "A maior parte da absorção de nutrientes ocorre no intestino delgado.", "Vilosidades."),
    ("E", "O intestino grosso é o principal local de digestão das proteínas.", "Absorve água e sais."),
    ("C", "A hematose ocorre nos alvéolos pulmonares, por difusão.", "Trocas gasosas."),
    ("E", "Na inspiração, o diafragma relaxa e sobe.", "Contrai e desce."),
    ("C", "O aumento da concentração de CO2 no sangue estimula o bulbo a aumentar a frequência respiratória.", "Controle respiratório."),
    ("C", "A artéria pulmonar transporta sangue pobre em oxigênio do coração aos pulmões.", "Sangue venoso."),
    ("E", "As veias levam o sangue do coração para os tecidos.", "Trazem ao coração."),
    ("C", "A hemorragia arterial caracteriza-se por sangue vermelho vivo, em jatos.", "Pressão alta."),
    ("C", "A vacina induz imunização ativa, com produção de anticorpos e células de memória.", "Preventiva."),
    ("E", "O soro antiofídico confere imunidade ativa e duradoura.", "Passiva e temporária."),
    ("C", "O HIV ataca principalmente os linfócitos T auxiliares (CD4).", "Imunodeficiência."),
    ("E", "O néfron é a unidade funcional do fígado.", "Do rim."),
    ("C", "O ato reflexo pode ser coordenado pela medula espinhal, sem participação consciente do cérebro.", "Arco reflexo."),
    ("E", "O sistema nervoso parassimpático prepara o organismo para situações de luta ou fuga.", "Isso é o simpático."),
    ("C", "A insulina reduz a concentração de glicose no sangue.", "Glucagon eleva."),
    ("E", "A falta de iodo na alimentação provoca diabetes.", "Provoca bócio."),
    ("C", "O sistema nervoso origina-se da ectoderme.", "Folheto externo."),
], 20)

SOURCES = ["AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", "LOPES, S.; ROSSO, S. Bio. Saraiva.", "GUYTON, A. C.; HALL, J. E. Tratado de Fisiologia Médica.", SRC_A]
