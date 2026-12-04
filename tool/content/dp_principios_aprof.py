# -- coding: utf-8 --
"""Direito Penal · Princípios do Direito Penal — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-01"

MATERIAL = material(
    "dp-principios-02", "DP", TOPIC, "aprofundado",
    "Princípios do Direito Penal", "Direito Penal · Fundamentos",
    "direito_penal_principios_aprofundado", "Direito_Penal_Principios_APROFUNDADO.pdf",
    "Direito Penal  ·  CF, art. 5º, e Código Penal, art. 1º",
    ["Princípios do", "Direito Penal"],
    ["Legalidade e seus desdobramentos, intervenção mínima, insignificância, lesividade, culpabilidade,",
     "pessoalidade, individualização e humanidade das penas, com 20 questões no estilo Cebraspe."],
    [("01", "Legalidade", "reserva legal, anterioridade, taxatividade e lei penal em branco"),
     ("02", "Intervenção mínima", "subsidiariedade e fragmentariedade"),
     ("03", "Insignificância", "vetores do STF e súmulas que a afastam"),
     ("04", "Lesividade e culpabilidade", "ofensividade, responsabilidade subjetiva, adequação social"),
     ("05", "Princípios da pena", "pessoalidade, individualização, proporcionalidade, humanidade"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Princípios do Direito Penal — Direito Penal",
    "Base: CF, art. 5º, XXXIX a XLVII; CP, arts. 1º a 3º; jurisprudência do STF e do STJ.", 80)

THEORY = [
    exam("Como estudar este material",
         "Os princípios aparecem em questões de **todos** os assuntos de Direito Penal. A banca cobra os **desdobramentos da legalidade** (reserva legal, "
         "anterioridade, taxatividade), os **quatro vetores da insignificância** fixados pelo STF e as **súmulas que afastam** a insignificância "
         "(administração pública e violência doméstica)."),

    h2("1. Legalidade (CF, art. 5º, XXXIX; CP, art. 1º)"),
    p("**Não há crime sem lei anterior que o defina, nem pena sem prévia cominação legal.** A legalidade se desdobra em quatro garantias:"),
    tb(["Desdobramento", "Conteúdo"], [0.27, 0.73], [
        ("**Reserva legal**", "Só **lei em sentido estrito** (lei ordinária ou complementar federal) cria crime e comina pena. **Medida provisória não** pode "
         "tratar de direito penal (CF, art. 62, § 1º, I, *b*); a União legisla privativamente sobre direito penal (CF, art. 22, I)"),
        ("**Anterioridade**", "A lei deve ser **anterior** ao fato. A lei penal **não retroage**, **salvo para beneficiar** o réu (CF, art. 5º, XL)"),
        ("**Taxatividade**", "A lei deve ser **clara e precisa** (*lex certa*): tipos vagos violam a legalidade"),
        ("**Proibição da analogia *in malam partem***", "A analogia só é admitida **a favor** do réu (*in bonam partem*); a **interpretação extensiva** é coisa "
         "diferente e pode ser usada"),
    ]),
    h3("Lei penal em branco"),
    p("É a norma cujo preceito precisa ser **completado por outra norma**. Na **homogênea** (em sentido amplo), o complemento vem de **lei** da mesma "
      "instância (ex.: o crime de casamento com impedimento, completado pelo Código Civil). Na **heterogênea** (em sentido estrito), o complemento vem de "
      "**ato infralegal** (ex.: a lista de drogas da **Portaria SVS/MS 344/1998**, que completa a Lei 11.343/2006). Não viola a legalidade, porque o "
      "**núcleo** da conduta está na lei."),
    nt("Na lei penal em branco **ao avesso** (invertida), o que falta é a **pena**, e o complemento só pode vir de **lei**."),

    h2("2. Intervenção mínima"),
    p("O Direito Penal é a ***ultima ratio***: só deve intervir quando os outros ramos do direito forem insuficientes para proteger o bem jurídico."),
    tb(["Corolário", "Ideia"], [0.27, 0.73], [
        ("**Subsidiariedade**", "O Direito Penal atua por **último**, quando os demais ramos **falham** (critério voltado ao legislador e ao aplicador)"),
        ("**Fragmentariedade**", "O Direito Penal protege só **fragmentos**: os bens **mais importantes** contra os ataques **mais graves**"),
    ]),

    h2("3. Insignificância (bagatela)"),
    p("Exclui a **tipicidade material**: a conduta é formalmente típica, mas a lesão ao bem jurídico é **ínfima**. O STF exige **quatro vetores** "
      "cumulativos (HC 84.412):"),
    bl("**Mínima ofensividade** da conduta.",
       "**Nenhuma periculosidade social** da ação.",
       "**Reduzido grau de reprovabilidade** do comportamento.",
       "**Inexpressividade da lesão** jurídica provocada."),
    tb(["Situação", "Entendimento dos tribunais superiores"], [0.36, 0.64], [
        ("Crimes contra a **administração pública**", "**Não** se aplica (**Súmula 599 do STJ**). Exceção admitida pelo STJ: o **descaminho**"),
        ("**Descaminho** e crimes tributários federais", "Aplica-se até **R$ 20 mil** de tributo devido (STJ, Tema 157, com base nas portarias da Fazenda)"),
        ("Crimes e contravenções contra a **mulher** no âmbito doméstico", "**Não** se aplica (**Súmula 589 do STJ**)"),
        ("Crimes com **violência ou grave ameaça** (ex.: roubo)", "**Não** se aplica"),
        ("**Reincidência**", "Em regra afasta, mas pode ser admitida no caso concreto, conforme as circunstâncias"),
        ("**Moeda falsa** e **tráfico de drogas**", "**Não** se aplica (bens jurídicos coletivos: fé pública e saúde pública)"),
    ]),
    trap("Pegadinha: insignificância x furto privilegiado",
         "**Pequeno valor** (até um salário mínimo, para o STJ) não é o mesmo que valor **insignificante**. O pequeno valor leva ao **furto privilegiado** "
         "(art. 155, § 2º), que **reduz** a pena; a insignificância **exclui** o crime."),

    h2("4. Lesividade, culpabilidade e outros princípios"),
    tb(["Princípio", "Conteúdo"], [0.27, 0.73], [
        ("**Lesividade (ofensividade)**", "Só há crime se houver **lesão ou perigo de lesão** a bem jurídico **alheio**. Não se pune a **autolesão**, os **pensamentos**, "
         "o modo de ser (**direito penal do autor**) nem condutas que não excedam o âmbito do próprio autor"),
        ("**Culpabilidade**", "Não há pena sem **dolo ou culpa** (veda a **responsabilidade penal objetiva**); a pena é limitada pela reprovabilidade do agente"),
        ("**Adequação social**", "Condutas **socialmente aceitas** não devem ser consideradas típicas. Mas o STJ **não** aplica esse princípio à venda de **CD ou DVD "
         "pirata** (**Súmula 502 do STJ**)"),
        ("***Ne bis in idem***", "Ninguém pode ser punido **duas vezes** pelo mesmo fato; a mesma circunstância não pode ser usada duas vezes na dosimetria"),
        ("**Alteridade**", "Pune-se a conduta que atinge bem de **terceiro**"),
    ]),

    h2("5. Princípios relacionados à pena"),
    tb(["Princípio", "Conteúdo (CF, art. 5º)"], [0.27, 0.73], [
        ("**Pessoalidade (intranscendência)**", "**Nenhuma pena passará da pessoa do condenado**; a obrigação de reparar o dano e a **perda de bens** podem ser estendidas aos "
         "sucessores, **até o limite do patrimônio transferido** (XLV)"),
        ("**Individualização**", "A lei regula a individualização da pena (XLVI), nas fases **legislativa**, **judicial** (dosimetria) e **executória**"),
        ("**Proporcionalidade**", "A pena deve ser proporcional à gravidade do fato; proíbe o **excesso** e a **proteção deficiente**"),
        ("**Humanidade**", "**Não haverá penas**: de **morte** (salvo guerra declarada), de caráter **perpétuo**, de **trabalhos forçados**, de **banimento** e "
         "**cruéis** (XLVII)"),
    ]),
    key("Crimes inafiançáveis e imprescritíveis",
        "**Imprescritíveis e inafiançáveis**: **racismo** e **ação de grupos armados** contra a ordem constitucional e o Estado Democrático. "
        "**Inafiançáveis e insuscetíveis de graça ou anistia**: **tortura**, **tráfico** de drogas, **terrorismo** e crimes **hediondos** (CF, art. 5º, XLII a XLIV)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Medida provisória** não cria crime nem pena.",
       "**Analogia** só *in bonam partem*.",
       "Insignificância: **quatro vetores**; não vale na **administração pública** (Súm. 599) nem na **violência doméstica** (Súm. 589).",
       "Descaminho: insignificância até **R$ 20 mil**.",
       "Pena **não passa** da pessoa do condenado; a reparação do dano passa, **até o limite da herança**.",
       "Vedadas: morte (**salvo guerra declarada**), perpétua, trabalhos forçados, banimento, cruéis."),
]

QUIZ = quiz([
    ("C", "Pelo princípio da reserva legal, apenas lei em sentido estrito pode definir crimes e cominar penas.", "CF, art. 5º, XXXIX; CP, art. 1º."),
    ("E", "Medida provisória pode criar tipo penal, desde que convertida em lei no prazo constitucional.", "É vedada a edição de MP sobre direito penal (CF, art. 62, § 1º, I, *b*)."),
    ("C", "A analogia em matéria penal só é admitida em favor do réu.", "Proibição da analogia *in malam partem*."),
    ("E", "A lei penal em branco heterogênea viola o princípio da legalidade, por isso não é admitida no ordenamento brasileiro.",
     "É admitida: o núcleo da conduta está na lei; o complemento infralegal só detalha (ex.: Lei de Drogas)."),
    ("C", "Pelo caráter fragmentário, o Direito Penal tutela apenas os bens jurídicos mais relevantes contra as ofensas mais graves.", "Fragmentariedade."),
    ("E", "O princípio da subsidiariedade determina que o Direito Penal seja o primeiro instrumento de controle social a ser acionado.",
     "Ele é a *ultima ratio*: atua quando os demais ramos falham."),
    ("C", "Para o STF, a aplicação do princípio da insignificância exige mínima ofensividade, nenhuma periculosidade social, reduzido grau de reprovabilidade e inexpressividade da lesão.",
     "STF, HC 84.412."),
    ("E", "O princípio da insignificância aplica-se aos crimes contra a administração pública quando o prejuízo for inferior a um salário mínimo.",
     "Súmula 599 do STJ."),
    ("C", "É inaplicável o princípio da insignificância nos crimes ou contravenções penais praticados contra a mulher no âmbito das relações domésticas.", "Súmula 589 do STJ."),
    ("E", "O princípio da insignificância exclui a culpabilidade do agente.", "Exclui a tipicidade material."),
    ("C", "O princípio da lesividade impede a punição da autolesão.", "Não há ofensa a bem jurídico alheio."),
    ("E", "O princípio da culpabilidade admite a responsabilidade penal objetiva nos crimes de perigo abstrato.",
     "A culpabilidade veda a responsabilidade penal objetiva: exige dolo ou culpa."),
    ("C", "A obrigação de reparar o dano pode ser estendida aos sucessores do condenado, até o limite do valor do patrimônio transferido.", "CF, art. 5º, XLV."),
    ("E", "A Constituição veda a pena de morte em qualquer hipótese.", "Admite-a em caso de guerra declarada (CF, art. 5º, XLVII, *a*)."),
    ("C", "Segundo o STJ, o princípio da adequação social não afasta a tipicidade da venda de CDs e DVDs piratas.", "Súmula 502 do STJ."),
    ("E", "A lei penal pode retroagir para prejudicar o réu, se o fato for hediondo.", "A lei penal só retroage para beneficiar (CF, art. 5º, XL)."),
    ("C", "A prática do racismo constitui crime inafiançável e imprescritível.", "CF, art. 5º, XLII."),
    ("E", "O tráfico de drogas é crime imprescritível.", "É inafiançável e insuscetível de graça ou anistia, mas prescreve (CF, art. 5º, XLIII)."),
    ("C", "O princípio da taxatividade exige que os tipos penais sejam redigidos de forma clara e precisa.", "*Lex certa*."),
    ("E", "O furto de bem de pequeno valor equivale, para todos os efeitos, ao furto de bem de valor insignificante.",
     "Pequeno valor gera o furto privilegiado (art. 155, § 2º); valor insignificante exclui a tipicidade."),
], 20)

SOURCES = ["CF, arts. 5º, XXXIX a XLVII, 22, I, e 62, § 1º; CP, arts. 1º a 3º; STF, HC 84.412; Súmulas 502, 589 e 599 do STJ; STJ, Tema 157.", SRC_A]
