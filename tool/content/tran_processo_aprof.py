# -- coding: utf-8 --
"""Legislação de Trânsito · Processo administrativo de trânsito — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-09"

MATERIAL = material(
    "tran-processo-02", "TRAN", TOPIC, "aprofundado",
    "Processo administrativo de trânsito", "Legislação de Trânsito · CTB",
    "transito_processo_aprofundado", "Transito_Processo_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 280 a 290",
    ["Processo administrativo", "de trânsito"],
    ["Auto de infração, dupla notificação, defesa prévia, descontos,",
     "recursos à JARI e à 2ª instância, com 20 questões no estilo Cebraspe."],
    [("01", "Autuação", "art. 280: requisitos, provas e quem lavra"),
     ("02", "Julgamento da consistência", "arts. 281 e 281-A: 30 dias e defesa prévia"),
     ("03", "Notificação da penalidade", "arts. 282 e 282-A: 180 e 360 dias"),
     ("04", "Pagamento", "art. 284: 20% e 40% de desconto"),
     ("05", "Recursos", "arts. 285 a 290: JARI, CETRAN e colegiado especial"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Processo administrativo de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 280 a 290 (Leis 13.281/2016 e 14.071/2020); Súmulas 127, 312 e 434 do STJ.", 80)

THEORY = [
    exam("Como estudar este material",
         "O processo tem **duas notificações** (da **autuação** e da **penalidade**) e **duas instâncias** de recurso (**JARI** e, depois, "
         "**CETRAN/CONTRANDIFE** ou **colegiado especial**, na União). O Cebraspe cobra os **prazos** (30 dias para expedir a notificação da "
         "autuação; defesa e recursos com no mínimo 30 dias; 180 ou 360 dias para a penalidade), o **efeito suspensivo** e os **descontos**."),

    h2("1. Autuação (art. 280)"),
    tb(["Art. 280", "O auto de infração deve conter:"], [0.1, 0.9], [
        ("**I**", "**Tipificação** da infração"),
        ("**II**", "**Local, data e hora**"),
        ("**III**", "Caracteres da **placa**, marca e espécie do veículo e outros elementos de identificação"),
        ("**IV**", "O **prontuário do condutor**, **sempre que possível**"),
        ("**V**", "Identificação do órgão, da autoridade ou do **agente autuador** ou do **equipamento** que comprovar a infração"),
        ("**VI**", "**Assinatura do infrator**, **sempre que possível**, valendo como **notificação do cometimento** da infração"),
    ]),
    bl("**§ 2º**: a infração é comprovada por **declaração da autoridade ou do agente**, por **aparelho eletrônico** ou **equipamento "
       "audiovisual**, **reações químicas** ou outro meio tecnológico **previamente regulamentado pelo CONTRAN**.",
       "**§ 3º**: não sendo possível a autuação **em flagrante**, o agente relata o fato no **próprio auto**, com os dados do veículo.",
       "**§ 4º**: o agente que lavra o auto pode ser **servidor civil** (estatutário ou celetista) ou **policial militar** designado pela "
       "autoridade de trânsito com jurisdição sobre a via."),
    trap("Pegadinha: assinatura do infrator",
         "A falta de assinatura **não invalida** o auto: ela é exigida **sempre que possível**. A **recusa** em assinar é registrada pelo agente; "
         "o auto segue válido."),

    h2("2. Julgamento da consistência e defesa prévia (arts. 281 e 281-A)"),
    key("Art. 281",
        "A **autoridade de trânsito** julga a **consistência** do auto e aplica a penalidade cabível. O auto será **arquivado** e seu registro "
        "julgado **insubsistente**: **I** — se considerado **inconsistente ou irregular**; **II** — se, no prazo máximo de **30 dias**, **não "
        "for expedida a notificação da autuação**."),
    bl("**§ 2º**: nos processos de **suspensão** e **cassação**, o prazo conta da **instauração do processo**.",
       "**Art. 281-A**: a **notificação da autuação** informa o prazo para **defesa prévia**, **não inferior a 30 dias** da notificação.",
       "É na mesma fase que o proprietário **indica o condutor** infrator (**30 dias**, art. 257, § 7º).",
       "**Súmula 312 do STJ**: no processo para imposição de multa de trânsito, são necessárias as notificações da **autuação** e da "
       "**aplicação da pena**."),

    h2("3. Notificação da penalidade (arts. 282 e 282-A)"),
    bl("Sem defesa prévia, ou se ela for **indeferida**, aplica-se a penalidade e expede-se a **notificação** ao proprietário ou ao infrator, por "
       "remessa postal ou **meio eletrônico**.",
       "**§ 1º**: a notificação **devolvida** por **endereço desatualizado** ou recusa é considerada **válida** para todos os efeitos.",
       "**§ 3º**: sendo a infração de responsabilidade do **condutor**, a notificação da multa é enviada ao **proprietário**, que responde pelo "
       "**pagamento**.",
       "**§§ 4º e 5º**: o prazo para **recurso** é de **no mínimo 30 dias**; na multa, o fim desse prazo é também a data de **vencimento**.",
       "**§§ 6º e 7º**: a notificação da penalidade deve ser expedida em **180 dias** ou, se houver **defesa prévia**, em **360 dias**; vencido "
       "o prazo, **decai** o direito de aplicar a penalidade.",
       "**Art. 282-A**: notificação por **sistema eletrônico** (SNE); o aderente é considerado notificado **30 dias** após a inclusão no sistema "
       "e o envio da mensagem; proprietário e condutor devem manter o cadastro **atualizado**.",
       "**Súmula 127 do STJ**: é ilegal condicionar a renovação da licença ao pagamento de multa da qual o infrator **não foi notificado**."),

    h2("4. Pagamento (art. 284)"),
    tb(["Situação", "Valor pago"], [0.6, 0.4], [
        ("Pagamento **até o vencimento** constante da notificação", "**80%** (desconto de 20%)"),
        ("Adesão ao **sistema eletrônico** + renúncia à defesa e ao recurso, reconhecendo a infração, até o vencimento", "**60%** (desconto de "
         "40%)"),
        ("Multa não paga, **encerrada a instância administrativa**", "Juros pela **Selic** + 1% no mês do pagamento"),
    ]),
    bl("**§ 2º**: o pagamento **não implica renúncia** ao questionamento administrativo (no desconto de 20%). **Súmula 434 do STJ**: o "
       "pagamento **não inibe a discussão judicial** do débito.",
       "**§ 3º**: enquanto não encerrada a instância administrativa, **não há cobrança moratória** nem **restrição** (inclusive para "
       "**licenciamento e transferência**).",
       "**Art. 286**: o recurso contra multa pode ser interposto **sem o recolhimento** do valor; se o recurso for provido após o pagamento, o "
       "valor é **devolvido atualizado**."),

    h2("5. Recursos (arts. 285 a 290)"),
    tb(["Etapa", "Regra"], [0.26, 0.74], [
        ("**1ª instância: JARI** (art. 285)", "Recurso apresentado à **autoridade que impôs a penalidade**, que o remete à JARI em **10 dias**; tem "
         "**efeito suspensivo**, salvo se **intempestivo** ou de **parte ilegítima**; julgamento em até **24 meses** do recebimento"),
        ("**Local** (art. 287)", "Infração cometida **fora** do Município de licenciamento: o recurso pode ser apresentado no órgão do "
         "**domicílio** do infrator, que o encaminha"),
        ("**2ª instância** (art. 288)", "Prazo de **30 dias** da publicação ou notificação da decisão da JARI. Recorre o **responsável** pela "
         "infração, se a JARI **negou** provimento; recorre a **autoridade** que impôs a penalidade, se a JARI **deu** provimento"),
        ("**Quem julga: União** (art. 289, I)", "**Colegiado especial**: Coordenador-Geral da JARI, Presidente da Junta que apreciou o recurso e "
         "mais um Presidente de Junta (vale para multas da **PRF**)"),
        ("**Quem julga: Estados, DF e Municípios** (art. 289, II)", "**CETRAN** e **CONTRANDIFE**, respectivamente"),
    ]),
    key("Art. 290: encerra-se a instância administrativa",
        "**I** — com o **julgamento** do recurso de 2ª instância; **II** — com a **não interposição** do recurso no prazo; **III** — com o "
        "**pagamento** da multa, **reconhecendo a infração** e requerendo o encerramento do processo na fase em que se encontra. Esgotados os "
        "recursos, as penalidades são cadastradas no **RENACH**."),
    trap("Pegadinha: CONTRAN não julga multa",
         "Depois da Lei 14.071/2020, o CONTRAN **não julga** recursos de multa. Na União (PRF, DNIT), a 2ª instância é o **colegiado especial** "
         "da JARI."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Auto**: prontuário e assinatura **sempre que possível**; servidor civil ou **PM designado** pode lavrar.",
       "**30 dias** para expedir a notificação da autuação, sob pena de **arquivamento**.",
       "**Defesa prévia** e **recurso**: prazos **não inferiores a 30 dias**.",
       "**Penalidade**: notificar em **180 dias** (sem defesa) ou **360** (com defesa), sob pena de decadência.",
       "**Descontos**: 20% até o vencimento; 40% no SNE com renúncia.",
       "**Recurso**: efeito suspensivo; sem depósito; 2ª instância em **30 dias**; União: colegiado especial; Estados: CETRAN."),
]

QUIZ = quiz([
    ("C", "O auto de infração deve conter o prontuário do condutor sempre que possível.", "Art. 280, IV."),
    ("E", "A falta de assinatura do infrator torna nulo o auto de infração.", "A assinatura é exigida sempre que possível (art. 280, VI)."),
    ("C", "O policial militar designado pela autoridade de trânsito com jurisdição sobre a via pode lavrar o auto de infração.", "Art. 280, § 4º."),
    ("E", "Se a notificação da autuação não for expedida em sessenta dias, o auto de infração será arquivado.", "O prazo é de 30 dias (art. 281, II)."),
    ("C", "O prazo para a defesa prévia não pode ser inferior a trinta dias contados da notificação da autuação.", "Art. 281-A."),
    ("E", "A notificação devolvida por desatualização do endereço do proprietário é inválida, devendo ser renovada pessoalmente.",
     "É considerada válida para todos os efeitos (art. 282, § 1º)."),
    ("C", "O pagamento da multa até a data do vencimento expressa na notificação pode ser feito por 80% do seu valor.", "Art. 284."),
    ("E", "O recurso contra a penalidade de multa só será conhecido se o infrator comprovar o recolhimento prévio do valor.",
     "Pode ser interposto sem o recolhimento (art. 286)."),
    ("C", "O recurso à JARI tem efeito suspensivo, salvo se intempestivo ou interposto por parte ilegítima.", "Art. 285, § 1º."),
    ("E", "Das decisões da JARI cabe recurso no prazo de quinze dias.", "O prazo é de 30 dias (art. 288)."),
    ("C", "Um condutor multado pela PRF teve o recurso negado pela JARI. O recurso de 2ª instância será julgado por colegiado especial "
     "integrado pelo Coordenador-Geral da JARI, pelo Presidente da Junta que apreciou o recurso e por mais um Presidente de Junta.",
     "Art. 289, I."),
    ("E", "Um condutor multado por agente do DETRAN teve o recurso negado pela JARI estadual. O recurso de 2ª instância será julgado pelo "
     "CONTRAN.", "Será julgado pelo CETRAN (art. 289, II)."),
    ("C", "Se a JARI der provimento ao recurso do condutor, a autoridade que impôs a penalidade pode recorrer à 2ª instância.", "Art. 288."),
    ("E", "Enquanto pende recurso administrativo contra a multa, o DETRAN pode negar o licenciamento do veículo até o pagamento.",
     "Não pode haver restrição antes de encerrada a instância administrativa (art. 284, § 3º)."),
    ("C", "Um proprietário pagou a multa com desconto e, depois, teve o recurso provido. O valor pago deve ser devolvido, atualizado.",
     "Art. 286."),
    ("E", "O pagamento da multa de trânsito impede que o infrator discuta judicialmente o débito.", "Súmula 434 do STJ."),
    ("C", "Um condutor de Pernambuco foi multado em rodovia de Goiás. Ele pode apresentar o recurso no órgão de trânsito de seu domicílio, "
     "que o remeterá à autoridade que impôs a penalidade.", "Art. 287."),
    ("E", "Havendo defesa prévia, o órgão tem 180 dias para expedir a notificação da penalidade.", "Com defesa prévia, são 360 dias (art. 282, § 6º)."),
    ("C", "O pagamento da multa, com reconhecimento da infração e pedido de encerramento do processo, encerra a instância administrativa.",
     "Art. 290, III."),
    ("E", "Por exigência da Súmula 312 do STJ, basta uma única notificação, a da penalidade, para a imposição válida da multa de trânsito.",
     "São necessárias as notificações da autuação e da penalidade."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 257, § 7º, e 280 a 290, com as Leis 13.281/2016 e 14.071/2020.",
    "Súmulas 127, 312 e 434 do STJ.",
    SRC_A,
]
