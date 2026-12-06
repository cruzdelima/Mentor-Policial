# -- coding: utf-8 --
"""Direito Processual Penal · Sujeitos do processo e comunicação dos atos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:sujeitos-do-processo-e-comunicacao-dos-atos"

MATERIAL = material(
    "dpp-sujeitos-02", "DPP", TOPIC, "aprofundado",
    "Sujeitos do processo e comunicação dos atos", "Direito Processual Penal · Sujeitos e comunicação dos atos",
    "dpp_sujeitos_aprofundado", "DPP_Sujeitos_Comunicacao_Atos_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 251 a 372",
    ["Sujeitos do processo e", "comunicação dos atos"],
    ["Juiz (impedimento e suspeição), Ministério Público, acusado e defensor, assistente de acusação, citação",
     "e intimações, com súmulas do STF e do STJ e 20 questões no estilo Cebraspe."],
    [("01", "Juiz", "impedimento x suspeição"),
     ("02", "Ministério Público", "funções e Súmula 234 do STJ"),
     ("03", "Acusado e defensor", "defesa técnica obrigatória"),
     ("04", "Assistente de acusação", "quem pode, quando e o que faz"),
     ("05", "Citação", "pessoal, hora certa, edital e art. 366"),
     ("06", "Intimações e prazos", "Súmula 710 do STF"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sujeitos do processo e comunicação dos atos — Direito Processual Penal",
    "Base: CPP, arts. 251 a 273, 351 a 372 e 798; súmulas do STF e do STJ.", 90)

THEORY = [
    exam("Como estudar este material",
         "As questões mais comuns: diferença entre **impedimento** (fatos **objetivos** ligados ao processo, art. 252) e **suspeição** (vínculos **subjetivos** "
         "com as partes, art. 254); **Súmula 234 do STJ**; poderes do **assistente**; espécies de **citação** e o **art. 366** (edital + não comparecimento = "
         "suspensão do processo **e** da prescrição); contagem do prazo **da intimação** (Súmula 710 do STF)."),

    h2("1. Juiz: impedimento e suspeição"),
    tb(["Impedimento (art. 252)", "Suspeição (art. 254)"], [0.5, 0.5], [
        ("Cônjuge ou parente até o **3º grau** atuou no processo como defensor, MP, autoridade policial, auxiliar ou perito",
         "For **amigo íntimo ou inimigo capital** de qualquer das partes"),
        ("O próprio juiz atuou nessas funções ou foi **testemunha**", "Ele, cônjuge, ascendente ou descendente responder a processo por **fato análogo**"),
        ("Atuou como juiz de **outra instância**, pronunciando-se sobre a questão", "Tiver **aconselhado** qualquer das partes"),
        ("Ele, cônjuge ou parente até o 3º grau for **parte** ou **diretamente interessado**", "For **credor ou devedor**, tutor ou curador de qualquer das partes"),
    ]),
    bl("Nos **juízos coletivos**, não podem servir no mesmo processo juízes **parentes** entre si até o 3º grau (art. 253).",
       "A suspeição **não** será declarada nem reconhecida quando a parte **injuriar o juiz** ou **de propósito der motivo** para criá-la (art. 256).",
       "As regras de impedimento e suspeição aplicam-se, no que couber, aos **membros do MP** (art. 258), aos **peritos** e **intérpretes** e aos "
       "**serventuários**."),

    h2("2. Ministério Público (arts. 257 e 258)"),
    bl("Cabe ao MP **promover, privativamente, a ação penal pública** e **fiscalizar a execução da lei** (art. 257).",
       "Os órgãos do MP não funcionam nos processos em que o juiz ou qualquer das partes for seu **cônjuge** ou **parente** até o 3º grau (art. 258)."),
    key("Súmula 234 do STJ",
        "A **participação** de membro do MP na **fase investigatória** criminal **não acarreta** o seu impedimento ou suspeição para o oferecimento da denúncia."),

    h2("3. Acusado e defensor (arts. 259 a 267)"),
    bl("A impossibilidade de identificar o acusado pelo **verdadeiro nome** não retarda a ação penal quando **certa a identidade física** (art. 259).",
       "**Nenhum acusado, ainda que ausente ou foragido**, será processado ou julgado **sem defensor** (art. 261). A defesa do defensor público ou dativo deve ser "
       "sempre exercida por **manifestação fundamentada**.",
       "Se o acusado não tiver defensor, o juiz **nomeia** um, ressalvado o direito de, a todo tempo, **nomear outro de sua confiança** ou **defender-se "
       "sozinho**, se tiver habilitação (art. 263). O acusado que **não for pobre** paga os honorários do dativo.",
       "O defensor **não pode abandonar** o processo sem **justo motivo**, previamente comunicado ao juiz, sob pena de responder por **infração disciplinar** "
       "perante o órgão correicional competente (art. 265, redação da Lei 14.752/2023).",
       "A constituição de defensor **independe de procuração** se o acusado o indicar no **interrogatório** (art. 266).",
       "O STF declarou **não recepcionada** a **condução coercitiva** do investigado ou réu para **interrogatório** (ADPFs 395 e 444)."),
    key("Súmula 523 do STF",
        "No processo penal, a **falta** da defesa constitui nulidade **absoluta**, mas a sua **deficiência** só o anulará se houver **prova de prejuízo** para o réu."),

    h2("4. Assistente de acusação (arts. 268 a 273)"),
    bl("Pode intervir como assistente do MP, **na ação penal pública**, o **ofendido** ou seu representante legal ou, na falta, o **cônjuge, ascendente, "
       "descendente ou irmão** (art. 268 c/c art. 31).",
       "É admitido **enquanto não passar em julgado** a sentença e recebe a causa **no estado em que se achar** (art. 269). **Não** cabe na fase de inquérito.",
       "O **corréu** no mesmo processo **não pode** intervir como assistente (art. 270).",
       "Pode **propor meios de prova**, **fazer perguntas** às testemunhas, **participar do debate oral** e **arrazoar os recursos** interpostos pelo MP ou por "
       "ele próprio (art. 271).",
       "O MP é ouvido sobre a admissão; **do despacho que admitir ou não o assistente, não cabe recurso** (art. 273).",
       "Pode **apelar supletivamente** se o MP não apelar (art. 598): para o ofendido **não habilitado**, o prazo é de **15 dias** e corre do dia em que **terminar o prazo do MP** (Súmula 448 do STF); para o "
       "assistente **já habilitado**, a jurisprudência aplica o prazo comum de **5 dias**."),

    h2("5. Citação (arts. 351 a 369)"),
    tb(["Espécie", "Regra"], [0.27, 0.73], [
        ("**Pessoal (mandado)**", "Regra (art. 351). Fora da jurisdição do juiz: **carta precatória** (art. 353). **Militar**: por intermédio do **chefe do serviço** (art. 358). "
         "**Preso**: sempre **pessoalmente** (art. 360)"),
        ("**Por hora certa**", "Quando o acusado **se oculta** para não ser citado (art. 362). Se não comparecer, nomeia-se **defensor dativo**. O STF julgou o instituto "
         "**constitucional** (Tema 613)"),
        ("**Por edital**", "Acusado **não encontrado**: prazo de **15 dias** (art. 361)"),
        ("**Carta rogatória**", "Acusado no **estrangeiro**, em lugar sabido: **suspende a prescrição** até o cumprimento (art. 368)"),
    ]),
    key("Art. 366: citação por edital sem comparecimento",
        "Se o acusado, citado por **edital**, **não comparecer nem constituir advogado**, ficam **suspensos o processo e o prazo prescricional**. O juiz pode "
        "determinar a **produção antecipada de provas urgentes** e, se for o caso, decretar a **preventiva** (art. 312). A suspensão da prescrição é regulada "
        "pelo **máximo da pena** cominada (Súmula 415 do STJ), e a antecipação de provas exige **fundamentação concreta**, não bastando o mero decurso do "
        "tempo (Súmula 455 do STJ)."),
    bl("É **nula** a citação por edital de réu **preso na mesma unidade da Federação** em que o juiz exerce a jurisdição (Súmula 351 do STF).",
       "Não é nula a citação por edital que indica o **dispositivo da lei penal**, embora não transcreva a denúncia (Súmula 366 do STF).",
       "O processo segue **sem a presença** do acusado que, citado ou intimado **pessoalmente**, deixar de comparecer sem motivo justificado ou mudar de "
       "residência sem comunicar o novo endereço (art. 367)."),

    h2("6. Intimações e prazos (arts. 370 a 372 e 798)"),
    bl("A intimação do **defensor constituído**, do advogado do querelante e do **assistente** faz-se por **publicação** no órgão oficial, com o **nome do "
       "acusado**, sob pena de nulidade (art. 370, § 1º).",
       "A intimação do **MP** e do **defensor nomeado** (dativo) é **pessoal** (art. 370, § 4º). A Defensoria Pública também tem intimação pessoal (LC 80/1994).",
       "Os prazos são **contínuos e peremptórios**, não se interrompendo por férias, domingo ou feriado; **não se computa o dia do começo**, incluindo-se o do "
       "vencimento (art. 798)."),
    key("Súmula 710 do STF",
        "No processo penal, contam-se os prazos da **data da intimação**, e **não da juntada** aos autos do mandado ou da carta precatória ou de ordem."),
    trap("Pegadinha: precatória",
         "Intimada a defesa da **expedição** da carta precatória, é **desnecessária** a intimação da data da audiência no juízo deprecado (Súmula 273 do STJ). "
         "A falta de intimação da expedição gera nulidade **relativa** (Súmula 155 do STF)."),

    h2("7. Como o Cebraspe cobra"),
    bl("Juiz que foi **testemunha** no processo: **impedido**. Amigo íntimo da parte: **suspeito**.",
       "MP que atuou na investigação **pode** oferecer a denúncia (Súmula 234 do STJ).",
       "Assistente: só na **ação pública**, após o recebimento e até o trânsito; decisão sobre a admissão é **irrecorrível**.",
       "Edital + não comparecimento + sem advogado: suspende processo **e** prescrição.",
       "Réu preso: citação **pessoal**.",
       "Prazo conta da **intimação**, não da juntada."),
]

QUIZ = quiz([
    ("C", "O juiz que tiver servido como testemunha no processo está impedido de nele exercer a jurisdição.", "Art. 252, II."),
    ("E", "A amizade íntima entre o juiz e o réu é causa de impedimento.", "É causa de suspeição (art. 254, I)."),
    ("C", "Não se reconhece a suspeição quando a parte, de propósito, der motivo para criá-la.", "Art. 256."),
    ("E", "O membro do MP que participou da investigação criminal fica impedido de oferecer a denúncia.", "Súmula 234 do STJ."),
    ("C", "Nenhum acusado, ainda que ausente ou foragido, será processado ou julgado sem defensor.", "Art. 261."),
    ("E", "No processo penal, a deficiência da defesa constitui nulidade absoluta, independentemente de prejuízo.", "Súmula 523 do STF: só se houver prova de prejuízo."),
    ("C", "A constituição de defensor independe de instrumento de mandato se o acusado o indicar por ocasião do interrogatório.", "Art. 266."),
    ("E", "O acusado que tenha habilitação técnica não pode defender-se a si mesmo no processo penal.", "Pode (art. 263)."),
    ("C", "O corréu no mesmo processo não poderá intervir como assistente do Ministério Público.", "Art. 270."),
    ("E", "O assistente de acusação pode ser admitido durante o inquérito policial.", "Só na ação penal, até o trânsito em julgado (art. 269)."),
    ("C", "Do despacho que admitir ou não o assistente não cabe recurso.", "Art. 273."),
    ("E", "O prazo do assistente não habilitado para apelar supletivamente é de cinco dias, contados da intimação da sentença.",
     "Quinze dias, a partir do término do prazo do MP (art. 598; Súmula 448 do STF)."),
    ("C", "O réu preso deve ser citado pessoalmente.", "Art. 360."),
    ("E", "O militar é citado por edital publicado no boletim da unidade.", "Por intermédio do chefe do respectivo serviço (art. 358)."),
    ("C", "Verificando que o réu se oculta para não ser citado, o oficial de justiça certificará a ocorrência e procederá à citação com hora certa.", "Art. 362."),
    ("E", "O prazo da citação por edital é de trinta dias.", "Quinze dias (art. 361)."),
    ("C", "Citado por edital, se o acusado não comparecer nem constituir advogado, ficarão suspensos o processo e o curso do prazo prescricional.", "Art. 366."),
    ("E", "O período de suspensão do prazo prescricional do art. 366 é indeterminado, segundo a jurisprudência do STJ.", "Regula-se pelo máximo da pena cominada (Súmula 415)."),
    ("C", "É nula a citação por edital de réu preso na mesma unidade da Federação em que o juiz exerce a sua jurisdição.", "Súmula 351 do STF."),
    ("E", "No processo penal, os prazos contam-se da juntada aos autos do mandado de intimação cumprido.", "Da data da intimação (Súmula 710 do STF)."),
], 20)

SOURCES = ["CPP, arts. 251 a 273, 351 a 372, 598 e 798; Lei 14.752/2023.",
           "Súmulas 155, 351, 366, 448, 523 e 710 do STF; Súmulas 234, 273, 415 e 455 do STJ; ADPFs 395 e 444.", SRC_A]
