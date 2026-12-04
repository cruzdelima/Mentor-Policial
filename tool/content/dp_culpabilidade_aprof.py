# -- coding: utf-8 --
"""Direito Penal · Culpabilidade e imputabilidade — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-05"

MATERIAL = material(
    "dp-culpabilidade-02", "DP", TOPIC, "aprofundado",
    "Culpabilidade e imputabilidade", "Direito Penal · Teoria geral do crime",
    "direito_penal_culpabilidade_aprofundado", "Direito_Penal_Culpabilidade_Imputabilidade_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 21, 22 e 26 a 28",
    ["Culpabilidade e", "imputabilidade"],
    ["Elementos da culpabilidade, inimputabilidade por doença mental e por idade, semi-imputabilidade, emoção,",
     "embriaguez, erro de proibição, coação moral e obediência hierárquica, com 20 questões no estilo Cebraspe."],
    [("01", "Culpabilidade", "teoria normativa pura e seus três elementos"),
     ("02", "Imputabilidade", "doença mental, menoridade e semi-imputabilidade"),
     ("03", "Emoção e embriaguez", "actio libera in causa e embriaguez fortuita"),
     ("04", "Erro de proibição", "inevitável, evitável e descriminantes putativas"),
     ("05", "Exigibilidade", "coação moral irresistível e obediência hierárquica"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Culpabilidade e imputabilidade — Direito Penal",
    "Base: CP, arts. 21, 22 e 26 a 28.", 85)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **critério biopsicológico** (art. 26) x o **biológico** (menoridade), a diferença entre **inimputável** (isento, medida de "
         "segurança) e **semi-imputável** (pena reduzida de **1/3 a 2/3**), a **embriaguez voluntária**, que **não** exclui a imputabilidade, o **erro de "
         "proibição** (inevitável isenta, evitável reduz de **1/6 a 1/3**) e a **coação moral irresistível**."),

    h2("1. Culpabilidade"),
    p("Culpabilidade é o **juízo de reprovação** que recai sobre o autor do fato típico e ilícito. O CP adota a **teoria normativa pura** (finalista): dolo e "
      "culpa estão no **tipo**, e a culpabilidade tem **três elementos**:"),
    tb(["Elemento", "Causas de exclusão (dirimentes)"], [0.35, 0.65], [
        ("**Imputabilidade**", "Doença mental ou desenvolvimento mental incompleto ou retardado (art. 26); **menoridade** (art. 27); **embriaguez completa** fortuita ou por "
         "força maior (art. 28, § 1º)"),
        ("**Potencial consciência da ilicitude**", "**Erro de proibição inevitável** (art. 21)"),
        ("**Exigibilidade de conduta diversa**", "**Coação moral irresistível** e **obediência hierárquica** a ordem não manifestamente ilegal (art. 22); causas "
         "supralegais"),
    ]),
    nt("As dirimentes **isentam de pena** (\"é isento de pena\"). As excludentes de ilicitude dizem \"**não há crime**\". Essa diferença de redação ajuda a "
       "identificar a natureza da causa nas questões."),

    h2("2. Imputabilidade"),
    tb(["Situação", "Critério", "Consequência"], [0.3, 0.2, 0.5], [
        ("**Doença mental ou desenvolvimento mental incompleto ou retardado** com **inteira incapacidade** de entender o caráter ilícito ou de se "
         "determinar (art. 26)", "**Biopsicológico**", "**Isento de pena** (inimputável): absolvição **imprópria** com **medida de segurança**"),
        ("**Perturbação da saúde mental** ou desenvolvimento incompleto com capacidade **apenas reduzida** (art. 26, parágrafo único)", "**Biopsicológico**",
         "**Semi-imputável**: há crime, a pena é **reduzida de um a dois terços** ou substituída por **medida de segurança** (art. 98) — sistema **vicariante**"),
        ("**Menor de 18 anos** (art. 27; CF, art. 228)", "**Biológico**", "**Inimputável**, sujeito ao **ECA** (ato infracional); basta a idade, ainda que "
         "plenamente capaz de entender"),
    ]),
    bl("A imputabilidade é aferida **no momento da conduta** (teoria da atividade).",
       "O **sistema vicariante** (adotado desde 1984) proíbe aplicar **pena e medida de segurança** ao mesmo tempo: aplica-se uma **ou** outra.",
       "Quem completa 18 anos **no dia** do fato já é imputável (considera-se o dia do aniversário, independentemente da hora)."),

    h2("3. Emoção, paixão e embriaguez (art. 28)"),
    p("**Não excluem** a imputabilidade: a **emoção ou a paixão** (podem, porém, atenuar a pena ou gerar privilégio) e a **embriaguez voluntária ou "
      "culposa**, pelo álcool ou substância de efeitos análogos."),
    tb(["Embriaguez", "Efeito"], [0.36, 0.64], [
        ("**Voluntária ou culposa** (completa ou incompleta)", "**Não** exclui a imputabilidade: aplica-se a teoria da ***actio libera in causa*** (a liberdade "
         "é aferida no momento em que o agente se embriagou)"),
        ("**Preordenada** (bebe para tomar coragem e cometer o crime)", "**Agravante** (art. 61, II, *l*)"),
        ("**Completa, fortuita ou por força maior**", "**Isenta de pena** se o agente era **inteiramente incapaz** de entender ou de se determinar (§ 1º)"),
        ("**Incompleta, fortuita ou por força maior**", "Pena **reduzida de um a dois terços** (§ 2º)"),
        ("**Patológica** (doença: alcoolismo crônico)", "Tratada como **doença mental**: aplica-se o **art. 26**"),
    ]),

    h2("4. Erro de proibição (art. 21)"),
    p("O **desconhecimento da lei é inescusável** (funciona apenas como **atenuante**, art. 65, II). Coisa diferente é o **erro sobre a ilicitude do fato**: "
      "o agente conhece a lei, mas acredita, por erro, que **sua conduta é permitida**."),
    tb(["Espécie", "Consequência"], [0.3, 0.7], [
        ("**Inevitável** (escusável)", "**Isenta de pena** (exclui a potencial consciência da ilicitude)"),
        ("**Evitável** (inescusável)", "**Diminui a pena de um sexto a um terço**. É evitável quando era **possível**, nas circunstâncias, ter ou atingir essa "
         "consciência (parágrafo único)"),
    ]),
    tb(["Erro de tipo (art. 20)", "Erro de proibição (art. 21)"], [0.5, 0.5], [
        ("O agente **não sabe o que faz** (erra sobre a realidade)", "O agente **sabe o que faz**, mas acha que é **permitido**"),
        ("Inevitável: exclui **dolo e culpa**", "Inevitável: **isenta de pena**"),
        ("Evitável: pune por **culpa**", "Evitável: reduz de **1/6 a 1/3**"),
    ]),
    nt("Na **descriminante putativa por erro de proibição** (erro **indireto**), o agente conhece a situação de fato, mas erra sobre os **limites** ou a "
       "**existência** de uma causa de justificação (ex.: acha que pode matar quem o caluniou). Aplica-se o art. 21."),

    h2("5. Exigibilidade de conduta diversa (art. 22)"),
    tb(["Causa", "Quem responde"], [0.36, 0.64], [
        ("**Coação moral irresistível** (grave ameaça)", "Só o **coator** (autoria mediata). Se a coação for **resistível**, o coagido responde, com **atenuante** "
         "(art. 65, III, *c*)"),
        ("**Obediência hierárquica** a ordem **não manifestamente ilegal** de superior", "Só o **autor da ordem**. Exige relação de **direito público**. Se a ordem for "
         "**manifestamente ilegal**, ambos respondem (o subordinado com atenuante)"),
    ]),
    trap("Pegadinha: coação física x coação moral",
         "A **coação física** irresistível elimina a **vontade**, logo exclui a **conduta** (fato atípico). A **coação moral** irresistível mantém a conduta, mas "
         "torna **inexigível** outra: exclui a **culpabilidade**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Culpabilidade: **imputabilidade**, **potencial consciência** da ilicitude, **exigibilidade** de conduta diversa.",
       "Art. 26: critério **biopsicológico**; menoridade: **biológico**.",
       "Semi-imputável: reduz **1/3 a 2/3** ou medida de segurança (**vicariante**).",
       "Embriaguez **voluntária**: **não** isenta (*actio libera in causa*); **fortuita completa**: isenta.",
       "Erro de proibição: inevitável **isenta**; evitável reduz **1/6 a 1/3**.",
       "Coação **moral** irresistível e ordem **não manifestamente ilegal**: só o coator ou o superior responde."),
]

QUIZ = quiz([
    ("C", "Pela teoria normativa pura, a culpabilidade é composta de imputabilidade, potencial consciência da ilicitude e exigibilidade de conduta diversa.", "Finalismo."),
    ("E", "Para a imputabilidade por doença mental, o CP adota o critério puramente biológico.", "Adota o biopsicológico (art. 26)."),
    ("C", "Os menores de 18 anos são penalmente inimputáveis, ficando sujeitos às normas da legislação especial.", "Art. 27; CF, art. 228."),
    ("E", "O semi-imputável é isento de pena.", "Responde, com pena reduzida de um a dois terços ou medida de segurança (art. 26, parágrafo único, e art. 98)."),
    ("C", "Pelo sistema vicariante, não se aplicam cumulativamente pena e medida de segurança ao semi-imputável.", "Reforma de 1984."),
    ("E", "A emoção e a paixão excluem a imputabilidade penal.", "Não excluem (art. 28, I)."),
    ("C", "A embriaguez voluntária, ainda que completa, não exclui a imputabilidade penal.", "Art. 28, II; *actio libera in causa*."),
    ("E", "A embriaguez culposa completa isenta o agente de pena.", "Só a fortuita ou por força maior isenta (art. 28, § 1º)."),
    ("C", "É isento de pena o agente que, por embriaguez completa proveniente de caso fortuito, era inteiramente incapaz de entender o caráter ilícito do fato.", "Art. 28, § 1º."),
    ("E", "A embriaguez incompleta proveniente de força maior isenta de pena.", "Reduz de um a dois terços (art. 28, § 2º)."),
    ("C", "O desconhecimento da lei é inescusável.", "Art. 21, primeira parte."),
    ("E", "O erro sobre a ilicitude do fato, se evitável, isenta de pena.", "Se evitável, diminui a pena de um sexto a um terço (art. 21)."),
    ("C", "O erro de proibição inevitável exclui a potencial consciência da ilicitude.", "Isenta de pena."),
    ("E", "No erro de proibição, o agente se equivoca sobre a realidade fática, não sabendo o que faz.", "Isso é erro de tipo; no de proibição, ele sabe o que faz, mas crê ser lícito."),
    ("C", "Na coação moral irresistível, só é punível o autor da coação.", "Art. 22."),
    ("E", "A coação moral irresistível exclui a conduta, tornando o fato atípico.", "Exclui a culpabilidade; a coação física exclui a conduta."),
    ("C", "Se o fato é cometido em estrita obediência a ordem não manifestamente ilegal de superior hierárquico, só é punível o autor da ordem.", "Art. 22."),
    ("E", "A obediência hierárquica pode ser alegada nas relações de emprego privado.", "Exige relação de direito público."),
    ("C", "A embriaguez preordenada é circunstância agravante.", "Art. 61, II, *l*."),
    ("E", "A imputabilidade penal deve ser verificada no momento do resultado.", "No momento da ação ou omissão (art. 26 e teoria da atividade)."),
], 20)

SOURCES = ["CP, arts. 21, 22, 26 a 28, 61, 65 e 98; CF, art. 228.", SRC_A]
