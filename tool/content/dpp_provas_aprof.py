# -- coding: utf-8 --
"""Direito Processual Penal · Provas — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-04"

MATERIAL = material(
    "dpp-provas-02", "DPP", TOPIC, "aprofundado",
    "Provas", "Direito Processual Penal · Provas",
    "dpp_provas_aprofundado", "DPP_Provas_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 155 a 250",
    ["Provas no", "processo penal"],
    ["Teoria geral, ônus e valoração, provas ilícitas, cadeia de custódia, perícias, interrogatório, confissão,",
     "testemunhas, reconhecimento e indícios, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Teoria geral", "sistemas de valoração, ônus e o art. 155"),
     ("02", "Provas ilícitas", "art. 157, derivadas e exceções"),
     ("03", "Cadeia de custódia e perícias", "arts. 158 a 184"),
     ("04", "Interrogatório e confissão", "silêncio, defensor, videoconferência"),
     ("05", "Testemunhas e reconhecimento", "compromisso, recusa, proibição e art. 226"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Prova — Direito Processual Penal",
    "Base: CPP, arts. 155 a 239 (Leis 11.690/2008, 11.719/2008 e 13.964/2019); CF, art. 5º, LVI; jurisprudência do STF e do STJ.", 150)

THEORY = [
    exam("Como estudar este material",
         "Provas é um dos assuntos mais extensos e cobrados. O Cebraspe pergunta: o juiz pode condenar só com o inquérito? A confissão supre o exame de "
         "corpo de delito? Quem pode recusar-se a depor? O que é prova derivada da ilícita? Quais as etapas da **cadeia de custódia**? Responda cada "
         "pergunta com o artigo na ponta da língua."),

    h2("1. Teoria geral"),
    bl("**Sistema de valoração**: o CPP adota o **livre convencimento motivado** (persuasão racional): o juiz forma sua convicção pela **livre apreciação "
       "da prova produzida em contraditório judicial**, com fundamentação (art. 155). No **júri**, vigora a **íntima convicção** dos jurados. Resquício de "
       "prova tarifada: quanto ao **estado das pessoas**, observam-se as restrições da lei civil (art. 155, parágrafo único: casamento prova-se por "
       "certidão).",
       "**Elementos informativos** (colhidos no inquérito) x **provas** (produzidas em contraditório): o juiz **não** pode condenar **exclusivamente** com "
       "base nos elementos informativos, **ressalvadas** as provas **cautelares**, **não repetíveis** e **antecipadas**.",
       "**Ônus da prova** (art. 156): incumbe a **quem alegar**. Na prática, a acusação prova o fato e a autoria; a defesa, as excludentes que alega. "
       "Na dúvida, absolve-se.",
       "O juiz pode, de ofício, ordenar a **produção antecipada** de provas urgentes e relevantes, mesmo antes da ação, e determinar diligências para "
       "dirimir dúvida (art. 156, I e II), observada a estrutura acusatória (art. 3º-A).",
       "Não dependem de prova: fatos **notórios**, **axiomáticos** (evidentes), **inúteis** e **presunções legais**. O **direito** em regra não se prova, "
       "salvo o municipal, estadual, estrangeiro ou consuetudinário.",
       "**Prova emprestada**: admitida, desde que observado o contraditório no processo de destino."),

    h2("2. Provas ilícitas"),
    key("Art. 157 do CPP",
        "São **inadmissíveis**, devendo ser **desentranhadas** do processo, as provas ilícitas, assim entendidas as obtidas em violação a normas "
        "constitucionais ou legais."),
    bl("**Ilícitas por derivação** (§ 1º): também inadmissíveis (teoria dos **frutos da árvore envenenada**), **salvo** quando não evidenciado o **nexo "
       "de causalidade** ou quando puderem ser obtidas por **fonte independente**.",
       "**Fonte independente** (§ 2º): aquela que, por si só, seguindo os trâmites típicos da investigação, seria capaz de conduzir ao fato (a doutrina "
       "aproxima a definição legal da **descoberta inevitável**).",
       "Preclusa a decisão de desentranhamento, a prova ilícita será **inutilizada** por decisão judicial, facultado às partes acompanhar (§ 3º).",
       "O § 5º (o juiz que conhecesse a prova inadmissível não poderia sentenciar) foi declarado **inconstitucional** pelo STF (ADI 6298 e outras).",
       "A prova ilícita **pode** ser usada em favor do réu, para provar sua inocência (proporcionalidade pro reo).",
       "Exemplos de ilicitude: confissão sob tortura; interceptação sem ordem judicial; ingresso em domicílio sem fundadas razões; acesso a dados do "
       "celular apreendido **sem autorização** judicial (salvo consentimento); gravação clandestina por **terceiro**. A **gravação ambiental feita por um "
       "dos interlocutores**, sem conhecimento do outro, é, em regra, **lícita** (STF, Tema 237)."),

    h2("3. Cadeia de custódia e perícias"),
    p("**Cadeia de custódia** (art. 158-A) é o conjunto de procedimentos para manter e documentar a **história cronológica** do vestígio coletado, "
      "para rastrear sua posse e manuseio desde o reconhecimento até o descarte. Começa com a **preservação do local** ou com procedimentos policiais ou "
      "periciais em que se detecte o vestígio. O agente público que reconhecer um vestígio é responsável por sua preservação."),
    tb(["Etapas (art. 158-B)", ""], [0.5, 0.5], [
        ("1. **Reconhecimento**", "6. **Transporte**"),
        ("2. **Isolamento**", "7. **Recebimento**"),
        ("3. **Fixação**", "8. **Processamento**"),
        ("4. **Coleta**", "9. **Armazenamento**"),
        ("5. **Acondicionamento**", "10. **Descarte**"),
    ]),
    bl("A coleta deve ser feita **preferencialmente por perito oficial** (art. 158-C). É **proibida** a entrada em locais isolados e a remoção de vestígios "
       "**antes da liberação** pelo perito, configurando **fraude processual** a violação.",
       "**Exame de corpo de delito** (art. 158): **indispensável** quando a infração deixar **vestígios**, direto ou indireto, **não podendo supri-lo a "
       "confissão**. Se os vestígios desaparecerem, a **prova testemunhal** pode suprir a falta (art. 167). Prioridade: violência doméstica contra a "
       "mulher e violência contra criança, adolescente, idoso ou pessoa com deficiência.",
       "**Perito** (art. 159): **um perito oficial** com diploma superior; na falta, **duas pessoas idôneas** com diploma superior, preferencialmente na "
       "área. As partes podem formular quesitos e indicar **assistente técnico**, que atua **após** a admissão pelo juiz e a conclusão dos exames.",
       "O laudo é elaborado em até **10 dias** (prorrogável) (art. 160). O juiz **não fica adstrito** ao laudo, podendo aceitá-lo ou rejeitá-lo, no todo "
       "ou em parte (art. 182).",
       "**Necropsia** (autópsia): pelo menos **6 horas** depois do óbito, salvo evidência de morte (art. 162)."),

    h2("4. Interrogatório e confissão"),
    bl("**Interrogatório** (arts. 185 a 196): é **meio de defesa** e de prova. Exige a **presença de defensor**, com direito a **entrevista reservada** "
       "prévia. É o **último ato** da instrução (art. 400).",
       "O acusado será informado do **direito de permanecer calado**, que **não importa confissão** nem pode ser interpretado em prejuízo da defesa "
       "(art. 186). Na qualificação (identificação pessoal), a doutrina majoritária entende que não há direito de mentir.",
       "**Videoconferência** (art. 185, § 2º): **excepcional**, por decisão fundamentada, para prevenir risco à segurança, viabilizar a participação de réu "
       "com dificuldade de comparecimento, impedir a influência sobre testemunhas ou responder a gravíssima questão de ordem pública. As partes são "
       "intimadas com **10 dias** de antecedência.",
       "**Confissão** (arts. 197 a 200): valorada em confronto com as demais provas; é **divisível** (o juiz pode aceitar parte) e **retratável**. A "
       "confissão **não supre** o exame de corpo de delito.",
       "**Ofendido** (art. 201): não presta compromisso; pode ser conduzido coercitivamente se não comparecer sem motivo justo; deve ser comunicado dos "
       "atos relativos ao ingresso e saída do acusado da prisão."),

    h2("5. Testemunhas, reconhecimento e outros meios"),
    bl("**Toda pessoa** pode ser testemunha (art. 202). A testemunha presta **compromisso** de dizer a verdade (falso testemunho, CP, art. 342).",
       "**Podem recusar-se** a depor (art. 206): ascendente, descendente, afim em linha reta, cônjuge (ainda que separado) e companheiro, irmão, pai, mãe "
       "ou filho adotivo do acusado, **salvo** quando não for possível, por outro modo, obter a prova. Nesse caso, depõem **sem compromisso** (art. 208), "
       "assim como os doentes mentais e os **menores de 14 anos** (informantes).",
       "**Proibidas** de depor (art. 207): as pessoas que, em razão de **função, ministério, ofício ou profissão**, devam guardar segredo (padre, "
       "advogado, médico), **salvo** se, **desobrigadas** pela parte interessada, **quiserem** dar seu testemunho.",
       "Número máximo: **8** no procedimento ordinário, **5** no sumário, **3** no sumaríssimo; no júri, **8** na primeira fase e **5** em plenário.",
       "**Inquirição direta** (art. 212): as partes perguntam **diretamente** à testemunha; o juiz complementa. Primeiro pergunta quem arrolou.",
       "Testemunha que se recusar a comparecer sem justo motivo pode ser **conduzida coercitivamente**, pagar multa e responder por desobediência (art. 218).",
       "**Reconhecimento de pessoas** (art. 226): a pessoa descreve o suspeito; este é colocado, se possível, **ao lado de outras** com semelhança; lavra-se "
       "auto. O STJ (HC 598.886, 2020) passou a exigir a **observância** do procedimento: o reconhecimento irregular, inclusive o **fotográfico**, não "
       "serve sozinho para a condenação.",
       "**Acareação** (art. 229): confronto entre pessoas com declarações divergentes.",
       "**Indício** (art. 239): circunstância conhecida e provada que, relacionada ao fato, autoriza concluir pela existência de outras circunstâncias. "
       "Pode fundamentar condenação, se o conjunto for coeso."),

    h2("6. Como o Cebraspe cobra"),
    bl("Art. 155: não condena só com o inquérito, salvo cautelares, não repetíveis e antecipadas.",
       "Confissão não supre exame de corpo de delito; testemunhal supre se os vestígios sumiram.",
       "Derivadas são ilícitas, salvo nexo ausente e fonte independente.",
       "Parentes podem recusar-se; quem tem sigilo profissional é proibido, salvo desobrigado e querendo.",
       "Cadeia de custódia: 10 etapas, coleta preferencial por perito oficial."),
]

QUIZ = quiz([
    ("C", "O juiz não pode fundamentar sua decisão exclusivamente nos elementos informativos colhidos na investigação, ressalvadas as provas "
     "cautelares, não repetíveis e antecipadas.", "Art. 155."),
    ("E", "Quando a infração deixar vestígios, a confissão do acusado poderá suprir o exame de corpo de delito.", "Art. 158: não pode supri-lo."),
    ("C", "Não sendo possível o exame de corpo de delito por haverem desaparecido os vestígios, a prova testemunhal poderá suprir-lhe a falta.", "Art. 167."),
    ("E", "As provas derivadas das ilícitas são sempre admissíveis, desde que lícito o meio empregado para obtê-las.",
     "Inadmissíveis, salvo nexo ausente ou fonte independente."),
    ("C", "A gravação de conversa feita por um dos interlocutores, sem o conhecimento do outro, é, em regra, prova lícita.", "STF, Tema 237."),
    ("E", "O STF manteve a regra segundo a qual o juiz que conhecer do conteúdo de prova declarada inadmissível não poderá proferir a sentença.",
     "O § 5º do art. 157 foi declarado inconstitucional."),
    ("C", "A cadeia de custódia compreende o rastreamento do vestígio desde o seu reconhecimento até o descarte.", "Art. 158-A."),
    ("E", "O exame de corpo de delito exige, obrigatoriamente, dois peritos oficiais.", "Basta um perito oficial."),
    ("C", "O juiz não ficará adstrito ao laudo pericial, podendo aceitá-lo ou rejeitá-lo, no todo ou em parte.", "Art. 182."),
    ("E", "O silêncio do acusado no interrogatório pode ser considerado pelo juiz como indício de culpa.", "Art. 186, parágrafo único."),
    ("C", "O interrogatório por videoconferência é medida excepcional, condicionada a decisão fundamentada.", "Art. 185, § 2º."),
    ("E", "A confissão é indivisível e irretratável.", "É divisível e retratável (art. 200)."),
    ("C", "O irmão do acusado pode recusar-se a depor, salvo quando não for possível, por outro modo, obter a prova do fato.", "Art. 206."),
    ("E", "O advogado, ainda que desobrigado pelo cliente, está proibido de depor sobre fatos de que soube em razão da profissão.",
     "Desobrigado, pode depor se quiser (art. 207)."),
    ("C", "Os menores de 14 anos são ouvidos sem prestar o compromisso de dizer a verdade.", "Art. 208."),
    ("E", "No procedimento comum ordinário, cada parte pode arrolar até 5 testemunhas.", "Até 8; 5 é no sumário."),
    ("C", "Na audiência, as perguntas são formuladas pelas partes diretamente à testemunha, cabendo ao juiz complementar a inquirição.", "Art. 212."),
    ("E", "Segundo o STJ, o reconhecimento fotográfico feito na delegacia, ainda que em desacordo com o art. 226 do CPP, basta para fundamentar a "
     "condenação.", "Não basta sozinho (HC 598.886)."),
    ("C", "É vedada a entrada em local isolado e a remoção de vestígios antes da liberação pelo perito responsável.", "Art. 158-C, § 2º."),
    ("E", "O interrogatório do réu é o primeiro ato da audiência de instrução e julgamento.", "É o último (art. 400)."),
], 20)

SOURCES = ["CPP, arts. 155 a 239 e 400; CF, art. 5º, LVI e LXIII; STF: ADI 6298 e outras (art. 157, § 5º), Tema 237 (RE 583.937); STJ, HC 598.886.", SRC_A]
