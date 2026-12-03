# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra a Administração Militar — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-11"

MATERIAL = material(
    "dpm-administracao-02", "DPM", TOPIC, "aprofundado",
    "Crimes contra a Administração Militar", "Direito Penal Militar · Parte Especial",
    "penal_militar_administracao_aprofundado", "Penal_Militar_Administracao_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 298 a 339",
    ["Crimes contra a", "Administração Militar"],
    ["Desacato, desobediência, peculato, concussão, corrupção, falsidade e prevaricação,",
     "com 20 questões no estilo Cebraspe."],
    [("01", "Desacato", "a superior, a militar e a servidor; desobediência"),
     ("02", "Peculato", "apropriação, peculato-furto, culposo e reparação do dano"),
     ("03", "Concussão e corrupção", "exigir, solicitar, receber e oferecer vantagem"),
     ("04", "Falsidade", "documento público e particular, falsidade ideológica"),
     ("05", "Dever funcional", "prevaricação, condescendência, abandono e violência"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a Administração Militar — Direito Penal Militar",
    "Base: CPM, arts. 298 a 339, com a redação da Lei 14.688/2023.", 100)

THEORY = [
    exam("Como estudar este material",
         "Os tipos lembram os do CP comum, mas as **penas** e alguns **detalhes** mudam: o CPM tem **três desacatos**, o **peculato** tem pena de "
         "**3 a 15 anos**, a **reparação do dano** no peculato culposo extingue a punibilidade **antes da sentença irrecorrível**, e a falsidade só é "
         "crime militar quando **atenta contra a administração ou o serviço militar**."),

    h2("1. Desacato e desobediência"),
    tb(["Crime", "Regra", "Pena"], [0.24, 0.5, 0.26], [
        ("**Desacato a superior** (art. 298)", "Desacatar **superior**, ofendendo-lhe a dignidade ou o decoro, ou procurando **deprimir sua autoridade**; "
         "agravada se o superior é **oficial-general** ou **comandante** da unidade do agente", "Reclusão **até 4 anos**"),
        ("**Desacato a militar** (art. 299)", "Desacatar militar **no exercício de função** de natureza militar ou **em razão dela**", "Detenção de **6 meses a 2 "
         "anos**"),
        ("**Desacato a servidor** (art. 300)", "Desacatar **servidor público** no exercício da função ou em razão dela, em **lugar sujeito à administração "
         "militar**", "Detenção de **6 meses a 2 anos**"),
        ("**Desobediência** (art. 301)", "Desobedecer a **ordem legal** de autoridade militar", "Detenção **até 6 meses**"),
        ("**Ingresso clandestino** (art. 302)", "Penetrar em local sob administração militar por onde seja **defeso** ou não haja passagem regular, ou "
         "**iludir a vigilância** de sentinela ou vigia", "Detenção de **6 meses a 2 anos**"),
    ]),
    trap("Pegadinha: desobediência x recusa de obediência",
         "A **desobediência** (art. 301) é crime contra a **Administração Militar** e tem como sujeito ativo **qualquer pessoa**. A **recusa de obediência** "
         "(art. 163) é crime contra a **autoridade e a disciplina**: o militar se recusa a cumprir ordem do **superior** sobre assunto ou matéria de **serviço**."),

    h2("2. Peculato"),
    key("Peculato (art. 303)",
        "**Apropriar-se** de dinheiro, valor ou qualquer bem móvel, **público ou particular**, de que tem a **posse ou detenção em razão do cargo ou "
        "comissão**, ou **desviá-lo** em proveito próprio ou alheio: **reclusão de 3 a 15 anos**. A pena aumenta de **1/3** se o objeto vale mais de "
        "**20 vezes o salário mínimo**."),
    tb(["Modalidade", "Regra"], [0.3, 0.7], [
        ("**Peculato-furto** (§ 2º)", "Mesma pena para quem, **sem ter a posse**, subtrai ou concorre para a subtração, valendo-se da **facilidade** que lhe "
         "dá a qualidade de militar ou de servidor"),
        ("**Peculato culposo** (§ 3º)", "**Contribuir culposamente** para que outrem subtraia, desvie ou se aproprie: detenção de **3 meses a 1 ano**"),
        ("**Reparação do dano** (§ 4º)", "No **culposo**: reparado **antes da sentença irrecorrível**, **extingue a punibilidade**; depois, **reduz a pena à "
         "metade**"),
        ("**Mediante aproveitamento de erro** (art. 304)", "Apropriar-se de dinheiro ou utilidade que recebeu no exercício do cargo **por erro de outrem**: "
         "reclusão de **2 a 7 anos**"),
    ]),

    h2("3. Concussão e corrupção"),
    tb(["Crime", "Núcleo", "Pena"], [0.24, 0.5, 0.26], [
        ("**Concussão** (art. 305)", "**Exigir** vantagem indevida, direta ou indiretamente, ainda que fora da função ou antes de assumi-la, mas **em razão "
         "dela**", "Reclusão de **2 a 8 anos**"),
        ("**Corrupção passiva** (art. 308)", "**Solicitar ou receber** vantagem indevida, ou **aceitar promessa** dela; **+ 1/3** se, em consequência, o agente "
         "retarda, deixa de praticar ou pratica o ato com **infração de dever**", "Reclusão de **2 a 12 anos**"),
        ("**Corrupção passiva privilegiada** (§ 2º)", "Praticar, deixar de praticar ou retardar o ato **cedendo a pedido ou influência** de outrem", "Detenção de "
         "**3 meses a 1 ano**"),
        ("**Corrupção ativa** (art. 309)", "**Dar, oferecer ou prometer** vantagem indevida para a prática, omissão ou retardamento de ato funcional; **+ 1/3** "
         "se o ato é efetivamente retardado, omitido ou praticado com infração de dever", "Reclusão **até 8 anos**"),
        ("**Participação ilícita** (art. 310)", "Participar, de modo ostensivo ou simulado, de **contrato ou fornecimento** em que deva **informar ou "
         "fiscalizar**", "Reclusão de **2 a 4 anos**"),
    ]),
    nt("Na **concussão** o verbo é **exigir** (há intimidação). Na **corrupção passiva**, **solicitar, receber ou aceitar promessa**. Na **corrupção "
       "ativa**, o particular ou militar **dá, oferece ou promete**."),

    h2("4. Falsidade"),
    bl("**Falsificação de documento** (art. 311): falsificar, no todo ou em parte, documento **público ou particular**, ou alterar o verdadeiro, **desde que "
       "o fato atente contra a administração ou o serviço militar**. Pena: documento **público**, reclusão de **2 a 6 anos**; **particular**, reclusão **até "
       "5 anos**. Agrava-se se o agente é **oficial** ou exerce função em repartição militar.",
       "**Falsidade ideológica** (art. 312): **omitir** declaração que devia constar ou **inserir** declaração falsa, com o fim de prejudicar direito, criar "
       "obrigação ou alterar a verdade sobre fato juridicamente relevante, desde que atente contra a administração ou o serviço militar. Pena: público, "
       "reclusão **até 5 anos**; particular, reclusão **até 3 anos**.",
       "Sem a ofensa à **administração ou ao serviço militar**, a falsidade não é crime militar por este capítulo e será, em regra, crime **comum**."),

    h2("5. Dever funcional"),
    tb(["Crime", "Regra", "Pena"], [0.24, 0.5, 0.26], [
        ("**Prevaricação** (art. 319)", "Retardar ou deixar de praticar ato de ofício, ou praticá-lo contra lei, para **satisfazer interesse ou sentimento "
         "pessoal**", "Detenção de **6 meses a 2 anos**"),
        ("**Violação do dever com fim de lucro** (art. 320)", "Violar dever funcional em **negócio** de que foi incumbido pela administração militar, para "
         "obter **vantagem especulativa**", "Reclusão de **2 a 8 anos**"),
        ("**Condescendência criminosa** (art. 322)", "Deixar de **responsabilizar subordinado** que comete infração no exercício do cargo, ou, sem competência "
         "para isso, **não levar o fato** à autoridade competente", "Detenção **até 6 meses** (indulgência) ou **até 3 meses** (negligência)"),
        ("**Inobservância de lei ou regulamento** (art. 324)", "Deixar, no exercício da função, de observar lei, regulamento ou instrução, dando causa "
         "direta a **ato prejudicial** à administração militar", "Varia conforme **tolerância** ou **negligência**"),
        ("**Abandono de cargo** (art. 330)", "Abandonar cargo público em repartição ou estabelecimento militar; mais grave se há **prejuízo** ou se ocorre na "
         "**faixa de fronteira**", "Detenção **até 2 meses**"),
        ("**Violência arbitrária** (art. 333)", "Praticar violência, em repartição ou estabelecimento militar, **no exercício da função** ou a pretexto de "
         "exercê-la", "Detenção de **6 meses a 2 anos**, **além** da pena da violência"),
    ]),
    trap("Pegadinha: condescendência",
         "A **condescendência criminosa** pune o **superior** que deixa de responsabilizar o subordinado, por **indulgência** ou **negligência**. Não exige "
         "que o superior receba qualquer **vantagem**; se receber, pode haver **corrupção passiva**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Três desacatos**: a **superior** (reclusão até 4), a **militar** e a **servidor** (6 meses a 2 anos).",
       "**Peculato**: **3 a 15 anos**; **+ 1/3** acima de **20 salários mínimos**.",
       "**Peculato culposo**: reparação **antes da sentença irrecorrível** extingue; depois, **metade**.",
       "**Concussão** exige; **corrupção passiva** solicita, recebe ou aceita promessa.",
       "**Falsidade**: só é crime militar se atenta contra a **administração ou o serviço militar**.",
       "**Violência arbitrária**: pena própria **mais** a da violência."),
]

QUIZ = quiz([
    ("C", "O desacato a superior no CPM é punido com reclusão até quatro anos, se o fato não constitui crime mais grave.", "Art. 298."),
    ("E", "O CPM não prevê o desacato a servidor público civil.", "Prevê, se praticado em lugar sujeito à administração militar (art. 300)."),
    ("C", "A pena do desacato a superior é agravada se o superior é oficial-general ou comandante da unidade do agente.", "Art. 298, parágrafo único."),
    ("E", "A desobediência do art. 301 do CPM só pode ser praticada por militar.", "Qualquer pessoa pode desobedecer a ordem legal de autoridade militar."),
    ("C", "Burlar a vigilância de sentinela para entrar em local sob administração militar pode configurar ingresso clandestino.", "Art. 302."),
    ("E", "O peculato no CPM é punido com reclusão de dois a doze anos.", "Reclusão de 3 a 15 anos (art. 303)."),
    ("C", "A pena do peculato aumenta de um terço se o objeto vale mais de vinte vezes o salário mínimo.", "Art. 303, § 1º."),
    ("E", "No peculato-furto, o agente tem a posse do bem em razão do cargo.", "Não tem a posse; vale-se da facilidade que a condição lhe dá (art. 303, § 2º)."),
    ("C", "No peculato culposo, a reparação do dano antes da sentença irrecorrível extingue a punibilidade.", "Art. 303, § 4º."),
    ("E", "No peculato culposo, a reparação do dano após a sentença irrecorrível não produz qualquer efeito.", "Reduz a pena à metade."),
    ("C", "Apropriar-se de dinheiro recebido no exercício do cargo por erro de outrem configura crime específico no CPM.", "Art. 304."),
    ("E", "Na concussão, o núcleo do tipo é solicitar vantagem indevida.", "É exigir (art. 305)."),
    ("C", "A corrupção passiva no CPM é punida com reclusão de dois a doze anos.", "Art. 308."),
    ("E", "A corrupção passiva praticada cedendo a pedido de outrem tem a mesma pena da forma simples.", "É privilegiada: detenção de 3 meses a 1 ano (art. 308, § 2º)."),
    ("C", "Na corrupção ativa, a pena aumenta se, em razão da vantagem, o ato é retardado ou omitido.", "Art. 309, parágrafo único."),
    ("E", "Toda falsificação de documento praticada por militar é crime militar.", "Só se atenta contra a administração ou o serviço militar (art. 311)."),
    ("C", "Na falsificação de documento do CPM, a pena é maior se o documento é público.", "Público: 2 a 6 anos; particular: até 5 anos."),
    ("E", "A prevaricação exige que o agente receba vantagem indevida.", "Basta agir para satisfazer interesse ou sentimento pessoal (art. 319)."),
    ("C", "Na condescendência criminosa, a pena é menor quando a omissão decorre de negligência.", "Art. 322: até 3 meses por negligência."),
    ("E", "Na violência arbitrária, a pena do crime absorve a da violência praticada.", "Aplica-se também a pena correspondente à violência (art. 333)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 298 a 339, com a redação da Lei 14.688/2023.", SRC_A]
