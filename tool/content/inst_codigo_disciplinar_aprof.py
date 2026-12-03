# -- coding: utf-8 --
"""Legislação Institucional · Código Disciplinar dos Militares de PE (Lei 11.817/2000) e Decreto 50.014/2020 — APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:codigo-disciplinar-dos-militares-de-pe-lei-11-81"

MATERIAL = material(
    "inst-codigo-disciplinar-02", "INST", TOPIC, "aprofundado",
    "Código Disciplinar dos Militares de PE (Lei 11.817/2000)",
    "Legislação Institucional · Militares de Pernambuco",
    "institucional_codigo_disciplinar_aprofundado", "Institucional_Codigo_Disciplinar_PE_APROFUNDADO.pdf",
    "Legislação Institucional  ·  Lei 11.817/2000",
    ["Código Disciplinar", "dos Militares de PE"],
    ["Lei estadual 11.817/2000 e Decreto 50.014/2020: transgressões, penas, comportamento",
     "e recursos, com 20 questões no estilo Cebraspe."],
    [("01", "Princípios e competência", "quem se sujeita, quem pune e os prazos da apuração"),
     ("02", "Transgressão", "conceito, tentativa, justificação, atenuantes, agravantes e classificação"),
     ("03", "Penas e medidas", "as cinco penas, medidas administrativas, publicação e modificação"),
     ("04", "Comportamento e recursos", "cinco níveis, reconsideração, queixa, representação e revisão"),
     ("05", "Decreto 50.014/2020", "penas sem privação de liberdade e efeitos secundários"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Código Disciplinar dos Militares de PE (Lei 11.817/2000) e Decreto 50.014/2020 — Legislação Institucional",
    "Base: Lei estadual 11.817/2000 (Parte Geral, arts. 1º a 74, e exemplos da Parte Especial) e Decreto estadual 50.014/2020.", 120)

THEORY = [
    exam("Como estudar este material",
         "O Código tem uma **Parte Geral** (arts. 1º a 74), que é o que a banca mais cobra, e uma **Parte Especial** (arts. 75 a 188), com a "
         "lista das transgressões e das penas de cada uma. Domine: **quem se sujeita** (ativa, reserva e reformados), a **competência ligada ao "
         "cargo**, as **cinco penas**, as **medidas administrativas**, os **cinco comportamentos** da praça, os **quatro recursos** com seus "
         "prazos e o **Decreto 50.014/2020**, que retirou a privação de liberdade das penas de detenção e prisão."),

    h2("1. Princípios, sujeição e competência"),
    bl("O Código institui o **regime disciplinar** dos militares estaduais: especifica e classifica as transgressões, regula a aplicação das "
       "penas, **classifica o comportamento das praças**, define os **recursos** e regula as **recompensas** (art. 1º).",
       "**Camaradagem** e respeito às leis são valores centrais; a **civilidade** é parte da educação militar, e todos se tratam com urbanidade, "
       "em serviço ou não (arts. 2º e 3º). Os titulares de OME são chamados genericamente de **Comandantes** (art. 4º).",
       "**Hierarquia** é a ordenação da autoridade por **postos e graduações**; **disciplina** é a rigorosa observância das leis e regulamentos, "
       "manifestada pela obediência pronta às ordens legais, e vale **na ativa e na inatividade** (arts. 5º e 6º).",
       "**Quem emite e quem executa** uma ordem respondem por suas consequências; o subordinado pode pedir **esclarecimentos**, e o emitente deve "
       "confirmá-la por escrito, se necessário (art. 7º).",
       "Estão sujeitos ao Código os militares **na ativa, na reserva remunerada e reformados** (art. 8º). Os oficiais nomeados **juízes da Justiça "
       "Militar** são regidos por legislação específica; os **alunos** de cursos militares também seguem o regulamento da OME de ensino.",
       "É vedado tratar de assuntos militares **sigilosos, funcionais ou reivindicatórios** em meio civil ou pela imprensa, salvo tema "
       "técnico-profissional, por militar qualificado e **autorizado** (art. 9º)."),
    key("Competência para aplicar penas (art. 10)",
        "A competência é **inerente ao cargo ou à função**, e **não ao grau hierárquico**. São competentes, entre outros: o **Governador** e o "
        "**Secretário de Defesa Social** (sobre todos os integrantes das corporações); os **Comandantes-Gerais** (sobre suas corporações); o "
        "**Chefe da Casa Militar**; chefes de estado-maior, subcomandantes, diretores, comandantes de grandes comandos e de área (sobre os "
        "subordinados funcionais); **corregedores**; **comandantes de OME** com autonomia administrativa e de ensino; e quem receber "
        "**delegação** específica. Havendo duas autoridades competentes, prevalece a de **nível mais alto**; se a pena exceder o limite da "
        "autoridade, ela pede ao superior que a aplique."),
    tb(["Apuração (art. 11)", "Prazo"], [0.62, 0.38], [
        ("Ratificar por escrito a comunicação **verbal** de transgressão", "**2 dias úteis**"),
        ("Autoridade de outra OME informar a solução a quem comunicou", "**15 dias úteis**"),
        ("Notificar o transgressor, a partir da ciência do fato", "**5 dias úteis**"),
        ("Defesa escrita do acusado", "**5 dias úteis**"),
        ("Prorrogação, se não for possível notificar (com sindicância ou IPM)", "Até **15 dias úteis**"),
        ("Comandante decidir, depois da defesa ou da certidão de que não houve defesa", "**5 dias úteis**"),
    ]),

    h2("2. Transgressão disciplinar"),
    bl("**Transgressão disciplinar militar** é a ação ou omissão que viola a ética e os valores militares ou contraria os deveres, **desde que não "
       "constitua crime ou contravenção** (art. 13). As transgressões estão na **Parte Especial**.",
       "Considera-se praticada no **momento da ação ou omissão**, ainda que outro seja o do resultado (art. 14).",
       "**Tentativa**: iniciada a execução, não se consuma por circunstâncias alheias à vontade do agente; pune-se, em regra, com a **pena mínima** "
       "da transgressão consumada ou com medida alternativa. Na **desistência voluntária**, o agente responde só pelos atos praticados. Não se "
       "pune a tentativa por **ineficácia absoluta do meio** ou **impropriedade absoluta do objeto**."),
    tb(["Causas de justificação (art. 23)", "Atenuantes (art. 24)", "Agravantes (art. 25)"], [0.34, 0.3, 0.36], [
        ("**Ação meritória** no interesse do serviço ou da ordem pública", "**Bons antecedentes**", "**Maus antecedentes**"),
        ("**Legítima defesa**, **estado de necessidade**, **estrito cumprimento do dever legal** ou **exercício regular de direito**",
         "**Relevância de serviços** prestados", "**Reincidência específica**; prática simultânea ou conexão de transgressões"),
        ("**Caso fortuito** ou **força maior**, plenamente comprovados", "**Falta de prática** no serviço", "**Conluio** de duas ou mais pessoas; "
         "**abuso de autoridade** hierárquica ou funcional"),
        ("**Falta de esclarecimentos** na ordem ou **falta de meios** para cumpri-la", "Influência de fatores diversos, comprovados",
         "Prática **em serviço**, em presença de **subordinados**, de **tropa** ou de **público**; afronta à continuidade do serviço"),
    ]),
    bl("Havendo causa de justificação, **não há pena**: publica-se a justificação no lugar da pena.",
       "As transgressões são classificadas em **leves, médias e graves** (art. 26), conforme a intensidade, considerados antecedentes, causas, "
       "natureza dos fatos e consequências. Na Parte Especial, as **graves** levam a **prisão** (em regra até 30 dias), as **médias** a **detenção** "
       "de maior duração e as **leves** a **detenção** curta (por exemplo, de 3 a 5 dias)."),

    h2("3. Penas, medidas administrativas e publicação"),
    key("Penas disciplinares (art. 28)",
        "A pena tem por finalidade **fortalecer a disciplina**, reeducando o transgressor e a coletividade (art. 27). São cinco: **I – repreensão; "
        "II – detenção; III – prisão; IV – licenciamento a bem da disciplina; V – exclusão a bem da disciplina**. A detenção e a prisão **não "
        "podem ultrapassar 30 dias**. Antes de punir, a autoridade pode dar **advertência verbal**, sem registro, sobretudo na primeira falta."),
    tb(["Medidas administrativas (art. 28, § 1º)", "Como se aplicam (art. 38 e Decreto 50.014, art. 6º)"], [0.5, 0.5], [
        ("Cancelamento de **matrícula** em curso ou estágio", "**Alternativamente**, substituindo totalmente a pena das transgressões **leves**, se o "
         "militar **não for reincidente específico** e estiver no mínimo no comportamento **bom**"),
        ("**Afastamento** do cargo, função, encargo ou comissão", "**Cumulativamente**, complementando a pena das transgressões **médias ou graves**, se "
         "for **reincidente específico** e estiver no mínimo no comportamento **insuficiente**"),
        ("**Movimentação** da OME", "Reincidência específica: nova transgressão igual durante o prazo de **cancelamento** da pena anterior"),
        ("**Suspensão da folga** para serviço compulsório", "Ao oficial e ao Aspirante, que não têm comportamento classificado, aplica-se no que couber"),
        ("**Suspensão do pagamento** dos dias faltados sem justificativa", "—"),
    ]),
    bl("**Licenciamento** e **exclusão a bem da disciplina** são afastamentos **de ofício**, aplicados após **processo administrativo "
       "disciplinar** (art. 30). O **licenciamento** alcança a **praça sem estabilidade**, quando as transgressões afetarem o sentimento do dever, a "
       "honra e o decoro, ou quando estiver no comportamento **mau há pelo menos 1 ano** e continuar com conduta irregular.",
       "A pena só se torna oficial com a **publicação em boletim**, que traz a nota de culpa: fatos, enquadramento, atenuantes e agravantes, pena e "
       "classificação do comportamento (art. 32). Penas de **oficiais e Aspirantes** são publicadas, em regra, em **boletim reservado**.",
       "A pena deve ser aplicada com **justiça, serenidade e imparcialidade** (art. 33). Para cada transgressão, **uma pena**; havendo conexão, as "
       "transgressões menores funcionam como **agravantes** (art. 34). Ninguém é interrogado ou recolhido **embriagado** ou sob efeito de "
       "substância (art. 35)."),
    tb(["Modificação da pena (arts. 39 a 44)", "Efeito"], [0.3, 0.7], [
        ("**Anulação**", "Torna a pena sem efeito, por **injustiça ou ilegalidade**; Governador, Secretário e Comandantes-Gerais podem anular **a "
         "qualquer tempo**; as demais autoridades, em **60 dias**. Os registros são eliminados"),
        ("**Relevação**", "**Suspende o cumprimento**, quando já atingido o fim educativo ou por datas como passagem de comando, aniversário da OME "
         "ou data nacional, cumprida ao menos **metade** da pena"),
        ("**Atenuação**", "Troca a pena por outra **menos rigorosa**"),
        ("**Agravação**", "Troca a pena por outra **mais rigorosa**"),
    ]),

    h2("4. Comportamento, recursos, cancelamento e recompensas"),
    tb(["Comportamento da praça (art. 46)", "Requisito"], [0.28, 0.72], [
        ("**Excepcional**", "**6 anos** de efetivo serviço **sem nenhuma pena**"),
        ("**Ótimo**", "**4 anos**, com no máximo **uma detenção**"),
        ("**Bom**", "**2 anos**, com no máximo **uma prisão** ou duas penas menores"),
        ("**Insuficiente**", "**2 anos**, com até **duas prisões** ou quatro penas menores"),
        ("**Mau**", "**1 ano**, com **mais de duas prisões** ou mais de quatro penas menores"),
    ]),
    bl("A praça ingressa no comportamento **bom** (art. 45). A reclassificação e a melhoria são **automáticas**, pela escala móvel desses prazos, "
       "contados do fim do cumprimento da pena. **Duas detenções equivalem a uma prisão** (art. 49). Condenação criminal transitada em julgado "
       "equivale a prisão (crime) ou a detenção (contravenção)."),
    tb(["Recurso disciplinar", "Regra"], [0.26, 0.74], [
        ("**Reconsideração de ato**", "Dirigida **à própria autoridade** que puniu; interposição em **2 dias úteis**; despacho em **4 dias úteis**"),
        ("**Queixa**", "Dirigida ao **superior imediato** da autoridade; cabe **depois** da solução da reconsideração, em **5 dias úteis**; o queixoso "
         "avisa a autoridade e fica afastado da subordinação direta a ela"),
        ("**Representação**", "Feita por uma **autoridade em favor de subordinado** vítima de injustiça"),
        ("**Revisão disciplinar**", "Pedido à **Comissão Recursal**, depois de esgotados os recursos anteriores, em **5 dias úteis** do indeferimento"),
    ]),
    bl("Os recursos têm **efeito suspensivo**: o início do cumprimento aguarda a decisão final na esfera administrativa, e a tramitação não pode "
       "passar de **15 dias** (art. 51).",
       "As **Comissões Recursais** são compostas por **três oficiais**: a **CPRAD** (oficiais superiores sorteados, mandato de 6 meses) julga penas "
       "de comandantes de OME e autoridades delegadas; a **CERAO** (coronéis) julga as penas das autoridades de nível mais alto.",
       "**Cancelamento** das averbações: automático depois de **6 anos** (prisão) ou **4 anos** (detenção) sem nova pena, se a transgressão não "
       "afetou a honra e o decoro e houver bons serviços. O **Comandante-Geral** pode cancelar excepcionalmente as penas de quem prestou "
       "relevantes serviços e está **2 anos** sem punição.",
       "**Recompensas**: **elogio**, **dispensa do serviço** e dispensa da revista do recolher e do pernoite. A **dispensa total** é de até **8 dias** "
       "por vez e **16 dias** por ano civil, sem prejuízo das férias.",
       "As autoridades de nível mais alto podem punir **inativos** (art. 73); o Comandante-Geral baixa instruções para os casos omissos (art. 74)."),

    h2("5. Decreto 50.014/2020"),
    bl("O Decreto regulamenta o Código diante da **Lei federal 13.967/2019**, que incluiu no art. 18 do Decreto-Lei 667/1969 a **vedação de medida "
       "privativa e restritiva de liberdade** como sanção disciplinar a militares estaduais.",
       "As penas de **detenção e prisão** (art. 28, II e III) continuam aplicáveis e produzem **todos os efeitos administrativos e secundários**, "
       "**exceto a privação da liberdade**, absoluta ou relativa (art. 2º).",
       "Efeitos secundários (rol **exemplificativo**, art. 3º e art. 7º): **classificação do comportamento** da praça; **registro nos "
       "assentamentos**; **início do prazo para recursos**; submissão a processo administrativo de quem está no comportamento **mau há pelo menos "
       "1 ano**; **contagem de tempo** para reclassificação e melhoria.",
       "A pena é publicada **com sua dosimetria** e classificada conforme o art. 26 (leve, média ou grave).",
       "As penas podem ser **substituídas** pelas cinco **medidas administrativas** do art. 28, § 1º (art. 5º), nas condições já vistas.",
       "A sanção **não impede** o militar de cumprir atos de serviço ou instrução (art. 8º) e considera-se **cumprida** a partir da **publicação do ato "
       "punitivo**, depois de **esgotados os recursos** (art. 9º).",
       "O Decreto produz efeitos a partir de **27 de dezembro de 2020**."),
    trap("Atenção: o que aconteceu depois",
         "Em **2022**, o STF declarou **inconstitucional** a Lei federal 13.967/2019 (ADI 6.595), por vício de iniciativa. O Decreto 50.014/2020, "
         "porém, consta do edital: na prova, cobre-se o **texto do Decreto**. Em questão sobre o Decreto, a resposta segue o Decreto."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Sujeição**: ativa, **reserva remunerada e reformados**; juízes militares têm lei própria.",
       "**Competência**: ligada ao **cargo ou função**, não ao grau.",
       "**Penas**: repreensão, detenção, prisão, licenciamento e exclusão a bem da disciplina; detenção e prisão até **30 dias**.",
       "**Comportamento**: ingressa no **bom**; excepcional exige **6 anos** sem pena; **duas detenções = uma prisão**.",
       "**Recursos**: reconsideração (**2** dias úteis), queixa (**5**), representação, revisão (**5**); todos com **efeito suspensivo**.",
       "**Decreto 50.014**: detenção e prisão sem privação de liberdade, mas com **todos os efeitos secundários**."),
]

QUIZ = quiz([
    ("C", "Estão sujeitos ao regime disciplinar do Código os militares estaduais na ativa, na reserva remunerada e reformados.",
     "Art. 8º."),
    ("E", "No Código Disciplinar dos Militares de PE, a competência para aplicar penas disciplinares é inerente ao grau hierárquico.",
     "É inerente ao cargo ou à função, e não ao grau (art. 10)."),
    ("C", "Transgressão disciplinar militar é a ação ou omissão contrária aos deveres e valores militares que não constitua crime ou contravenção.",
     "Art. 13."),
    ("E", "A transgressão considera-se praticada no momento em que ocorre o resultado.",
     "Considera-se praticada no momento da ação ou omissão, ainda que outro seja o do resultado (art. 14)."),
    ("C", "Não se pune a tentativa de transgressão quando, por ineficácia absoluta do meio, é impossível consumá-la.",
     "Art. 20."),
    ("E", "A legítima defesa é circunstância atenuante da transgressão disciplinar.",
     "É causa de justificação, que afasta a pena (art. 23, II)."),
    ("C", "A prática da transgressão em presença de subordinados é circunstância agravante.",
     "Art. 25."),
    ("E", "São penas disciplinares, entre outras, a advertência escrita e a suspensão do soldo.",
     "As penas são repreensão, detenção, prisão, licenciamento e exclusão a bem da disciplina (art. 28)."),
    ("C", "As penas disciplinares de prisão e de detenção não podem ultrapassar trinta dias.",
     "Art. 28, § 4º."),
    ("E", "A movimentação da OME e o cancelamento de matrícula em curso são penas disciplinares previstas no caput do art. 28.",
     "São medidas administrativas (art. 28, § 1º)."),
    ("C", "As medidas administrativas podem substituir a pena das transgressões leves quando o militar não for reincidente específico e estiver, pelo menos, no comportamento bom.",
     "Art. 38 e Decreto 50.014/2020, art. 6º, I."),
    ("E", "A praça, ao ser incluída na corporação, é classificada no comportamento ótimo.",
     "Ingressa no comportamento bom (art. 45, § 2º)."),
    ("C", "Para efeito de classificação do comportamento, duas detenções equivalem a uma prisão.",
     "Art. 49."),
    ("E", "Para o comportamento excepcional, a praça deve contar quatro anos de efetivo serviço sem nenhuma pena.",
     "São seis anos sem pena (art. 46, I)."),
    ("C", "A reconsideração de ato é dirigida à própria autoridade que praticou o ato.",
     "Art. 52."),
    ("E", "A queixa pode ser apresentada diretamente, antes de qualquer pedido de reconsideração.",
     "Só cabe depois de publicada a solução da reconsideração (art. 53)."),
    ("C", "Os recursos disciplinares têm efeito suspensivo quanto ao início do cumprimento da pena.",
     "Art. 51 e art. 36."),
    ("E", "Segundo o Decreto 50.014/2020, as penas de detenção e prisão deixaram de produzir qualquer efeito, inclusive o registro nos assentamentos.",
     "Produzem todos os efeitos administrativos e secundários, exceto a privação da liberdade (arts. 2º e 3º)."),
    ("C", "Pelo Decreto 50.014/2020, considera-se cumprida a sanção a partir da publicação do ato punitivo após o exaurimento dos recursos interpostos.",
     "Art. 9º."),
    ("E", "O rol de efeitos secundários do art. 3º do Decreto 50.014/2020 é taxativo.",
     "É meramente exemplificativo (art. 7º)."),
], 20)

SOURCES = [
    "Lei estadual 11.817/2000 (PE), Código Disciplinar dos Militares do Estado de Pernambuco, arts. 1º a 74 e Parte Especial.",
    "Decreto estadual 50.014/2020 (PE), arts. 1º a 10.",
    "STF, ADI 6.595, julgada em 20/5/2022 (Lei federal 13.967/2019).",
    SRC_A,
]
