# -- coding: utf-8 --
"""Direito Penal Militar · Ação penal e extinção da punibilidade — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-07"

MATERIAL = material(
    "dpm-acao-extincao-02", "DPM", TOPIC, "aprofundado",
    "Ação penal e extinção da punibilidade no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_acao_extincao_aprofundado", "Penal_Militar_Acao_Extincao_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 121 a 135",
    ["Ação penal e extinção", "da punibilidade"],
    ["Ação penal pública, requisição, causas extintivas, prescrição (Lei 14.688/2023),",
     "deserção e reabilitação, com 20 questões no estilo Cebraspe."],
    [("01", "Ação penal", "ação pública, privada subsidiária e requisição"),
     ("02", "Extinção da punibilidade", "as causas do art. 123"),
     ("03", "Prescrição", "tabela, termo inicial, suspensão e interrupção"),
     ("04", "Regras especiais", "idade, insubmissão, deserção e penas acessórias"),
     ("05", "Reabilitação", "prazo, requisitos e efeitos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ação penal e extinção da punibilidade — Direito Penal Militar",
    "Base: CPM, arts. 121 a 135, com a redação da Lei 14.688/2023; Lei 9.099/1995, art. 90-A.", 90)

THEORY = [
    exam("Como estudar este material",
         "No CPM a ação penal é **pública**, promovida pelo **Ministério Público**; só alguns crimes contra a segurança externa dependem de "
         "**requisição**. A **prescrição** tem tabela própria, reescrita pela **Lei 14.688/2023** (máximo de **30 anos** para a pena de morte), e "
         "regras exclusivas: **insubmissão** (começa aos **30 anos** do insubmisso) e **deserção** (só se extingue aos **45 anos**, ou **60** para o "
         "**oficial**). A **Lei 9.099/1995 não se aplica** à Justiça Militar."),

    h2("1. Ação penal"),
    bl("A ação penal é **pública** e somente pode ser promovida por **denúncia do Ministério Público** (art. 121). Admite-se a **ação privada "
       "subsidiária** se a ação pública não for intentada no prazo legal (CF, art. 5º, LIX; redação da Lei 14.688/2023).",
       "O CPM **não** tem crimes de ação penal privada exclusiva nem de ação pública condicionada à **representação** do ofendido.",
       "**Requisição** (art. 122): nos crimes dos arts. **136 a 141** (contra a segurança externa), quando o agente for **militar**, a ação depende de "
       "**requisição** do **Comando da Força** a que estiver subordinado; no caso do art. 141, se o agente for **civil** e não houver coautor militar, "
       "a requisição é do **Ministério da Justiça**.",
       "**Lei 9.099/1995, art. 90-A**: as disposições dos Juizados Especiais **não se aplicam** no âmbito da **Justiça Militar** (sem transação penal "
       "nem suspensão condicional do processo). O STF considerou a regra **constitucional**."),

    h2("2. Extinção da punibilidade (art. 123)"),
    tb(["Causa", "Observação"], [0.4, 0.6], [
        ("**Morte do agente**", "Prova por certidão de óbito"),
        ("**Anistia, graça ou indulto**", "A anistia apaga os efeitos penais do fato; graça e indulto extinguem a pena"),
        ("**Retroatividade de lei** que não mais considera o fato criminoso", "**Abolitio criminis**"),
        ("**Prescrição**", "Arts. 124 a 133"),
        ("**Ressarcimento do dano no peculato culposo** (art. 303, § 4º)", "Se **antes** da sentença irrecorrível, extingue a punibilidade; se **depois**, reduz "
         "a pena **pela metade**"),
        ("**Perdão judicial**, nos casos previstos em lei", "Incluído pela Lei 14.688/2023 (ex.: homicídio e lesão culposos, arts. 206, § 3º, e 210, § 3º)"),
    ]),
    nt("A **reabilitação** deixou de figurar no rol (inciso V revogado pela Lei 14.688/2023). O CPM **não** prevê como causas extintivas a **renúncia**, o **perdão do ofendido**, a **perempção** ou a **decadência**, típicas da ação "
       "privada, que ele não adota."),

    h2("3. Prescrição"),
    bl("A prescrição pode ser da **pretensão punitiva** (antes do trânsito em julgado) ou da **pretensão executória** (art. 124).",
       "Antes da sentença, regula-se pelo **máximo da pena** privativa de liberdade **cominada** (art. 125)."),
    tb(["Pena máxima cominada", "Prazo prescricional (art. 125)"], [0.55, 0.45], [
        ("**Morte**", "**30 anos**"),
        ("Superior a **12 anos**", "**20 anos**"),
        ("Superior a **8** e até **12 anos**", "**16 anos**"),
        ("Superior a **4** e até **8 anos**", "**12 anos**"),
        ("Superior a **2** e até **4 anos**", "**8 anos**"),
        ("Igual a **1 ano** ou superior, até **2 anos**", "**4 anos**"),
        ("Inferior a **1 ano**", "**3 anos**"),
    ]),
    bl("Sobrevindo sentença condenatória **de que somente o réu tenha recorrido**, a prescrição passa a regular-se pela **pena imposta** (art. 125, "
       "§ 1º).",
       "**Termo inicial** (art. 125, § 2º): do dia em que o crime se **consumou**; na **tentativa**, do dia em que cessou a atividade; nos crimes "
       "**permanentes**, do dia em que cessou a **permanência**; nos crimes de **falsidade**, da data em que o fato se tornou **conhecido**.",
       "No **concurso de crimes** ou no crime **continuado**, a prescrição incide **isoladamente** sobre cada crime (art. 125, § 3º).",
       "**Suspensão** (§ 4º): enquanto não resolvida, em outro processo, **questão** de que dependa o reconhecimento do crime; enquanto o agente cumpre "
       "**pena no estrangeiro**.",
       "**Interrupção** (§ 5º): pela **instauração do processo**; pela **sentença ou acórdão condenatório** recorrível; pelo **início ou continuação** do "
       "cumprimento da pena; e pela **reincidência**. Interrompida, o prazo **recomeça** do dia da interrupção (art. 128), e a interrupção produz "
       "efeitos para **todos os autores** do crime.",
       "**Pretensão executória** (art. 126): regula-se pela **pena imposta** e verifica-se nos mesmos prazos do art. 125, **aumentados de um terço** se "
       "o condenado é **criminoso habitual ou por tendência**; começa a correr do **trânsito em julgado**.",
       "A prescrição deve ser **declarada de ofício** (art. 133)."),

    h2("4. Regras especiais"),
    tb(["Regra", "CPM"], [0.32, 0.68], [
        ("**Idade** (art. 129)", "Prazos **reduzidos à metade** se o agente era, ao tempo do crime, **menor de 21** ou **maior de 70 anos**"),
        ("**Penas acessórias** (art. 130)", "A execução é **imprescritível**"),
        ("**Insubmissão** (art. 131)", "A prescrição começa a correr do dia em que o insubmisso atinge **30 anos** de idade"),
        ("**Deserção** (art. 132)", "Embora decorrido o prazo prescricional, a punibilidade só se extingue quando o desertor atinge **45 anos** e, se **oficial**, "
         "**60 anos**"),
    ]),
    trap("Pegadinha: deserção",
         "A regra da deserção **não aumenta** o prazo da prescrição: ela fixa uma **idade mínima** para que a punibilidade se extinga. Se o prazo já correu "
         "mas o desertor ainda não tem 45 anos (praça) ou 60 (oficial), ele **ainda pode ser punido**."),

    h2("5. Reabilitação"),
    bl("Alcança **quaisquer penas** impostas por sentença definitiva (art. 134).",
       "Pode ser requerida decorridos **5 anos** do dia em que for **extinta**, de qualquer modo, a pena principal ou terminar a execução desta ou da "
       "medida de segurança, desde que o condenado: tenha tido **domicílio no país** no prazo; tenha dado **demonstração efetiva e constante de bom "
       "comportamento** público e privado; e tenha **ressarcido o dano** causado pelo crime ou demonstrado a impossibilidade, a renúncia da vítima ou a "
       "novação da dívida.",
       "Os prazos são **contados em dobro** no caso de **criminoso habitual ou por tendência**.",
       "Negada a reabilitação, só pode ser **renovado** o pedido após **2 anos**.",
       "A reabilitação é **revogada** se o reabilitado for condenado, por decisão definitiva, a pena privativa de liberdade.",
       "**Efeito** (art. 135): o **cancelamento** dos antecedentes criminais mediante averbação; o registro só pode ser comunicado a autoridade "
       "**policial, judiciária** ou ao **Ministério Público**, para instruir processo penal contra o reabilitado."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Ação**: pública, por **denúncia do MP**; privada só **subsidiária**; requisição nos arts. **136 a 141**.",
       "**Lei 9.099**: **não** se aplica à Justiça Militar.",
       "**Tabela**: morte **30**; >12 **20**; >8 **16**; >4 **12**; >2 **8**; 1 a 2 **4**; <1 **3**.",
       "**Metade**: menor de 21 ou maior de 70.",
       "**Insubmissão**: prescrição corre a partir dos **30 anos**; **deserção**: extinção só aos **45** (praça) ou **60** (oficial).",
       "**Reabilitação**: **5 anos**; renovação em **2 anos**; cancela antecedentes."),
]

QUIZ = quiz([
    ("C", "No CPM, a ação penal é pública e promovida por denúncia do Ministério Público.", "Art. 121."),
    ("E", "O CPM prevê crimes de ação penal pública condicionada à representação do ofendido.", "Não há; a ação é pública, salvo a requisição dos arts. 136 a 141."),
    ("C", "Nos crimes contra a segurança externa dos arts. 136 a 141, praticados por militar, a ação penal depende de requisição do Comando da Força.", "Art. 122."),
    ("E", "A transação penal da Lei 9.099/1995 é cabível na Justiça Militar para crimes de menor potencial ofensivo.", "Lei 9.099/1995, art. 90-A."),
    ("C", "O ressarcimento do dano no peculato culposo, antes da sentença irrecorrível, extingue a punibilidade.", "Arts. 123 e 303, § 4º."),
    ("E", "O perdão do ofendido é causa de extinção da punibilidade prevista no CPM.", "O CPM não prevê ação privada exclusiva nem perdão do ofendido."),
    ("C", "Na prescrição da pretensão punitiva do CPM, a pena de morte prescreve em trinta anos.", "Art. 125, I."),
    ("E", "No CPM, crime com pena máxima superior a quatro e até oito anos prescreve em oito anos.", "Prescreve em 12 anos (art. 125)."),
    ("C", "Crime com pena máxima inferior a um ano prescreve em três anos.", "Art. 125."),
    ("E", "Nos crimes permanentes, a prescrição começa a correr do dia em que se iniciou a permanência.", "Do dia em que cessou a permanência (art. 125, § 2º)."),
    ("C", "Nos crimes de falsidade, a prescrição corre da data em que o fato se tornou conhecido.", "Art. 125, § 2º."),
    ("E", "No concurso de crimes, a prescrição incide sobre a soma das penas.", "Incide isoladamente sobre cada crime (art. 125, § 3º)."),
    ("C", "A instauração do processo interrompe a prescrição.", "Art. 125, § 5º."),
    ("E", "Os prazos prescricionais são reduzidos de um terço se o agente era menor de 21 anos ao tempo do crime.", "São reduzidos à metade (art. 129)."),
    ("C", "A execução das penas acessórias é imprescritível.", "Art. 130."),
    ("E", "No crime de insubmissão, a prescrição começa a correr do dia em que o insubmisso completa vinte e um anos.", "Do dia em que completa 30 anos (art. 131)."),
    ("C", "No crime de deserção, embora decorrido o prazo prescricional, a punibilidade só se extingue quando o desertor praça atinge quarenta e cinco anos.", "Art. 132."),
    ("E", "O oficial desertor tem a punibilidade extinta aos quarenta e cinco anos.", "Aos 60 anos (art. 132)."),
    ("C", "A reabilitação pode ser requerida decorridos cinco anos da extinção ou do término da execução da pena.", "Art. 134."),
    ("E", "Negada a reabilitação, o pedido só pode ser renovado após cinco anos.", "Após 2 anos (art. 134)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 121 a 135, com a redação da Lei 14.688/2023; Lei 9.099/1995, art. 90-A.", SRC_A]
