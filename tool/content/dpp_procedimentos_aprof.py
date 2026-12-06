# -- coding: utf-8 --
"""Direito Processual Penal · Procedimentos ordinário, sumário e sumaríssimo — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:procedimentos-ordinario-sumario-e-sumarissimo"

MATERIAL = material(
    "dpp-procedimentos-02", "DPP", TOPIC, "aprofundado",
    "Procedimentos ordinário, sumário e sumaríssimo", "Direito Processual Penal · Procedimentos",
    "dpp_procedimentos_aprofundado", "DPP_Procedimentos_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 394 a 405 e 531 a 538; Lei 9.099/1995",
    ["Procedimentos ordinário,", "sumário e sumaríssimo"],
    ["Escolha do rito, rejeição da denúncia, resposta à acusação, absolvição sumária, audiência de instrução e julgamento,",
     "rito sumário e Juizado Especial Criminal, com 20 questões no estilo Cebraspe."],
    [("01", "Escolha do rito", "pena máxima de 4 anos e menor potencial ofensivo"),
     ("02", "Ordinário: fase inicial", "rejeição, citação, resposta e absolvição sumária"),
     ("03", "Ordinário: instrução", "AIJ em 60 dias, 8 testemunhas, alegações"),
     ("04", "Sumário", "AIJ em 30 dias e 5 testemunhas"),
     ("05", "Sumaríssimo", "TCO, composição civil, transação e apelação em 10 dias"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Procedimentos ordinário, sumário e sumaríssimo — Direito Processual Penal",
    "Base: CPP, arts. 394 a 405 e 531 a 538; Lei 9.099/1995.", 90)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **números**: pena máxima de **4 anos** (ordinário x sumário), **2 anos** (menor potencial ofensivo), resposta em **10 dias**, "
         "audiência em **60** (ordinário) ou **30 dias** (sumário), **8** ou **5** testemunhas, alegações de **20 + 10 minutos**, memoriais em **5 dias** e "
         "sentença em **10**. Cobra também as **hipóteses de absolvição sumária** (art. 397) e o **interrogatório ao final**."),

    h2("1. Escolha do procedimento (art. 394)"),
    tb(["Procedimento", "Infrações"], [0.27, 0.73], [
        ("**Ordinário**", "Crime com pena máxima cominada **igual ou superior a 4 anos**"),
        ("**Sumário**", "Crime com pena máxima **inferior a 4 anos**, que não seja de menor potencial ofensivo"),
        ("**Sumaríssimo**", "**Infrações de menor potencial ofensivo**: contravenções e crimes com pena máxima **não superior a 2 anos** (Lei 9.099/1995, art. 61)"),
        ("**Especiais**", "Júri, funcionários públicos, crimes contra a honra, drogas, entre outros"),
    ]),
    bl("A pena considerada é a **máxima em abstrato**, com as **qualificadoras** e as **causas de aumento** (pela fração máxima) e de **diminuição** (pela "
       "fração mínima).",
       "Os arts. **395 a 397** (rejeição, resposta e absolvição sumária) aplicam-se a **todos os procedimentos de primeiro grau**, ainda que não regulados no "
       "CPP (art. 394, § 4º).",
       "Os processos que apurem **violência contra a mulher** têm **prioridade** de tramitação em todas as instâncias (art. 394-A)."),

    h2("2. Ordinário: fase inicial (arts. 395 a 397)"),
    tb(["Ato", "Regra"], [0.27, 0.73], [
        ("**Rejeição** (art. 395)", "Denúncia ou queixa **inepta**; falta de **pressuposto processual** ou de **condição da ação**; falta de **justa causa**. Cabe "
         "**RESE** (art. 581, I)"),
        ("**Recebimento e citação** (art. 396)", "Recebida a denúncia, o juiz manda **citar** o acusado para responder **por escrito** em **10 dias**. Na citação por "
         "edital, o prazo corre do **comparecimento** do acusado ou do defensor constituído"),
        ("**Resposta à acusação** (art. 396-A)", "Preliminares, tudo o que interesse à defesa, documentos, provas e **até 8 testemunhas**. É **obrigatória**: se não "
         "apresentada, o juiz **nomeia defensor**, que tem **10 dias**"),
        ("**Absolvição sumária** (art. 397)", "Existência **manifesta** de excludente de **ilicitude**; existência manifesta de excludente de **culpabilidade**, "
         "**salvo inimputabilidade**; fato narrado **evidentemente não constitui crime**; **extinta a punibilidade**"),
    ]),
    trap("Pegadinha: inimputabilidade e recurso",
         "O inimputável **não** é absolvido sumariamente no art. 397, porque a absolvição dele é **imprópria** (medida de segurança) e exige instrução. Da "
         "absolvição sumária cabe **apelação**; mas, se o fundamento for a **extinção da punibilidade**, cabe **RESE** (art. 581, VIII)."),

    h2("3. Ordinário: instrução e julgamento (arts. 399 a 405)"),
    bl("Não sendo caso de absolvição sumária, o juiz designa a **audiência de instrução e julgamento** (art. 399), que deve ocorrer em **até 60 dias** "
       "(art. 400).",
       "**Ordem da audiência**: declarações do **ofendido**, testemunhas de **acusação**, testemunhas de **defesa**, esclarecimentos dos **peritos**, "
       "**acareações**, **reconhecimento** de pessoas e coisas e, **por último**, o **interrogatório** do acusado.",
       "Até **8 testemunhas** de acusação e **8** de defesa; não se computam as que **não prestam compromisso** e as **referidas** (art. 401).",
       "**Identidade física do juiz**: o juiz que presidiu a instrução **deverá proferir a sentença** (art. 399, § 2º).",
       "Encerrada a instrução, as partes podem requerer **diligências** cuja necessidade surja da instrução (art. 402).",
       "**Alegações finais orais**: **20 minutos** para a acusação e para a defesa, prorrogáveis por **mais 10**; o **assistente** fala **10 minutos** após o MP, "
       "prorrogando-se por igual tempo o da defesa. Havendo mais de um acusado, o tempo é **individual** (art. 403).",
       "Diante da **complexidade** do caso ou do **número de acusados**, o juiz pode conceder **5 dias sucessivos** para **memoriais** e terá **10 dias** "
       "para a sentença (art. 403, § 3º)."),

    h2("4. Procedimento sumário (arts. 531 a 538)"),
    tb(["Ponto", "Ordinário", "Sumário"], [0.34, 0.33, 0.33], [
        ("Pena máxima", "**≥ 4 anos**", "**< 4 anos**"),
        ("Prazo da AIJ", "**60 dias**", "**30 dias**"),
        ("Testemunhas por parte", "**8**", "**5**"),
        ("Alegações orais", "20 + 10 min", "20 + 10 min"),
        ("Memoriais escritos", "Previstos (art. 403, § 3º)", "**Não** previstos expressamente"),
    ]),
    bl("No sumário, nenhum ato é **adiado**, salvo quando **imprescindível** a prova faltante (art. 535).",
       "Quando o Juizado Especial **remete** o caso ao juízo comum (réu não encontrado para citação pessoal ou causa complexa), segue-se o **rito sumário** "
       "(art. 538)."),

    h2("5. Procedimento sumaríssimo: Juizado Especial Criminal (Lei 9.099/1995)"),
    bl("Princípios (art. 62): **oralidade, simplicidade, informalidade, economia processual e celeridade**, buscando a **reparação do dano** e a **pena não "
       "privativa de liberdade**.",
       "Fase preliminar: a autoridade policial lavra o **termo circunstanciado** e encaminha as partes ao Juizado; quem assume o compromisso de comparecer **não "
       "é preso em flagrante** nem se exige fiança (art. 69).",
       "**Composição civil dos danos** (art. 74): homologada, nos crimes de **ação privada** ou **pública condicionada**, acarreta **renúncia** ao direito de "
       "queixa ou representação.",
       "**Transação penal** (art. 76): o MP propõe a aplicação **imediata** de pena **restritiva de direitos ou multa**. Não cabe se o autor foi **condenado** "
       "por crime a **pena privativa de liberdade** por sentença definitiva, se foi beneficiado por transação nos **últimos 5 anos** ou se os antecedentes e "
       "as circunstâncias não a indicarem.",
       "Sem transação, o MP oferece **denúncia oral** (art. 77). Na audiência (art. 81): **resposta** da defesa, recebimento ou não da denúncia, oitiva da "
       "vítima e das testemunhas, **interrogatório**, debates e **sentença**.",
       "Se o acusado **não for encontrado** para citação **pessoal**, o processo vai ao **juízo comum** (art. 66): **não há citação por edital** no Juizado.",
       "**Apelação** da sentença e da **rejeição da denúncia**: **10 dias**, com as **razões junto** com a petição, julgada por **turma recursal** de 3 juízes "
       "(art. 82). **Embargos de declaração**: **5 dias** (art. 83).",
       "A Lei 9.099/1995 **não se aplica** aos crimes de **violência doméstica e familiar contra a mulher** (Lei 11.340/2006, art. 41) nem à **Justiça "
       "Militar** (art. 90-A)."),
    key("Suspensão condicional do processo (art. 89)",
        "Não é exclusiva do Juizado: cabe nos crimes com pena **mínima** igual ou inferior a **1 ano**. Período de prova de **2 a 4 anos**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Pena máxima **4 anos ou mais**: ordinário; **menos de 4**: sumário; **até 2**: Juizado.",
       "Resposta à acusação: **10 dias** e **obrigatória**.",
       "Absolvição sumária **não** alcança o inimputável.",
       "Interrogatório: **último** ato da instrução.",
       "AIJ: **60** (ordinário) x **30 dias** (sumário); testemunhas: **8** x **5**.",
       "Juizado: sem citação por edital; apelação em **10 dias** com razões."),
]

QUIZ = quiz([
    ("C", "Aplica-se o procedimento comum ordinário quando a pena máxima cominada ao crime for igual ou superior a quatro anos de pena privativa de liberdade.", "Art. 394, § 1º, I."),
    ("E", "O procedimento sumário aplica-se aos crimes cuja pena máxima seja igual ou inferior a dois anos.", "É para pena máxima inferior a 4 anos, fora do menor potencial ofensivo."),
    ("C", "As regras de rejeição da denúncia, de resposta à acusação e de absolvição sumária aplicam-se a todos os procedimentos penais de primeiro grau.", "Art. 394, § 4º."),
    ("E", "A falta de justa causa não autoriza a rejeição da denúncia, devendo ser examinada apenas na sentença.", "Art. 395, III."),
    ("C", "Recebida a denúncia, o acusado será citado para responder à acusação, por escrito, no prazo de dez dias.", "Art. 396."),
    ("E", "A resposta à acusação é facultativa; não apresentada, o processo segue normalmente.", "É obrigatória: o juiz nomeia defensor (art. 396-A, § 2º)."),
    ("C", "Na resposta à acusação, a defesa pode arrolar até oito testemunhas no procedimento ordinário.", "Arts. 396-A e 401."),
    ("E", "O juiz deve absolver sumariamente o acusado quando verificar a existência manifesta de causa de inimputabilidade.", "Art. 397, II, ressalva a inimputabilidade."),
    ("C", "O juiz deve absolver sumariamente o acusado quando verificar que o fato narrado evidentemente não constitui crime.", "Art. 397, III."),
    ("E", "No procedimento ordinário, a audiência de instrução e julgamento deve ser realizada no prazo máximo de trinta dias.", "Sessenta dias (art. 400)."),
    ("C", "Na audiência de instrução do procedimento ordinário, o interrogatório do acusado é realizado após a oitiva das testemunhas.", "Art. 400."),
    ("E", "No cômputo das oito testemunhas do procedimento ordinário incluem-se as que não prestam compromisso.", "Não se compreendem (art. 401, § 1º)."),
    ("C", "O juiz que presidiu a instrução deverá proferir a sentença.", "Art. 399, § 2º."),
    ("C", "As alegações finais orais serão de vinte minutos para cada parte, prorrogáveis por mais dez.", "Art. 403."),
    ("E", "Diante da complexidade do caso, o juiz pode conceder às partes o prazo comum de dez dias para memoriais.", "Cinco dias, sucessivamente (art. 403, § 3º)."),
    ("C", "No procedimento sumário, a audiência de instrução e julgamento deve ser realizada no prazo máximo de trinta dias.", "Art. 531."),
    ("E", "No procedimento sumário, cada parte pode arrolar até oito testemunhas.", "Até cinco (art. 532)."),
    ("C", "No Juizado Especial Criminal, não encontrado o acusado para citação pessoal, as peças serão encaminhadas ao juízo comum.", "Lei 9.099/1995, art. 66, parágrafo único."),
    ("E", "No Juizado Especial Criminal, a apelação é interposta em cinco dias, com prazo posterior de oito dias para as razões.", "Dez dias, com as razões (art. 82, § 1º)."),
    ("C", "Nos crimes de ação penal pública condicionada, o acordo de composição dos danos homologado acarreta a renúncia ao direito de representação.", "Lei 9.099/1995, art. 74, parágrafo único."),
], 20)

SOURCES = ["CPP, arts. 394 a 405 e 531 a 538; Lei 9.099/1995, arts. 61 a 92; Lei 11.340/2006, art. 41.", SRC_A]
