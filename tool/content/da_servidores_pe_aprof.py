# -- coding: utf-8 --
"""Direito Administrativo · Estatuto dos Servidores Públicos de PE (Lei 6.123/1968) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:estatuto-dos-servidores-publicos-de-pernambuco-l"

MATERIAL = material(
    "da-servidores-pe-02", "DA", TOPIC, "aprofundado",
    "Estatuto dos Servidores Públicos de Pernambuco (Lei 6.123/1968)", "Direito Administrativo · Legislação de Pernambuco",
    "administrativo_servidores_pe_aprofundado", "Administrativo_Servidores_PE_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Lei 6.123/1968",
    ["Estatuto dos Servidores", "de Pernambuco"],
    ["Lei estadual 6.123/1968 atualizada: provimento, posse, estágio, vacância, licenças,",
     "penas e processo disciplinar, com 20 questões no estilo Cebraspe."],
    [("01", "Provimento", "formas, concurso, posse, exercício e estágio probatório"),
     ("02", "Movimentação e vacância", "reintegração, aproveitamento, reversão, transferência e exoneração"),
     ("03", "Direitos", "férias, licenças e direito de petição"),
     ("04", "Regime disciplinar", "acumulação, deveres, proibições, penas, competência e prescrição"),
     ("05", "Processo disciplinar", "sindicância, inquérito, defesa e revisão"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Estatuto dos Servidores Públicos de Pernambuco (Lei 6.123/1968) — Direito Administrativo",
    "Base: Lei estadual 6.123/1968 (republicada em 1973) e alterações posteriores; Constituição Federal, arts. 37 a 41.", 120)

THEORY = [
    exam("Como estudar este material",
         "A Lei 6.123/1968 é antiga e foi muito alterada; vários institutos hoje convivem com as regras da **Constituição de 1988** (concurso, "
         "estabilidade em 3 anos, acumulação). A banca cobra o **texto do Estatuto**: as **formas de provimento** (atenção: aqui a "
         "**transferência** é a **readaptação**), os **prazos** de posse e exercício, as **licenças**, a lista de **penalidades** (com **multa** e "
         "**destituição de função**), a **competência** para punir e a **prescrição**. Não misture com a Lei federal 8.112/1990."),

    h2("1. Conceitos e provimento"),
    bl("**Funcionário público** é a pessoa investida em **cargo público**; **cargo** é o conjunto de atribuições e responsabilidades, criado por "
       "**lei**, com denominação própria, número certo e pago pelos cofres do Estado (art. 2º).",
       "Os cargos são de provimento **efetivo** ou **em comissão**; há ainda **funções gratificadas** para encargos de chefia, assessoramento, "
       "secretariado e apoio, cometidos transitoriamente a servidores ativos.",
       "O **desvio de função** só ocorre no interesse do serviço e **não** gera aumento de estipêndio, reclassificação ou readaptação (art. 8º). É "
       "**vedada a prestação de serviço gratuito** (art. 9º)."),
    tb(["Formas de provimento (art. 10)", "O que é"], [0.3, 0.7], [
        ("**Nomeação**", "Efetiva (depende de **concurso** de provas ou de provas e títulos), em comissão (**livre escolha** do Governador) ou vitalícia"),
        ("**Promoção**", "Elevação à **classe imediatamente superior**, alternando **merecimento e antiguidade**"),
        ("**Reintegração**", "Retorno do demitido ou exonerado **ilegalmente**, com ressarcimento das vantagens"),
        ("**Aproveitamento**", "Retorno do servidor **em disponibilidade** a cargo igual ou equivalente"),
        ("**Reversão**", "Reingresso do **aposentado**, quando insubsistentes os motivos da aposentadoria ou por interesse da Administração"),
        ("**Transferência**", "**Readaptação** do servidor em cargo mais compatível com sua capacidade **física ou intelectual**"),
    ]),
    trap("Pegadinha: transferência no Estatuto de PE",
         "Na Lei 6.123/1968, **transferência** é a forma de provimento usada para a **readaptação**. Não confunda com a remoção (mudança de órgão "
         "ou localidade, no mesmo cargo) nem com a antiga transferência entre quadros, que o STF considera inconstitucional por burlar o concurso."),
    h3("Concurso, posse e exercício"),
    bl("A nomeação para cargo efetivo exige **aprovação prévia em concurso** e obedece à **ordem de classificação**; é **proibida a nomeação em "
       "caráter interino** (art. 13). Não se abre concurso enquanto houver **servidor em disponibilidade** de igual categoria (art. 21).",
       "**Posse** é o ato que **completa a investidura**. **Não há posse** nos casos de **promoção** e **reintegração** (art. 22). No termo de posse, o "
       "servidor declara seus **bens e valores** e que não exerce função de acumulação proibida.",
       "A posse ocorre em **30 dias** da publicação do ato de provimento, prorrogáveis a requerimento, **por justa causa, até 180 dias**. Passado o "
       "prazo sem posse, entende-se **não aceito** o provimento e há **renúncia** ao direito de nomeação, salvo força maior (arts. 28 e 29). É "
       "facultada a posse por **procuração**.",
       "O **exercício** começa em **30 dias** da **posse** (ou da publicação, na **reintegração**), prorrogáveis por mais **30 dias**. Quem não entra "
       "em exercício no prazo **perde o cargo**, salvo força maior (arts. 33 e 39).",
       "A **remoção** (de órgão ou de localidade) pode ser **a pedido** ou **de ofício**, sempre conforme a conveniência do serviço; se fundada em "
       "motivo de **saúde**, é comprovada pela **Junta Médica Estadual**. Há também a remoção por **permuta**."),
    key("Estágio probatório (art. 43)",
        "Período inicial de **3 anos de efetivo exercício** do servidor nomeado por concurso, que serve para a **estabilidade** e para aferir a aptidão "
        "pelos requisitos de **idoneidade moral, assiduidade, disciplina e eficiência**. Apurada a inaptidão em **processo regular**, com **ampla "
        "defesa** e prazo de **10 dias** para defesa escrita e documentos, o servidor é **exonerado**. O fim do prazo sem exoneração importa "
        "declaração **automática** de estabilidade. O servidor **estável** nomeado para outro cargo fica **dispensado** de novo estágio (art. 44)."),
    bl("**Promoção**: **não** há promoção de servidor **em disponibilidade** ou **em estágio probatório**; o interstício é de **365 dias** de efetivo "
       "exercício na classe. No merecimento, forma-se lista com o **triplo** das vagas, e o Governador escolhe livremente.",
       "O ato que promove **indevidamente** é **nulo**, mas o promovido **não restitui** o que recebeu a mais; quem tinha direito à promoção é "
       "**indenizado**, e a autoridade culpada responde perante a Fazenda (art. 53).",
       "Considera-se promovido por **antiguidade** o servidor que se **aposentar ou falecer** sem que tenha sido feita, no prazo legal, a promoção "
       "que lhe cabia (art. 52)."),

    h2("2. Reingresso e vacância"),
    bl("**Reintegração** decorre de decisão **administrativa ou judicial**; a decisão administrativa só pode ser proferida em **pedido de "
       "reconsideração, recurso ou revisão**. É feita no cargo anterior (ou no transformado, ou em equivalente); se impossível, o servidor fica em "
       "**disponibilidade**. Quem ocupava o cargo é **exonerado** ou **reconduzido** ao cargo anterior, **sem indenização**, ou posto em "
       "disponibilidade, se estável (arts. 66 a 68).",
       "**Aproveitamento** é **obrigatório** na primeira oportunidade. Se o servidor aproveitado **não tomar posse** no prazo, o aproveitamento fica "
       "sem efeito e a **disponibilidade é cassada**, após inquérito, salvo invalidez (caso em que se aposenta).",
       "**Reversão** é feita no mesmo cargo (ou equivalente), havendo **vaga**, e tem **prioridade sobre novas nomeações**. Na reversão por "
       "interesse da Administração, o servidor recebe **adicional de 50%** dos proventos integrais, e é **vedada** sua designação para **cargo em "
       "comissão**. Se o revertido não tomar posse, a aposentadoria é **cassada** mediante processo regular."),
    tb(["Vacância (art. 81)", "Exoneração (art. 82)"], [0.45, 0.55], [
        ("Exoneração", "**A pedido**"),
        ("Demissão", "**De ofício**: cargo em comissão"),
        ("Promoção e transferência", "**De ofício**: estágio probatório não satisfeito"),
        ("Aposentadoria e falecimento", "**De ofício**: abandono com pretensão punitiva **prescrita**, se o servidor, instado, não voltar"),
        ("Posse em outro cargo (salvo exceções)", "Infração punível com demissão antes da exoneração: a exoneração é **convertida em demissão**"),
    ]),

    h2("3. Férias, licenças e direito de petição"),
    bl("**Férias**: **30 dias consecutivos** por ano, adquiridas depois do **primeiro ano** de exercício; é vedado levar faltas à conta de férias; "
       "o fracionamento é vedado, salvo necessidade do serviço; a acumulação só por imperiosa necessidade, até **dois períodos** (arts. 103 a 105)."),
    tb(["Licença", "Regra no Estatuto"], [0.3, 0.7], [
        ("**Licença-prêmio**", "**6 meses** a cada **decênio** de serviço efetivo ao Estado, com todos os direitos do cargo; pode ser gozada em parcelas "
         "de **no mínimo 1 mês**. Perde o direito no decênio quem cometeu **falta grave**, faltou **mais de 30 dias** sem justificativa ou gozou "
         "certas licenças (art. 113)"),
        ("**Tratamento de saúde**", "A pedido ou de ofício, com **inspeção médica**; requerida em **10 dias** da primeira falta; vencimento **integral**; "
         "no máximo **24 meses**, salvo casos recuperáveis"),
        ("**Doença em pessoa da família**", "Ascendente, descendente, colateral até o **2º grau**, cônjuge ou dependente; até **24 meses**: integral até **3 "
         "meses**, **metade** até 1 ano, **sem vencimento** do 13º ao 24º mês"),
        ("**Maternidade**", "**180 dias**, com vencimento integral; também na **adoção** ou guarda para adoção de criança ou adolescente"),
        ("**Paternidade**", "**15 dias** consecutivos (LC 91/2007)"),
        ("**Serviço militar**", "Com vencimento integral; até **30 dias** para reassumir após a desincorporação"),
        ("**Interesse particular**", "Servidor **efetivo** que **não esteja em estágio probatório**, a critério da Administração, **sem remuneração**, por até "
         "**4 anos**, prorrogável; aguarda **em exercício** a concessão e pode ser interrompida a qualquer tempo"),
        ("**Acompanhar o cônjuge**", "Sem vencimento, à servidora cujo marido, servidor civil ou militar, for mandado servir de ofício em outro ponto "
         "(texto do art. 133); comprovação a cada **2 anos**. Licença idêntica cabe a qualquer dos cônjuges quando o outro assume mandato eletivo fora do Estado"),
    ]),
    nt("A licença concedida dentro de **60 dias** do término da anterior é considerada **prorrogação** (art. 110)."),
    key("Direito de petição (arts. 182 a 189)",
        "O servidor pode **requerer ou representar**, por intermédio da chefia imediata. A autoridade decide em **30 dias**. Da decisão cabe **pedido de "
        "reconsideração** em **30 dias**, que **não pode ser renovado**; do indeferimento cabe **recurso** em **30 dias**, julgado pela autoridade "
        "**imediatamente superior**. Considera-se **tacitamente indeferido** o pedido não decidido em **45 dias** (mais 15, se houver diligência). O "
        "direito de pleitear **decai em 5 anos** quanto a atos de que decorra perda do cargo, de vencimentos ou cassação de aposentadoria, e em **120 "
        "dias** nos demais casos. Os prazos do Estatuto contam-se em **dias corridos**, salvo menção expressa a dias úteis."),

    h2("4. Regime disciplinar"),
    bl("**Acumulação**: vedada, salvo juiz e professor, dois de professor, professor com técnico ou científico e dois de **profissionais de saúde**, "
       "sempre com **compatibilidade de horários**. Apurada acumulação ilegal, se houver **boa-fé** o servidor **opta** por um cargo; provada a "
       "**má-fé**, **perde todos** (art. 192).",
       "**Deveres** (art. 193): assiduidade, pontualidade, discrição, urbanidade, lealdade, **obediência às ordens superiores, salvo as manifestamente "
       "ilegais**, observância das normas, comunicar irregularidades, zelar pelo material, guardar **sigilo**.",
       "**Proibições** (art. 194), entre outras: acumular cargos fora das exceções; referir-se de modo **depreciativo** a autoridades em despacho ou "
       "parecer (a crítica doutrinária assinada é permitida); retirar documentos sem autorização; valer-se do cargo para proveito pessoal; **gerenciar "
       "empresa** ou **exercer comércio** (permitido ser acionista, cotista ou comanditário); atuar como **procurador** junto a repartições (salvo "
       "benefícios e vantagens de parentes até o 2º grau e cônjuge); praticar **usura**; receber **propinas** ou presentes; promover ou participar de "
       "**paralisação** de serviços; violar prerrogativas de **advogado**. As vedações de gerência e comércio **não** se aplicam a quem está em licença "
       "para interesse particular.",
       "O servidor responde **civil, penal e administrativamente**; a responsabilidade administrativa **não é afastada** pelo ressarcimento do dano. "
       "Pelo dano a terceiro, responde perante a Fazenda em **ação regressiva**."),
    tb(["Pena (art. 199)", "Quando se aplica"], [0.26, 0.74], [
        ("**Repreensão**", "Por escrito, em **desobediência** ou falta de cumprimento do dever"),
        ("**Multa**", "Conversão da suspensão, por conveniência do serviço: **50% por dia** de vencimento, e o servidor **continua trabalhando**"),
        ("**Suspensão**", "Até **30 dias**: falta grave, **reincidência** em falta punida com repreensão e algumas proibições do art. 194"),
        ("**Destituição de função**", "Falta de exação no cumprimento do dever; aplicada por quem fez a designação"),
        ("**Demissão**", "Crime contra a Administração, **abandono de cargo** (mais de **30 dias consecutivos**), insubordinação grave, ofensa física "
         "em serviço, revelação de segredo, lesão aos cofres, corrupção, **60 faltas** injustificadas em **12 meses**, improbidade, entre outros"),
        ("**Cassação** de aposentadoria ou disponibilidade", "Falta punível com demissão praticada ainda na ativa, entre outros casos"),
    ]),
    bl("Além delas, cabe **advertência verbal** por negligência (art. 199, parágrafo único).",
       "A demissão por crime contra a Administração, aplicação irregular de dinheiros públicos, revelação de segredo, lesão aos cofres e corrupção "
       "passiva leva a nota **a bem do serviço público**, que **impede** o ex-servidor de prestar concurso ou ser nomeado na Administração estadual "
       "(art. 206)."),
    tb(["Competência para punir (art. 208)", "Prescrição (art. 209)"], [0.5, 0.5], [
        ("**Governador**: qualquer pena; **privativamente**, demissão e cassação", "Repreensão: **1 ano**"),
        ("**Secretários de Estado**: todas, salvo demissão e cassação", "Suspensão: **2 anos**"),
        ("**Diretores de repartição**: repreensão e suspensão **até 8 dias**", "Destituição, demissão e cassação: **5 anos**"),
    ]),
    bl("A prescrição corre da **data do fato** e se **interrompe** com o ato que instaura o **inquérito** ou a **sindicância punitiva**. Se a falta "
       "também for **crime**, aplicam-se os prazos da **lei penal**, salvo no **abandono de cargo**, que prescreve em 5 anos.",
       "A **suspensão preventiva**, de **até 30 dias** e prorrogável **até 90**, é cabível quando a presença do servidor puder influir na apuração. "
       "O Estatuto ainda prevê **prisão administrativa** de responsável por dinheiro público em alcance, regra que a doutrina considera "
       "incompatível com a Constituição de 1988 (art. 5º, LXI)."),

    h2("5. Processo administrativo disciplinar"),
    tb(["Etapa", "Regras"], [0.24, 0.76], [
        ("**Sindicância**", "Quando a falta **não é evidente** ou a **autoria é incerta**; **2 servidores**; **20 dias úteis**. Resulta em arquivamento, "
         "**repreensão ou suspensão até 15 dias**, ou abertura de inquérito"),
        ("**Inquérito**", "Obrigatório para **suspensão acima de 15 dias**, destituição, demissão e cassação. **Comissão de 3 servidores**, com presidente "
         "indicado pela autoridade; conclusão em **60 dias úteis**, prorrogáveis por igual prazo. Se não concluído, a comissão fica **automaticamente "
         "dissolvida**"),
        ("**Suspeição**", "Parente até o **3º grau**, **amigo íntimo** ou **inimigo capital** do indiciado; o membro declara em **48 horas**; o incidente "
         "**não suspende** o processo"),
        ("**Defesa**", "Citação para defesa em **10 dias úteis** (**20** se houver dois ou mais indiciados, prazo comum); por edital, **15 dias úteis**; "
         "prorrogável pelo **dobro**; suspensão de **20/12 a 20/1**. Revel recebe **defensor dativo**, servidor da mesma classe se possível"),
        ("**Decisão**", "Relatório conclusivo; a autoridade decide em **30 dias**. Não decidido no prazo, o indiciado afastado **reassume** "
         "automaticamente. O indiciado só pode ser **exonerado** se reconhecida a **inocência**"),
        ("**Revisão**", "**A qualquer tempo**, com fatos ou circunstâncias que justifiquem a inocência; a **simples alegação de injustiça** não basta; "
         "comissão de 3 servidores de categoria **igual ou superior**; reconhecida a inocência, restabelecem-se os direitos"),
    ]),
    nt("Em qualquer fase do inquérito é permitida a intervenção de **advogado** constituído pelo indiciado (art. 238)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Provimento**: seis formas; **transferência** = readaptação; **não há posse** na promoção e na reintegração.",
       "**Prazos**: posse em 30 dias (até 180 por justa causa); exercício em 30 + 30; estágio de **3 anos**.",
       "**Licenças**: prêmio de 6 meses por decênio; maternidade de 180 dias; interesse particular só para efetivo fora do estágio.",
       "**Penas**: seis, com **multa** e **destituição de função**; suspensão até **30 dias**; abandono > **30 dias consecutivos**.",
       "**Competência**: demissão e cassação são **privativas do Governador**; diretor só até suspensão de **8 dias**.",
       "**Prescrição**: 1, 2 e **5 anos**; interrompida pela instauração."),
]

QUIZ = quiz([
    ("C", "Pelo Estatuto dos Servidores de Pernambuco, a transferência é feita no caso de readaptação do servidor em cargo mais compatível com sua capacidade física ou intelectual.",
     "Art. 76."),
    ("E", "A reintegração e a promoção dependem de nova posse do servidor.",
     "Não há posse nos casos de promoção e reintegração (art. 22, parágrafo único)."),
    ("C", "A posse deve ocorrer em trinta dias da publicação do ato de provimento, prazo que pode ser prorrogado por justa causa.",
     "Art. 28; a prorrogação pode chegar a 180 dias."),
    ("E", "O servidor que não entra em exercício no prazo legal é apenas advertido, mantendo o cargo.",
     "Perde o cargo, salvo força maior (art. 39)."),
    ("C", "O estágio probatório é de três anos de efetivo exercício e avalia idoneidade moral, assiduidade, disciplina e eficiência.",
     "Art. 43."),
    ("E", "O servidor em estágio probatório pode ser promovido por merecimento, desde que tenha boa avaliação.",
     "Não há promoção de servidor em estágio probatório ou em disponibilidade (art. 45, parágrafo único)."),
    ("C", "O servidor promovido indevidamente não fica obrigado a restituir o que recebeu a mais.",
     "Art. 53, § 1º."),
    ("E", "Reintegrado o servidor, quem ocupava o cargo terá direito a indenização pela perda do posto.",
     "É exonerado ou reconduzido sem direito a indenização (art. 68)."),
    ("C", "A exoneração de ofício é possível quando não satisfeitas as condições do estágio probatório.",
     "Art. 82, II, b."),
    ("E", "A licença-prêmio corresponde a três meses a cada cinco anos de serviço efetivo.",
     "São seis meses a cada decênio (art. 112)."),
    ("C", "A licença para trato de interesse particular é concedida sem remuneração e não alcança o servidor em estágio probatório.",
     "Art. 130."),
    ("E", "O pedido de reconsideração pode ser renovado sempre que o servidor apresentar novos argumentos.",
     "O pedido de reconsideração não pode ser renovado (art. 184)."),
    ("C", "Verificada acumulação proibida e provada a má-fé, o servidor perderá todos os cargos.",
     "Art. 192, parágrafo único."),
    ("E", "A multa não figura entre as penas disciplinares previstas no Estatuto dos Servidores de Pernambuco.",
     "A multa está no art. 199, II, e resulta da conversão da suspensão."),
    ("C", "A pena de suspensão não excederá trinta dias.",
     "Art. 202."),
    ("E", "Considera-se abandono de cargo a ausência injustificada por mais de quinze dias consecutivos.",
     "Por mais de trinta dias consecutivos (art. 204, parágrafo único)."),
    ("C", "Compete privativamente ao Governador aplicar as penas de demissão e de cassação de aposentadoria ou disponibilidade.",
     "Art. 208, I."),
    ("E", "As faltas sujeitas à pena de suspensão prescrevem em cinco anos.",
     "Prescrevem em dois anos; cinco anos é o prazo das faltas punidas com destituição, demissão e cassação (art. 209)."),
    ("C", "A sindicância será instaurada quando a falta funcional não se revelar evidente ou quando for incerta a autoria.",
     "Art. 216."),
    ("E", "No pedido de revisão do inquérito, a simples alegação de injustiça da penalidade é fundamento suficiente.",
     "Não constitui fundamento para a revisão (art. 244)."),
], 20)

SOURCES = [
    "Lei estadual 6.123/1968 (PE), arts. 2º a 13, 21 a 53, 66 a 84, 103 a 134, 182 a 249, com as alterações posteriores.",
    "Lei Complementar estadual 91/2007 (licença-paternidade).",
    "Constituição Federal de 1988, arts. 5º, LXI, 37 e 41.",
    SRC_A,
]
