# -- coding: utf-8 --
"""Direito Processual Penal Militar · Processo ordinário — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:processo-ordinario-no-cppm"

MATERIAL = material(
    "dppm-ordinario-02", "DPPM", TOPIC, "aprofundado",
    "Processo ordinário", "Direito Processual Penal Militar · Processos em espécie",
    "processual_penal_militar_ordinario_aprofundado", "Processual_Penal_Militar_Processo_Ordinario_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 384 a 450",
    ["Processo ordinário", "no CPPM"],
    ["Instrução criminal, prazos, instalação do Conselho de Justiça, testemunhas, alegações escritas,",
     "sessão de julgamento, votação e sentença, com 20 questões no estilo Cebraspe."],
    [("01", "Instrução criminal", "preferência do réu preso e prazos de 50 e 90 dias"),
     ("02", "Início do processo", "recebimento da denúncia, Conselho, citação e interrogatório"),
     ("03", "Produção da prova", "testemunhas, diligências e alegações escritas"),
     ("04", "Sessão de julgamento", "sustentação oral, réplica, tréplica e votação"),
     ("05", "Sentença", "definição jurídica, absolvição, condenação e leitura"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Processo ordinário no CPPM — Direito Processual Penal Militar",
    "Base: CPPM, arts. 384 a 450; CF, art. 125, § 5º; STF, HC 127.900.", 100)

THEORY = [
    exam("Como estudar este material",
         "O processo ordinário é o **rito comum** do processo penal militar. A banca cobra os **prazos da instrução** (**50** dias com réu preso e **90** "
         "com réu solto), o **número de testemunhas**, as **alegações escritas em 8 dias**, os **tempos da sustentação oral** (3 horas e 1 hora), a **ordem "
         "de votação** e o poder do Conselho de **condenar** mesmo com o **MP pedindo a absolvição**."),

    h2("1. Instrução criminal (arts. 384 a 395)"),
    bl("Os processos de **réus presos** têm **preferência** sobre os demais (art. 384).",
       "A instrução deve terminar em **50 dias**, com o acusado **preso**, e em **90 dias**, com ele **solto**, contados do **recebimento da denúncia** "
       "(art. 390).",
       "Os atos da instrução são **públicos**, salvo quando o interesse da justiça, da disciplina ou da segurança recomendar o **segredo**."),
    nt("Na Justiça Militar estadual, onde o CPPM fala em **auditor** leia **juiz de direito do juízo militar**; e lembre que os crimes militares **contra "
       "civis** são julgados pelo juiz **singularmente** (CF, art. 125, § 5º). O rito descrito a seguir, com o Conselho, vale para os **demais** crimes."),

    h2("2. Início do processo"),
    tb(["Ato", "Regra"], [0.27, 0.73], [
        ("**Início** (art. 396)", "O processo ordinário **inicia-se com o recebimento da denúncia**"),
        ("**Pedido de arquivamento** (art. 397)", "Se o MP pedir o arquivamento e o juiz **discordar**, os autos vão ao **procurador-geral**"),
        ("**Instalação do Conselho** (art. 399)", "Recebida a denúncia, o juiz **sorteia ou convoca** o Conselho de Justiça (Especial ou Permanente), designa dia e hora "
         "para a instalação e manda **citar** o acusado"),
        ("**Qualificação e interrogatório** (art. 402)", "Pela letra do CPPM, logo na instalação. Pelo **STF** (HC 127.900), o interrogatório passou a ser o "
         "**último ato** da instrução"),
        ("**Exceções** (art. 407)", "Podem ser opostas em **48 horas** após o interrogatório"),
        ("**Revelia** (arts. 411 e 412)", "O acusado **preso** que se recusa a comparecer e o **solto** que, citado, não comparece sem justa causa são "
         "processados **à revelia**, sempre com defensor"),
    ]),
    key("Ponto-chave: Conselho Especial x Permanente",
        "**Especial**: julga **oficiais**, é formado **para cada processo** e dissolvido ao final. **Permanente**: julga **praças**, é sorteado para servir "
        "por **três meses**. Em ambos, **quatro juízes militares** + o juiz togado, que hoje **preside** o Conselho (CF, art. 125, § 5º, na esfera estadual)."),

    h2("3. Produção da prova"),
    tb(["Ato", "Regra"], [0.27, 0.73], [
        ("**Testemunhas de acusação**", "Até **6**, arroladas na **denúncia** (art. 77, *h*)"),
        ("**Testemunhas de defesa** (art. 417, § 2º)", "Até **3 por acusado**, além de testemunhas **referidas** e informantes, a critério do juiz"),
        ("**Notificação** (art. 421)", "Com antecedência mínima de **3 dias**"),
        ("**Ordem**", "Primeiro as testemunhas de **acusação**, depois as de **defesa**"),
        ("**Diligências** (art. 427)", "Encerrada a inquirição, as partes podem requerer diligências **necessárias**"),
        ("**Alegações escritas** (art. 428)", "Prazo **sucessivo de 8 dias** para acusação e defesa; com **mais de 5 acusados** e defensores diferentes, **12 dias**"),
    ]),

    h2("4. Sessão de julgamento (arts. 431 a 437)"),
    tb(["Fase", "Regra"], [0.27, 0.73], [
        ("**Abertura**", "Leitura das peças essenciais do processo"),
        ("**Sustentação oral** (art. 433)", "**3 horas** para a **acusação** e **3 horas** para a **defesa**"),
        ("**Réplica e tréplica**", "**1 hora** cada"),
        ("**Assistente**", "Fala depois do MP, com **metade** do tempo da acusação"),
        ("**Votação** (art. 435)", "Sessão **secreta**; vota **primeiro o juiz togado**, depois os **juízes militares por ordem inversa de hierarquia** "
         "(do mais moderno ao mais antigo) e, por último, o **presidente**"),
        ("**Decisão**", "Por **maioria de votos**"),
    ]),
    p("Pelo art. 437, o Conselho de Justiça **pode**:"),
    bl("Dar ao fato **definição jurídica diversa** da denúncia, **ainda que** tenha de aplicar **pena mais grave**, desde que essa definição tenha sido "
       "formulada pelo **MP nas alegações escritas** e a defesa tenha podido **responder**.",
       "Proferir **sentença condenatória** por fato articulado na denúncia, **mesmo que o MP tenha opinado pela absolvição**, e reconhecer **agravante "
       "objetiva**, ainda que não alegada."),
    trap("Pegadinha: MP pede absolvição, Conselho condena",
         "O pedido de absolvição do MP **não vincula** o Conselho de Justiça (art. 437, *b*). E a definição jurídica mais grave só é possível se o **MP** a "
         "tiver proposto nas alegações e a **defesa** tiver tido oportunidade de rebatê-la."),

    h2("5. Sentença (arts. 438 a 450)"),
    tb(["Tema", "Regra"], [0.25, 0.75], [
        ("**Conteúdo** (art. 438)", "Relatório, **fundamentação** (motivos de fato e de direito), indicação dos artigos de lei e **dispositivo**; é redigida pelo "
         "**juiz togado**, **ainda que vencido** (ele pode justificar seu voto)"),
        ("**Absolvição** (art. 439)", "Provada a **inexistência do fato** ou sem prova de que existiu; o fato **não é crime**; **não há prova** de que o acusado "
         "concorreu; há **excludente** de ilicitude ou de culpabilidade; prova **insuficiente** para condenar; **extinção da punibilidade**"),
        ("**Condenação** (art. 440)", "Menciona as **circunstâncias** apuradas, fixa a **pena** e as **penas acessórias** e as **medidas de segurança** cabíveis"),
        ("**Leitura** (art. 443)", "Não lida na sessão, é lida em audiência pública em até **8 dias**"),
        ("**Ciência ao MP**", "O escrivão dá ciência ao MP em **3 dias**"),
    ]),
    nt("Não se aplica a **Lei 9.099/1995** (transação, suspensão condicional do processo) à Justiça Militar (art. 90-A da própria Lei 9.099)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Réu **preso** tem **preferência**; instrução em **50 (preso)** e **90 (solto)** dias.",
       "Testemunhas: acusação **6**; defesa **3 por acusado**.",
       "Alegações escritas: **8 dias** sucessivos (**12** com mais de 5 acusados).",
       "Sustentação: **3 h** + **3 h**; réplica e tréplica de **1 h**; assistente: **metade**.",
       "Votação: togado **primeiro**, militares do **mais moderno** ao mais antigo, presidente **por último**.",
       "Conselho **pode condenar** com o MP pedindo absolvição.",
       "Sentença lida em até **8 dias**."),
]

QUIZ = quiz([
    ("C", "O processo ordinário inicia-se com o recebimento da denúncia.", "Art. 396."),
    ("E", "No processo penal militar, os processos de réus soltos têm preferência sobre os de réus presos.", "Os de réus presos têm preferência (art. 384)."),
    ("C", "Com o acusado preso, a instrução criminal deve terminar em cinquenta dias, contados do recebimento da denúncia.", "Art. 390."),
    ("E", "Com o acusado solto, o prazo da instrução criminal é de sessenta dias.", "É de 90 dias (art. 390)."),
    ("C", "Cada acusado pode indicar até três testemunhas de defesa.", "Art. 417, § 2º."),
    ("E", "O prazo para as alegações escritas é comum de cinco dias para acusação e defesa.", "É sucessivo, de 8 dias (art. 428)."),
    ("C", "Na sessão de julgamento, acusação e defesa dispõem de três horas cada para a sustentação oral.", "Art. 433, § 1º."),
    ("E", "A réplica e a tréplica têm duração de duas horas cada.", "Uma hora cada (art. 433, § 2º)."),
    ("C", "O assistente de acusação dispõe de metade do prazo concedido ao Ministério Público para a sustentação oral.", "Art. 433, § 3º."),
    ("E", "O Conselho de Justiça fica vinculado ao pedido de absolvição formulado pelo Ministério Público.",
     "Pode condenar mesmo com o parecer absolutório (art. 437, *b*)."),
    ("C", "Na votação, os juízes militares votam por ordem inversa de hierarquia.", "Art. 435."),
    ("E", "O Conselho de Justiça pode dar ao fato definição jurídica mais grave, mesmo que não proposta pelo MP nem submetida à defesa.",
     "Exige proposta do MP nas alegações escritas e oportunidade de resposta da defesa (art. 437, *a*)."),
    ("C", "A sentença não lida na sessão de julgamento deve ser lida em audiência pública em até oito dias.", "Art. 443."),
    ("E", "A falta de prova suficiente para a condenação não é fundamento de absolvição previsto no CPPM.", "É fundamento expresso (art. 439, *e*)."),
    ("C", "O Conselho Especial de Justiça julga os oficiais e é constituído para cada processo.", "Lei 8.457/1992, modelo das leis estaduais."),
    ("E", "O Conselho Permanente de Justiça julga oficiais e funciona por seis meses.", "Julga praças e funciona por três meses."),
    ("C", "Segundo o STF, o interrogatório do acusado no processo penal militar deve ser realizado ao final da instrução.", "HC 127.900."),
    ("E", "A suspensão condicional do processo prevista na Lei 9.099/1995 aplica-se aos crimes militares de menor potencial ofensivo.",
     "A Lei 9.099/1995 não se aplica à Justiça Militar (art. 90-A)."),
    ("C", "Na Justiça Militar estadual, o crime militar praticado contra civil é julgado singularmente pelo juiz de direito, e não pelo Conselho.",
     "CF, art. 125, § 5º."),
    ("E", "Com mais de cinco acusados e defensores diferentes, o prazo das alegações escritas é reduzido para seis dias.",
     "É ampliado para 12 dias (art. 428, § 1º)."),
], 20)

SOURCES = ["CPPM, arts. 77 e 384 a 450; CF, art. 125, § 5º; Lei 8.457/1992; Lei 9.099/1995, art. 90-A; STF, HC 127.900.", SRC_A]
