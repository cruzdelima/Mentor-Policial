# -- coding: utf-8 --
"""Direito Processual Penal · Juiz das garantias e acordo de não persecução penal — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-09"

MATERIAL = material(
    "dpp-garantias-02", "DPP", TOPIC, "aprofundado",
    "Juiz das garantias e acordo de não persecução penal", "Direito Processual Penal · Pacote Anticrime",
    "dpp_juiz_garantias_anpp_aprofundado", "DPP_Juiz_Garantias_ANPP_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 3º-A a 3º-F e 28-A",
    ["Juiz das garantias", "e ANPP"],
    ["Juiz das garantias como decidido pelo STF em 2023 (competências, limites e exceções) e o acordo de não persecução",
     "penal (requisitos, condições, vedações e homologação), com 20 questões no estilo Cebraspe."],
    [("01", "Juiz das garantias", "função, competências do art. 3º-B e prazo de implantação"),
     ("02", "O que o STF decidiu", "fim da competência, exceções e dispositivos invalidados"),
     ("03", "ANPP: requisitos", "confissão, sem violência, pena mínima inferior a 4 anos"),
     ("04", "ANPP: condições e vedações", "art. 28-A, I a V e § 2º"),
     ("05", "Homologação e efeitos", "audiência, recusa, descumprimento e extinção da punibilidade"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Juiz das garantias e acordo de não persecução penal — Direito Processual Penal",
    "Base: CPP, arts. 3º-A a 3º-F e 28-A (Lei 13.964/2019); STF, ADIs 6298, 6299, 6300 e 6305 (2023) e HC 185.913 (2024).", 100)

THEORY = [
    exam("Como estudar este material",
         "Dois institutos do **Pacote Anticrime** (Lei 13.964/2019) que a banca adora. No juiz das garantias, o segredo é estudar **o que o STF decidiu**, "
         "porque a letra da lei foi alterada pelo julgamento (por exemplo, a competência termina com o **oferecimento**, e não com o recebimento da "
         "denúncia). No ANPP, decore os **requisitos** e as **vedações** do § 2º."),

    h2("1. Juiz das garantias"),
    p("O **juiz das garantias** é o responsável pelo **controle da legalidade da investigação** e pela **salvaguarda dos direitos individuais** cuja "
      "franquia tenha sido reservada ao Judiciário (art. 3º-B). A ideia é separar o juiz que atua na **investigação** do juiz que **julga**, protegendo a "
      "**imparcialidade** de quem sentencia."),
    tb(["Competências (art. 3º-B, exemplos)", ""], [0.5, 0.5], [
        ("Receber a comunicação imediata da **prisão**", "Receber o **auto de prisão em flagrante** e realizar a **audiência de custódia**"),
        ("Zelar pelos **direitos do preso**", "Ser informado da instauração de investigação"),
        ("Decidir sobre **prisão provisória** e outras **cautelares**", "Prorrogar a prisão provisória ou cautelar e substituí-la ou revogá-la"),
        ("Decidir sobre **produção antecipada de provas**", "**Prorrogar** o inquérito de **preso**, uma vez, por até **15 dias** (§ 2º)"),
        ("Determinar o **trancamento** do inquérito sem fundamento razoável", "Requisitar documentos, laudos e informações ao delegado"),
        ("Decidir sobre **interceptação**, quebra de sigilos, **busca e apreensão**", "Julgar **habeas corpus** antes do oferecimento da denúncia"),
        ("Decidir sobre homologação de **ANPP** e de **colaboração premiada** na investigação", "Assegurar o **acesso da defesa** aos elementos já documentados"),
    ]),

    h2("2. O que o STF decidiu (ADIs 6298, 6299, 6300 e 6305, agosto de 2023)"),
    bl("O juiz das garantias é **constitucional** e **obrigatório**; os tribunais tiveram **12 meses**, prorrogáveis por mais 12, para implantá-lo, segundo "
       "diretrizes do CNJ (Resolução 562/2024).",
       "A competência do juiz das garantias **cessa com o oferecimento** da denúncia (e não com o recebimento, como dizia a lei). Quem recebe a denúncia e "
       "julga as questões pendentes é o **juiz da instrução**.",
       "**Não se aplica** aos processos de competência **originária dos tribunais**, ao **Tribunal do Júri**, aos casos de **violência doméstica e familiar** "
       "e às infrações de **menor potencial ofensivo**.",
       "O art. 3º-D (impedimento do juiz que praticou atos na investigação, em comarcas com um só juiz) foi declarado **inconstitucional**.",
       "Os autos da investigação **são remetidos** ao juiz da instrução (o STF invalidou a regra que os mantinha acautelados na secretaria).",
       "O juiz da instrução deve **reexaminar** as cautelares em vigor em até **10 dias**.",
       "**Art. 3º-A**: válido, com a ressalva de que o juiz pode determinar, de modo pontual, diligências **suplementares** para esclarecer dúvida relevante.",
       "A **audiência de custódia** deve ocorrer em **24 horas** (hoje, por **videoconferência** como regra, Lei 15.358/2026)."),

    h2("3. Acordo de não persecução penal (ANPP): requisitos"),
    key("Art. 28-A do CPP",
        "Não sendo caso de **arquivamento** e tendo o investigado **confessado formal e circunstancialmente** a prática de infração penal **sem violência ou "
        "grave ameaça** e com **pena mínima inferior a 4 anos**, o **Ministério Público poderá** propor ANPP, desde que **necessário e suficiente** para a "
        "reprovação e prevenção do crime."),
    bl("Para aferir a pena mínima, consideram-se as **causas de aumento e de diminuição** aplicáveis ao caso (§ 1º).",
       "A violência que impede o acordo é a **dolosa** contra a pessoa; crimes **culposos** com resultado violento (homicídio culposo no trânsito, por "
       "exemplo) admitem, em tese, o ANPP (entendimento do STJ e dos enunciados do MP).",
       "É um **negócio jurídico pré-processual**: o MP não é obrigado a propor (há juízo de **conveniência** fundamentado), e o investigado não é obrigado "
       "a aceitar. Não é direito subjetivo do investigado (STF)."),

    h2("4. Condições e vedações"),
    tb(["Condições (art. 28-A, ajustadas cumulativa ou alternativamente)", ""], [0.5, 0.5], [
        ("I. **Reparar o dano** ou restituir a coisa à vítima, salvo impossibilidade", "II. **Renunciar** voluntariamente a bens e direitos indicados como "
         "**instrumentos, produto ou proveito** do crime"),
        ("III. **Prestar serviço à comunidade** pelo período da pena mínima **diminuída de 1/3 a 2/3**", "IV. Pagar **prestação pecuniária** a entidade "
         "pública ou de interesse social"),
        ("V. Cumprir **outra condição** indicada pelo MP, proporcional e compatível", ""),
    ]),
    tb(["Vedações (§ 2º): NÃO cabe ANPP", ""], [0.5, 0.5], [
        ("I. Se for cabível **transação penal** (Juizados)", "II. Investigado **reincidente** ou com elementos de conduta criminal **habitual, reiterada ou "
         "profissional**, salvo infrações pretéritas insignificantes"),
        ("III. Ter sido beneficiado, nos **5 anos** anteriores, por **ANPP, transação penal ou suspensão condicional do processo**", "IV. Crimes praticados no "
         "âmbito de **violência doméstica ou familiar**, ou contra a **mulher por razões da condição de sexo feminino**"),
    ]),

    h2("5. Homologação e efeitos"),
    bl("O acordo é **formalizado por escrito** e firmado pelo MP, pelo investigado e por seu **defensor** (§ 3º).",
       "**Homologação** (§ 4º): em **audiência**, o juiz verifica a **voluntariedade**, ouvindo o investigado na presença do defensor, e a **legalidade**.",
       "Se considerar as condições **inadequadas, insuficientes ou abusivas**, o juiz **devolve** os autos ao MP para reformular a proposta (§ 5º); pode "
       "**recusar** a homologação se não atender aos requisitos (§ 7º), devolvendo ao MP para complementar as investigações ou oferecer denúncia (§ 8º).",
       "A **vítima** é intimada da homologação e do eventual descumprimento (§ 9º).",
       "O acordo é executado perante o **juízo da execução penal** (§ 6º).",
       "**Descumprimento**: o MP comunica ao juízo para **rescisão** e posterior **oferecimento de denúncia** (§ 10); o descumprimento pode justificar o não "
       "oferecimento de suspensão condicional do processo (§ 11).",
       "**Cumprimento integral**: o juiz decreta a **extinção da punibilidade** (§ 13). O acordo **não** consta da certidão de antecedentes, salvo para "
       "impedir novo benefício em 5 anos (§ 12).",
       "**Recusa do MP** em propor: o investigado pode requerer a **remessa dos autos ao órgão superior** do MP (§ 14).",
       "A **prescrição** não corre enquanto não cumprido ou não rescindido o acordo (CP, art. 116, IV).",
       "**Retroatividade** (STF, HC 185.913, 2024): cabe ANPP nos processos que estavam em curso quando a Lei 13.964/2019 entrou em vigor, mesmo sem "
       "confissão até então, desde que o pedido seja feito **antes do trânsito em julgado**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Competência do juiz das garantias termina com o oferecimento da denúncia (STF).",
       "Exceções: tribunais, júri, violência doméstica, menor potencial ofensivo.",
       "ANPP: confissão + sem violência ou grave ameaça + pena mínima menor que 4 anos.",
       "Vedações: transação cabível, reincidência, benefício em 5 anos, violência doméstica ou contra a mulher.",
       "Homologação judicial em audiência; cumprimento extingue a punibilidade."),
]

QUIZ = quiz([
    ("C", "O juiz das garantias é responsável pelo controle da legalidade da investigação criminal e pela salvaguarda dos direitos individuais.",
     "Art. 3º-B."),
    ("E", "Segundo o STF, a competência do juiz das garantias cessa com o recebimento da denúncia.", "Cessa com o oferecimento."),
    ("C", "O STF afastou a aplicação do juiz das garantias aos processos do Tribunal do Júri e aos casos de violência doméstica e familiar.",
     "Exceções fixadas em 2023."),
    ("E", "O STF declarou o juiz das garantias facultativo, cabendo a cada tribunal decidir sobre sua implantação.", "É obrigatório."),
    ("C", "O juiz das garantias pode prorrogar o inquérito de investigado preso, uma única vez, por até 15 dias.", "Art. 3º-B, § 2º."),
    ("E", "O juiz das garantias aplica-se às infrações de menor potencial ofensivo.", "Excluídas pelo STF."),
    ("C", "Recebida a denúncia, o juiz da instrução deve reexaminar a necessidade das cautelares em vigor em até 10 dias.", "Art. 3º-C."),
    ("E", "O art. 3º-D do CPP, que impedia o juiz que atuou na investigação de funcionar no processo, foi mantido pelo STF.", "Declarado inconstitucional."),
    ("C", "O ANPP exige confissão formal e circunstanciada da prática da infração.", "Art. 28-A, caput."),
    ("E", "Cabe ANPP em crime praticado com grave ameaça, desde que a pena mínima seja inferior a 4 anos.", "Exige ausência de violência ou grave ameaça."),
    ("C", "Para aferir a pena mínima no ANPP, consideram-se as causas de aumento e de diminuição aplicáveis ao caso.", "Art. 28-A, § 1º."),
    ("E", "O ANPP é direito subjetivo do investigado, devendo o juiz concedê-lo se o MP se recusar.", "Cabe remessa ao órgão superior do MP (§ 14)."),
    ("C", "Não cabe ANPP se for cabível transação penal.", "§ 2º, I."),
    ("E", "O ANPP é cabível nos crimes praticados no âmbito de violência doméstica, desde que sem violência física.", "Vedado (§ 2º, IV)."),
    ("C", "Não cabe ANPP a quem tenha sido beneficiado, nos 5 anos anteriores, por ANPP, transação penal ou suspensão condicional do processo.",
     "§ 2º, III."),
    ("E", "A prestação de serviços à comunidade no ANPP tem duração igual à pena máxima cominada ao crime.", "Pena mínima diminuída de 1/3 a 2/3."),
    ("C", "A homologação do ANPP ocorre em audiência, na qual o juiz verifica a voluntariedade do investigado, na presença do defensor.", "§ 4º."),
    ("E", "Cumprido integralmente o ANPP, o investigado é condenado a pena restritiva de direitos sem reincidência.",
     "Extingue-se a punibilidade (§ 13)."),
    ("C", "Descumprido o ANPP, o MP deve comunicar ao juízo para rescisão do acordo e posterior oferecimento de denúncia.", "§ 10."),
    ("E", "Segundo o STF, o ANPP não pode ser aplicado a processos iniciados antes da Lei 13.964/2019.",
     "Cabe, se pedido antes do trânsito em julgado (HC 185.913)."),
], 20)

SOURCES = ["CPP, arts. 3º-A a 3º-F e 28-A; CP, art. 116, IV; STF: ADIs 6298, 6299, 6300 e 6305 (2023) e HC 185.913 (2024); CNJ, Resolução 562/2024.", SRC_A]
