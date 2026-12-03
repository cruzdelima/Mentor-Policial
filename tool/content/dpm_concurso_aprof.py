# -- coding: utf-8 --
"""Direito Penal Militar · Concurso de agentes — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-04"

MATERIAL = material(
    "dpm-concurso-02", "DPM", TOPIC, "aprofundado",
    "Concurso de agentes no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_concurso_agentes_aprofundado", "Penal_Militar_Concurso_Agentes_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 53 e 54",
    ["Concurso de agentes", "no CPM"],
    ["Coautoria, culpabilidade individual, comunicabilidade, agravação, cabeças e crimes",
     "de autoria coletiva necessária, com 20 questões no estilo Cebraspe."],
    [("01", "Regra geral", "teoria monista e culpabilidade de cada concorrente"),
     ("02", "Comunicabilidade", "condições pessoais e elementares do crime"),
     ("03", "Agravação e atenuação", "quem organiza, coage, instiga, paga e quem participa pouco"),
     ("04", "Cabeças", "autoria coletiva necessária e a regra dos oficiais"),
     ("05", "Ajuste e conspiração", "impunibilidade do ajuste e as exceções do CPM"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Concurso de agentes — Direito Penal Militar",
    "Base: CPM, arts. 53 e 54, com a redação da Lei 14.688/2023; arts. 149, 152 e 368.", 70)

THEORY = [
    exam("Como estudar este material",
         "O concurso de agentes no CPM segue a **teoria monista** (todos respondem pelo mesmo crime), com punibilidade **individual**. O que é "
         "próprio do CPM e cai em prova: o conceito de **cabeças** nos crimes de **autoria coletiva necessária**, a regra de que os **oficiais** "
         "são considerados cabeças e a **punição da conspiração** (art. 152), exceção à impunibilidade do ajuste."),

    h2("1. Regra geral"),
    key("Art. 53",
        "**Quem, de qualquer modo, concorre para o crime incide nas penas a este cominadas** (teoria **monista** ou unitária). A **punibilidade** de "
        "qualquer dos concorrentes é **independente** da dos outros, determinando-se segundo a **sua própria culpabilidade** (§ 1º)."),
    bl("Consequência: um concorrente pode ser punido e outro não (por exemplo, o inimputável ou o que agiu em erro), porque cada um responde por sua "
       "culpabilidade.",
       "O CPM usa a expressão “**coautoria**” (título do art. 53), mas a regra abrange **autores e partícipes**.",
       "Requisitos doutrinários: **pluralidade** de agentes e condutas, **relevância causal** de cada conduta, **liame subjetivo** (vontade de "
       "participar da obra comum) e **identidade de infração**."),

    h2("2. Comunicabilidade"),
    key("Condições pessoais (art. 53, § 1º)",
        "**Não se comunicam**, salvo quando **elementares do crime**, as condições ou circunstâncias **pessoais**. Assim, a condição de **militar**, "
        "quando elementar (como na deserção ou no peculato militar), **comunica-se** ao civil que concorre para o crime, desde que ele a **conheça**."),
    bl("Circunstâncias pessoais **não elementares** (reincidência, motivo torpe de um dos agentes, parentesco) ficam restritas a quem as possui."),

    h2("3. Agravação e atenuação da pena"),
    tb(["A pena é **agravada** em relação ao agente que (art. 53, § 2º):", ""], [0.08, 0.92], [
        ("**I**", "**Promove ou organiza** a cooperação no crime ou **dirige** a atividade dos demais agentes"),
        ("**II**", "**Coage** outrem à execução material do crime"),
        ("**III**", "**Instiga ou determina** a cometer o crime alguém **sujeito à sua autoridade**, ou **não punível** em virtude de condição ou qualidade "
         "pessoal"),
        ("**IV**", "Executa o crime, ou nele participa, mediante **paga ou promessa de recompensa**"),
    ]),
    bl("**Atenuação** (art. 53, § 3º): se a participação foi de **somenos importância**, a pena pode ser **atenuada**.",
       "Note a diferença: no CP comum, a participação de menor importância **reduz de 1/6 a 1/3**; no CPM, fala-se apenas em **atenuação**."),

    h2("4. Cabeças"),
    key("Art. 53, §§ 4º e 5º",
        "Na prática de crime de **autoria coletiva necessária**, reputam-se **cabeças** os que **dirigem, provocam, instigam ou excitam** a ação. "
        "Quando o crime é cometido por **inferiores e um ou mais oficiais**, são estes considerados **cabeças**, assim como os inferiores que exercem "
        "**função de oficial**."),
    bl("**Crimes de autoria coletiva necessária** (plurissubjetivos): exigem vários agentes, como o **motim** e a **revolta** (art. 149: militares "
       "**reunidos**) e a **conspiração** (art. 152).",
       "O CPM pune os cabeças com mais rigor: no **motim** e na **revolta**, a pena é **aumentada de um terço para os cabeças** (art. 149, com a "
       "redação da Lei 14.688/2023); em **tempo de guerra**, os cabeças do motim ou da revolta podem receber a **pena de morte** (art. 368)."),

    h2("5. Ajuste, determinação e conspiração"),
    key("Art. 54",
        "O **ajuste**, a **determinação** ou **instigação** e o **auxílio**, **salvo disposição em contrário**, **não são puníveis** se o crime **não "
        "chega, pelo menos, a ser tentado**."),
    bl("**Exceção importante**: a **conspiração** (art. 152) pune o simples **concerto** de militares para a prática de **motim ou revolta**, ainda "
       "que o crime não chegue a ser tentado. A pena é de **reclusão de 3 a 5 anos** (Lei 14.688/2023).",
       "**Isenção de pena** na conspiração: é isento de pena o agente que, **antes da execução** do crime e quando ainda era possível evitar suas "
       "consequências, **denuncia o ajuste** de que participou.",
       "Também são punidos por si sós, como crimes autônomos, a **aliciação** para motim ou revolta (art. 154) e o **incitamento** à desobediência ou "
       "à prática de crime militar (art. 155)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Monista**: quem concorre incide nas penas do crime; culpabilidade **individual**.",
       "**Comunicabilidade**: condições pessoais **não** se comunicam, salvo **elementares**.",
       "**Agrava**: quem organiza ou dirige, coage, instiga subordinado ou inimputável, ou age por paga.",
       "**Cabeças**: dirigem, provocam, instigam ou excitam; **oficiais** são cabeças quando atuam com inferiores.",
       "**Ajuste** impune se não houver tentativa, **salvo** a **conspiração** (art. 152)."),
]

QUIZ = quiz([
    ("C", "O CPM adota a teoria monista: quem, de qualquer modo, concorre para o crime incide nas penas a este cominadas.",
     "Art. 53."),
    ("E", "No CPM, a punibilidade de um concorrente depende da punibilidade dos demais.",
     "É independente, segundo a própria culpabilidade (art. 53, § 1º)."),
    ("C", "As condições ou circunstâncias pessoais não se comunicam, salvo quando elementares do crime.",
     "Art. 53, § 1º."),
    ("E", "A condição de militar, mesmo quando elementar do crime, nunca se comunica ao civil que dele participa.",
     "Comunica-se, por ser elementar, se conhecida pelo civil."),
    ("C", "A pena é agravada em relação ao agente que promove ou organiza a cooperação no crime.",
     "Art. 53, § 2º, I."),
    ("E", "Quem coage outrem à execução material do crime tem a pena atenuada.",
     "Tem a pena agravada (art. 53, § 2º, II)."),
    ("C", "É agravada a pena de quem instiga a cometer o crime alguém sujeito à sua autoridade.",
     "Art. 53, § 2º, III."),
    ("E", "No CPM, a participação de somenos importância é causa de isenção de pena.",
     "É causa de atenuação (art. 53, § 3º)."),
    ("C", "Nos crimes de autoria coletiva necessária, reputam-se cabeças os que dirigem, provocam, instigam ou excitam a ação.",
     "Art. 53, § 4º."),
    ("E", "Quando o crime é cometido por inferiores e oficiais, os cabeças são sempre os inferiores mais antigos.",
     "Os oficiais são considerados cabeças (art. 53, § 5º)."),
    ("C", "Os inferiores que exercem função de oficial também são considerados cabeças quando o crime é cometido com oficiais.",
     "Art. 53, § 5º."),
    ("E", "O motim é crime unissubjetivo, que pode ser praticado por um só militar.",
     "Exige militares reunidos: é de autoria coletiva necessária (art. 149)."),
    ("C", "No motim e na revolta, a pena é aumentada para os cabeças.",
     "Art. 149, com a redação da Lei 14.688/2023."),
    ("E", "O ajuste para a prática de crime é sempre punível no CPM, ainda que o crime não chegue a ser tentado.",
     "Em regra não é punível (art. 54)."),
    ("C", "A conspiração de militares para a prática de motim ou revolta é punível ainda que o crime não chegue a ser tentado.",
     "Art. 152."),
    ("E", "O militar que participa da conspiração e a denuncia antes da execução tem apenas a pena atenuada.",
     "É isento de pena (art. 152, parágrafo único)."),
    ("C", "Em tempo de guerra, os cabeças do motim ou da revolta podem ser punidos com pena de morte.",
     "Art. 368."),
    ("E", "O instigador não punível por condição pessoal do executor tem a pena reduzida.",
     "Quem determina alguém não punível tem a pena agravada (art. 53, § 2º, III)."),
    ("C", "Executar o crime mediante paga ou promessa de recompensa agrava a pena.",
     "Art. 53, § 2º, IV."),
    ("E", "A aliciação de militar para motim só é punida se o motim chegar a ser tentado.",
     "É crime autônomo (art. 154)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 53, 54, 149, 152, 154, 155 e 368, com a redação da Lei 14.688/2023.", SRC_A]
