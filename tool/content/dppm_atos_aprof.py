# -- coding: utf-8 --
"""Direito Processual Penal Militar · Citação, intimação e atos probatórios — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:citacao-intimacao-e-atos-probatorios-no-cppm"

MATERIAL = material(
    "dppm-atos-02", "DPPM", TOPIC, "aprofundado",
    "Citação, intimação e atos probatórios", "Direito Processual Penal Militar · Comunicação dos atos e provas",
    "processual_penal_militar_atos_aprofundado", "Processual_Penal_Militar_Citacao_Provas_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 277 a 383",
    ["Citação, intimação", "e atos probatórios"],
    ["Formas de citação, edital, intimação e revelia; regras gerais da prova, interrogatório, confissão,",
     "perícias, testemunhas, acareação, reconhecimento, documentos e indícios, com 20 questões no estilo Cebraspe."],
    [("01", "Comunicação dos atos", "citação, intimação, notificação e revelia"),
     ("02", "Teoria da prova", "admissibilidade, ônus e livre convicção"),
     ("03", "Interrogatório e confissão", "regras do CPPM e a leitura constitucional"),
     ("04", "Perícias e testemunhas", "corpo de delito, dois peritos, compromisso e dispensas"),
     ("05", "Outras provas", "acareação, reconhecimento, documentos e indícios"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Citação, intimação e atos probatórios no CPPM — Direito Processual Penal Militar",
    "Base: CPPM, arts. 277 a 383; CF, art. 5º, LVI e LXIII; STF, HC 127.900.", 105)

THEORY = [
    exam("Como estudar este material",
         "Combine a **letra do CPPM** com a **leitura constitucional**: alguns artigos foram superados pela CF/1988 (o silêncio **não** prejudica o réu) e "
         "pelo **STF** (o interrogatório vai para o **final** da instrução). A banca cobra a **citação do militar por requisição**, a **revelia**, a "
         "**indispensabilidade do exame de corpo de delito**, os **dois peritos** e quem **não presta compromisso** como testemunha."),

    h2("1. Citação, intimação e notificação (arts. 277 a 293)"),
    p("**Citação** chama o acusado a juízo para se defender; **intimação** dá ciência de ato já praticado; **notificação** convoca para ato futuro."),
    tb(["Forma de citação (art. 277)", "Quando se usa"], [0.3, 0.7], [
        ("**Mandado**", "Acusado na **sede do juízo**: entregue pelo oficial de justiça"),
        ("**Precatória**", "Acusado **fora** da sede do juízo"),
        ("**Requisição**", "Acusado **militar em atividade**: requisita-se a apresentação à autoridade sob cujo comando ele serve"),
        ("**Correio**", "Por carta, nos casos previstos no Código"),
        ("**Edital**", "Acusado que se **oculta**, está em **lugar incerto ou não sabido** ou não é encontrado após **duas tentativas** em dias diferentes"),
    ]),
    bl("As intimações podem ser feitas pelo **escrivão**, inclusive por **carta, telegrama ou telefone** (art. 288), com antecedência mínima de **24 horas** "
       "do ato (art. 291).",
       "O **comparecimento** do acusado **sana** a falta ou nulidade da citação ou intimação (art. 503).",
       "**Revelia** (art. 292): o processo **segue** sem o acusado que, citado, intimado ou notificado, **deixa de comparecer sem motivo justificado**."),
    trap("Pegadinha: revelia no CPPM",
         "No CPPM, o acusado **citado** que não comparece sem justificativa é **revel** e o processo **prossegue**, com defensor (ninguém é julgado sem "
         "defensor, art. 71)."),

    h2("2. Regras gerais da prova (arts. 294 a 301)"),
    tb(["Regra", "Conteúdo"], [0.27, 0.73], [
        ("**Admissibilidade** (art. 295)", "Admite-se **qualquer prova**, desde que não atente contra a **moral**, a **saúde** ou a **segurança** individual ou "
         "coletiva, ou contra a **hierarquia ou a disciplina** militares"),
        ("**Provas ilícitas**", "São **inadmissíveis** as obtidas por meios ilícitos (CF, art. 5º, LVI); o CPPM já vedava a **correspondência obtida por meios "
         "criminosos** (art. 375)"),
        ("**Ônus** (art. 296)", "Cabe a **quem alega**; o juiz pode determinar diligências **de ofício** para esclarecer dúvida"),
        ("**Avaliação** (art. 297)", "O juiz forma sua convicção pela **livre apreciação** do conjunto das provas"),
    ]),

    h2("3. Interrogatório e confissão"),
    tb(["Tema", "Letra do CPPM", "Leitura atual"], [0.2, 0.42, 0.38], [
        ("**Momento**", "Qualificação e interrogatório **logo após** o recebimento da denúncia (art. 302)", "O **STF** (HC 127.900, 2016) mandou aplicar o art. 400 "
         "do CPP: o interrogatório é o **último ato** da instrução"),
        ("**Quem pergunta**", "Feito **pelo juiz**, sem intervenção das partes (art. 303)", "Garante-se a participação da defesa técnica"),
        ("**Silêncio**", "Pode ser interpretado **em prejuízo** da defesa (art. 305)", "**Não recepcionado**: o silêncio é direito e **não prejudica** o réu "
         "(CF, art. 5º, LXIII)"),
    ]),
    h3("Confissão (arts. 307 a 310)"),
    bl("Para valer como prova, deve ser feita perante **autoridade competente**, ser **livre**, **espontânea**, **expressa**, versar sobre o **fato principal**, "
       "ser **verossímil** e **compatível** com as demais provas (art. 307).",
       "O **silêncio não importa confissão** (art. 308).",
       "A confissão é **retratável** e **divisível** (art. 309).",
       "A confissão **não supre** o exame de corpo de delito (art. 328)."),

    h2("4. Perícias e testemunhas"),
    h3("Perícias (arts. 314 a 346)"),
    bl("Feitas por **dois peritos**, sempre que possível (art. 318), de preferência **oficiais da ativa** com habilitação técnica (art. 48).",
       "O juiz **não fica adstrito** ao laudo e pode aceitá-lo ou rejeitá-lo, no todo ou em parte (art. 326).",
       "Quando a infração deixa **vestígios**, o **exame de corpo de delito**, direto ou indireto, é **indispensável**, e a **confissão não o supre** (art. 328).",
       "A **autópsia** é feita pelo menos **6 horas** depois do óbito, salvo se os peritos atestarem a evidência da morte (art. 334).",
       "Não pode ser perito o **menor de 21 anos** (art. 52)."),
    h3("Testemunhas (arts. 347 a 364)"),
    tb(["Tema", "Regra"], [0.27, 0.73], [
        ("**Dever de comparecer**", "Obrigatório; a falta **injustificada** gera **condução coercitiva** e multa (art. 347)"),
        ("**Militar testemunha**", "É **requisitado** à autoridade sob cujo comando serve"),
        ("**Prerrogativa** (art. 350)", "Altas autoridades e os enfermos podem ser ouvidos em **local, dia e hora** ajustados"),
        ("**Podem recusar-se** (art. 354)", "**Ascendente, descendente, afim em linha reta, cônjuge e irmão** do acusado e quem com ele tenha vínculo de **adoção**, "
         "**salvo** se não for possível obter a prova de outro modo"),
        ("**Sem compromisso** (art. 352, § 2º)", "Os **doentes mentais**, os **menores de 14 anos** e os parentes do art. 354"),
        ("**Proibidos de depor** (art. 355)", "Os que devem guardar **sigilo** em razão de função, ministério, ofício ou profissão, **salvo** se desobrigados pela "
         "parte interessada e quiserem depor"),
        ("**Número**", "Acusação: até **6** (art. 77, *h*); defesa: até **3** por acusado (art. 417, § 2º)"),
    ]),

    h2("5. Acareação, reconhecimento, documentos e indícios"),
    tb(["Prova", "Regra"], [0.22, 0.78], [
        ("**Acareação** (arts. 365 a 367)", "Entre acusados, testemunhas e ofendidos, quando **divergirem** em declarações sobre fatos ou circunstâncias **relevantes**"),
        ("**Reconhecimento** (arts. 368 a 370)", "A pessoa descreve antes quem vai reconhecer; o reconhecido é colocado ao lado de outras **semelhantes**; havendo "
         "vários reconhecedores, cada um faz a prova **em separado**"),
        ("**Documentos** (arts. 371 a 381)", "Documento **público** goza de **presunção de veracidade** (art. 372); **não se admite** carta obtida por **meios "
         "criminosos** (art. 375)"),
        ("**Indícios** (arts. 382 e 383)", "Circunstância **conhecida e provada** que, por indução, leva a concluir a existência de outra. Exige **relação de "
         "causalidade** com o fato e **concordância** com as demais provas"),
    ]),
    nt("O **ofendido** é ouvido sobre as circunstâncias da infração e não é obrigado a responder perguntas que possam **incriminá-lo** (arts. 311 a 313)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Militar em atividade: citado por **requisição**.",
       "Edital: acusado oculto, em lugar incerto ou após **duas tentativas**.",
       "Citado que não comparece: **revelia**, processo **segue**.",
       "Silêncio: **não** prejudica (art. 305 não recepcionado); interrogatório: **último ato** (HC 127.900).",
       "Confissão: **retratável e divisível**; **não supre** o corpo de delito.",
       "Perícia: **dois peritos**; juiz **não** fica preso ao laudo.",
       "Sem compromisso: **menor de 14**, doente mental e parentes."),
]

QUIZ = quiz([
    ("C", "A citação do acusado militar em situação de atividade faz-se por requisição à autoridade sob cujo comando ele serve.", "Art. 277, III."),
    ("E", "A citação por edital é cabível na primeira vez em que o oficial de justiça não encontra o acusado.",
     "Exige que o acusado se oculte, esteja em lugar incerto ou não seja encontrado após duas tentativas em dias diferentes (art. 277)."),
    ("C", "O processo seguirá à revelia do acusado que, citado, deixar de comparecer sem motivo justificado.", "Art. 292."),
    ("E", "No processo penal militar, a prova que atente contra a hierarquia ou a disciplina militares é admitida, desde que lícita.",
     "O art. 295 a exclui expressamente."),
    ("C", "O juiz forma sua convicção pela livre apreciação do conjunto das provas.", "Art. 297."),
    ("E", "Segundo o STF, no processo penal militar o interrogatório do acusado deve ocorrer no início da instrução, como determina o CPPM.",
     "O STF (HC 127.900) aplicou o art. 400 do CPP: o interrogatório é o último ato da instrução."),
    ("C", "O silêncio do acusado não importa confissão.", "Art. 308."),
    ("E", "A confissão no processo penal militar é irretratável.", "É retratável e divisível (art. 309)."),
    ("C", "Quando a infração deixar vestígios, o exame de corpo de delito é indispensável, não podendo supri-lo a confissão do acusado.", "Art. 328."),
    ("E", "O juiz fica vinculado às conclusões do laudo pericial.", "Não fica adstrito ao laudo (art. 326)."),
    ("C", "No processo penal militar, a perícia é feita por dois peritos, sempre que possível.", "Art. 318."),
    ("E", "O menor de dezoito anos não pode ser ouvido como testemunha no processo penal militar.",
     "Pode ser ouvido; o menor de 14 anos depõe sem compromisso (art. 352, § 2º)."),
    ("C", "O irmão do acusado pode recusar-se a depor, salvo se não for possível obter a prova do fato de outro modo.", "Art. 354."),
    ("E", "O advogado que soube do fato no exercício da profissão é obrigado a depor sobre ele, mesmo contra a vontade do cliente.",
     "É proibido de depor, salvo se desobrigado pela parte interessada e quiser dar o testemunho (art. 355)."),
    ("C", "A testemunha que falta sem justificativa pode ser conduzida coercitivamente.", "Art. 347."),
    ("E", "O art. 305 do CPPM, que permite interpretar o silêncio em prejuízo da defesa, foi integralmente recepcionado pela CF/1988.",
     "Não foi recepcionado: o silêncio é direito constitucional (CF, art. 5º, LXIII)."),
    ("C", "A acareação é admitida quando acusados, testemunhas ou ofendidos divergirem sobre fatos ou circunstâncias relevantes.", "Art. 365."),
    ("E", "No processo penal militar, a correspondência obtida por meios criminosos pode ser juntada aos autos se for útil à acusação.",
     "Não é admitida (art. 375)."),
    ("C", "O documento público goza de presunção de veracidade.", "Art. 372."),
    ("E", "A autópsia pode ser feita imediatamente após o óbito, em qualquer caso.",
     "Faz-se pelo menos 6 horas depois, salvo se os peritos julgarem evidente a morte (art. 334)."),
], 20)

SOURCES = ["CPPM, arts. 48, 52, 71, 77, 277 a 383, 417 e 503; CF, art. 5º, LVI e LXIII; STF, HC 127.900/AM (Plenário, 2016).", SRC_A]
