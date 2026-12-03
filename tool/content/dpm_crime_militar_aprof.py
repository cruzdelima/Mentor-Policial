# -- coding: utf-8 --
"""Direito Penal Militar · Crime militar: conceito, art. 9º do CPM e classificação — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-02"

MATERIAL = material(
    "dpm-crime-militar-02", "DPM", TOPIC, "aprofundado",
    "Crime militar: conceito, art. 9º do CPM e classificação", "Direito Penal Militar · Parte Geral",
    "penal_militar_crime_militar_aprofundado", "Penal_Militar_Crime_Militar_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 9º e 10",
    ["Crime militar", "e o art. 9º do CPM"],
    ["Conceito, crimes próprios e impróprios, art. 9º com as Leis 13.491/2017 e 14.688/2023,",
     "júri e Justiças Militares, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e classificação", "critério legal, próprios, impróprios e por extensão"),
     ("02", "Art. 9º, I e II", "crimes do CPM e da legislação penal praticados por militar"),
     ("03", "Art. 9º, III", "crimes de civis e inativos contra as instituições militares"),
     ("04", "Júri e Forças Armadas", "§§ 1º e 2º do art. 9º"),
     ("05", "Competência", "Justiça Militar da União, Justiça Militar estadual e súmulas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crime militar: conceito, art. 9º do CPM e classificação — Direito Penal Militar",
    "Base: CPM, arts. 9º e 10 (Leis 13.491/2017 e 14.688/2023); CF, arts. 5º, LXI, 124 e 125, §§ 4º e 5º.", 110)

THEORY = [
    exam("Como estudar este material",
         "É o tópico **mais cobrado** de Penal Militar. O Brasil adota o critério **ratione legis**: crime militar é o que a **lei** diz que é, "
         "pelas hipóteses do **art. 9º** (paz) e do **art. 10** (guerra). Depois da **Lei 13.491/2017**, também os crimes da **legislação penal "
         "comum** podem ser militares (**crimes militares por extensão**). A **Lei 14.688/2023** trocou “em situação de atividade” por "
         "“**da ativa**” e excluiu o assemelhado. Decore cada alínea."),

    h2("1. Conceito e classificação"),
    tb(["Espécie", "Conceito", "Exemplos"], [0.24, 0.46, 0.3], [
        ("**Propriamente militar**", "Só pode ser praticado por **militar**; não tem correspondente na lei penal comum e ofende diretamente o dever ou a "
         "disciplina militar", "Deserção, dormir em serviço, abandono de posto, motim, recusa de obediência"),
        ("**Impropriamente militar**", "Tem **igual definição** na lei comum, mas se torna militar pelas circunstâncias do **art. 9º**; pode ser praticado "
         "por qualquer pessoa", "Homicídio, lesão, furto, roubo, peculato"),
        ("**Por extensão** (Lei 13.491/2017)", "Previsto **apenas na legislação penal comum ou especial**, mas praticado nas hipóteses do art. 9º, II", "Tortura, "
         "abuso de autoridade, crimes da Lei de Licitações, quando presentes as hipóteses do art. 9º, II"),
    ]),
    bl("A **insubmissão** (art. 183) é apontada como crime militar **próprio praticado por civil** (o convocado ainda não incorporado).",
       "**Prisão sem flagrante**: ninguém será preso senão em flagrante ou por ordem escrita e fundamentada da autoridade judiciária, **salvo nos "
       "casos de transgressão militar ou crime propriamente militar, definidos em lei** (CF, art. 5º, LXI).",
       "**Reincidência**: para o Código Penal comum, **não** se consideram os crimes **militares próprios** (CP, art. 64, II)."),

    h2("2. Art. 9º, I e II: crimes militares em tempo de paz"),
    key("Art. 9º, I",
        "São crimes militares, em tempo de paz, os crimes de que trata o CPM, quando definidos **de modo diverso na lei penal comum**, ou **nela não "
        "previstos**, **qualquer que seja o agente**, salvo disposição especial. Aqui estão, em regra, os crimes **propriamente militares** e os que só "
        "o CPM descreve."),
    tb(["Art. 9º, II", "Crimes do CPM **e os da legislação penal**, quando praticados:"], [0.12, 0.88], [
        ("**a)**", "por **militar da ativa** contra **militar na mesma situação** (redação da Lei 14.688/2023)"),
        ("**b)**", "por **militar da ativa**, em **lugar sujeito à administração militar**, contra **militar da reserva, reformado ou civil**"),
        ("**c)**", "por **militar em serviço** ou atuando **em razão da função**, em **comissão de natureza militar** ou em **formatura**, **ainda que fora** do "
         "lugar sujeito à administração militar, contra militar da reserva, reformado ou civil"),
        ("**d)**", "por **militar**, durante o período de **manobras ou exercício**, contra militar da reserva, reformado ou civil"),
        ("**e)**", "por **militar da ativa** contra o **patrimônio sob a administração militar** ou a **ordem administrativa militar**"),
    ]),
    nt("A antiga alínea “f” (crime com **arma da corporação**, mesmo fora de serviço) foi **revogada pela Lei 9.299/1996**; por isso a Súmula 47 do "
       "STJ ficou superada."),
    trap("Pegadinha: militares de folga",
         "Pela letra da alínea “a”, basta que autor e vítima sejam **militares da ativa**. Em alguns julgados, porém, o STF e o STJ afastaram a "
         "natureza militar quando ambos estavam de **folga**, **fora** de local militar e o fato **não tinha relação** com a função. Em prova objetiva, "
         "siga a **letra da lei**, salvo se o item pedir a jurisprudência."),

    h2("3. Art. 9º, III: civis e inativos"),
    key("Art. 9º, III",
        "Os crimes praticados por **militar da reserva, reformado ou civil** contra as **instituições militares**, considerando-se como tais os dos "
        "incisos I e II, nos seguintes casos: **a)** contra o **patrimônio sob a administração militar** ou contra a **ordem administrativa militar**; "
        "**b)** em **lugar sujeito à administração militar**, contra **militar da ativa** ou contra **servidor** de instituição militar ou da Justiça "
        "Militar, no exercício de função inerente ao cargo; **c)** contra militar em **formatura**, ou durante o período de **prontidão, vigilância, "
        "observação, exploração, exercício, acampamento, acantonamento ou manobras**; **d)** **ainda que fora** do lugar sujeito à administração "
        "militar, contra militar em **função de natureza militar** ou no desempenho de serviço de **vigilância, garantia e preservação da ordem "
        "pública**, administrativa ou judiciária, quando **legalmente requisitado** para aquele fim, ou em obediência a determinação legal superior."),
    bl("O civil pode, portanto, praticar crime militar **federal** (contra as Forças Armadas), julgado pela **Justiça Militar da União**.",
       "O civil **não** é julgado pela **Justiça Militar estadual**: se atenta contra instituição militar estadual, responde perante a **Justiça "
       "comum** (Súmula 53 do STJ; CF, art. 125, § 4º)."),

    h2("4. Júri e Forças Armadas (§§ 1º e 2º)"),
    tb(["Hipótese", "Competência"], [0.5, 0.5], [
        ("Crime **doloso contra a vida** praticado por **militar estadual** contra **civil**", "**Tribunal do Júri** (art. 9º, § 1º; CF, art. 125, § 4º)"),
        ("Doloso contra a vida de civil praticado por militar das **Forças Armadas**, no contexto de atribuições fixadas pelo **Presidente** ou pelo "
         "**Ministro da Defesa**, de ação que envolva a **segurança de instituição militar** ou de **missão militar**, ou de atividade de natureza "
         "militar, **operação de paz**, **GLO** ou atribuição subsidiária", "**Justiça Militar da União** (art. 9º, § 2º)"),
        ("Doloso contra a vida de **militar** praticado por militar (ambos da ativa)", "**Justiça Militar** (não é crime contra civil)"),
    ]),
    bl("O crime doloso contra a vida de civil cometido por militar estadual **continua sendo crime militar**; apenas a **competência** é do júri, por "
       "força da Constituição.",
       "O § 2º remete a leis como o **Código Brasileiro de Aeronáutica**, a **LC 97/1999**, o **CPPM** e o **Código Eleitoral**.",
       "O § 3º, incluído pela Lei 14.688/2023, foi **vetado**."),

    h2("5. Competência das Justiças Militares e tempo de guerra"),
    tb(["", "Justiça Militar da União (CF, art. 124)", "Justiça Militar estadual (CF, art. 125, §§ 3º a 5º)"], [0.18, 0.41, 0.41], [
        ("Quem julga", "Crimes militares definidos em lei, praticados por **qualquer pessoa** (militar ou **civil**)", "Somente **militares dos Estados** "
         "(PM e BM) nos crimes militares"),
        ("Civil", "**Pode** ser julgado", "**Não** pode ser julgado"),
        ("Atos disciplinares", "Não julga ações contra punições disciplinares", "Julga **ações judiciais contra atos disciplinares** militares"),
        ("Órgão", "Conselhos de Justiça e juiz federal da Justiça Militar; **STM** em 2º grau", "**Juiz de direito**, singularmente, nos crimes militares "
         "contra **civis** e nas ações contra atos disciplinares; **Conselho de Justiça** nos demais; 2º grau: **TJ** ou **TJM** (onde houver)"),
    ]),
    bl("**Súmula 78 do STJ**: compete à Justiça Militar processar e julgar policial de corporação estadual, **ainda que o delito tenha sido praticado "
       "em outra unidade federativa**.",
       "**Súmula 90 do STJ**: compete à Justiça Militar estadual o **crime militar** e à Justiça **comum** o **crime comum** praticados "
       "simultaneamente (não há unidade de processo).",
       "**Crimes militares em tempo de guerra** (art. 10): os especialmente previstos para a guerra; os crimes militares de paz; os do CPM, mesmo "
       "com igual definição na lei comum, praticados em território nacional ou estrangeiro **militarmente ocupado**, ou em qualquer lugar se "
       "comprometerem a preparação, eficiência ou operações militares; e os da lei comum **não previstos** no CPM, praticados em **zona de efetivas "
       "operações militares** ou em território estrangeiro militarmente ocupado."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Critério**: ratione legis (art. 9º e art. 10).",
       "**Por extensão**: desde a Lei 13.491/2017, crimes da **legislação penal** comum também podem ser militares.",
       "**Alíneas**: a) ativa x ativa; b) ativa, em **local militar**, x inativo ou civil; c) **em serviço** ou em razão da função, ainda que fora; d) "
       "**manobras**; e) **patrimônio** ou ordem administrativa militar.",
       "**Civil**: pode cometer crime militar federal; **não** é julgado pela JME.",
       "**Júri**: doloso contra a vida de **civil** por militar **estadual**; Forças Armadas, em missões do § 2º, ficam na **JMU**.",
       "**Arma da corporação** fora de serviço: **não** basta (alínea “f” revogada)."),
]

QUIZ = quiz([
    ("C", "O direito brasileiro adota o critério ratione legis para definir o crime militar, cujas hipóteses estão nos arts. 9º e 10 do CPM.",
     "O crime é militar porque a lei assim o define."),
    ("E", "Após a Lei 13.491/2017, só os crimes previstos no CPM podem ser considerados crimes militares.",
     "O art. 9º, II, passou a abranger os crimes previstos na legislação penal."),
    ("C", "Crime propriamente militar é aquele que só o militar pode praticar e que não tem correspondente na legislação penal comum.",
     "Ex.: deserção, dormir em serviço."),
    ("E", "O homicídio é exemplo de crime propriamente militar.",
     "É impropriamente militar: tem igual definição no CP comum."),
    ("C", "A Constituição admite prisão sem flagrante e sem ordem judicial nos casos de transgressão militar ou crime propriamente militar definidos em lei.",
     "CF, art. 5º, LXI."),
    ("E", "Para o Código Penal comum, os crimes militares próprios geram reincidência.",
     "Não se consideram (CP, art. 64, II)."),
    ("C", "É crime militar o praticado por militar da ativa contra militar na mesma situação.",
     "Art. 9º, II, a, com a redação da Lei 14.688/2023."),
    ("E", "O crime praticado por militar da ativa contra civil é sempre militar, em qualquer lugar e circunstância.",
     "Depende das hipóteses das alíneas b a e do art. 9º, II."),
    ("C", "É crime militar o praticado por militar em serviço contra civil, ainda que fora do lugar sujeito à administração militar.",
     "Art. 9º, II, c."),
    ("E", "É crime militar aquele praticado por militar de folga, fora de local militar, contra civil, apenas porque utilizou arma da corporação.",
     "A alínea f foi revogada pela Lei 9.299/1996."),
    ("C", "É crime militar o praticado por militar da ativa contra o patrimônio sob a administração militar.",
     "Art. 9º, II, e."),
    ("E", "O civil nunca pode praticar crime militar.",
     "Pode, nas hipóteses do art. 9º, III, contra as instituições militares."),
    ("C", "O civil que comete crime contra instituição militar estadual é julgado pela Justiça comum estadual.",
     "Súmula 53 do STJ; a JME só julga militares dos Estados."),
    ("E", "A Justiça Militar da União só julga militares das Forças Armadas, nunca civis.",
     "Pode julgar civis nos crimes militares federais."),
    ("C", "Os crimes dolosos contra a vida cometidos por militar estadual contra civil são da competência do Tribunal do Júri.",
     "Art. 9º, § 1º; CF, art. 125, § 4º."),
    ("E", "O homicídio doloso de civil praticado por militar das Forças Armadas em operação de garantia da lei e da ordem é da competência do Tribunal do Júri.",
     "Nessas hipóteses, a competência é da Justiça Militar da União (art. 9º, § 2º)."),
    ("C", "Compete aos juízes de direito do juízo militar processar e julgar, singularmente, os crimes militares cometidos contra civis e as ações judiciais contra atos disciplinares militares.",
     "CF, art. 125, § 5º."),
    ("E", "O policial militar de Pernambuco que pratica crime militar na Paraíba é julgado pela Justiça Militar da Paraíba.",
     "Compete à Justiça Militar de sua corporação (Súmula 78 do STJ)."),
    ("C", "Praticados simultaneamente um crime militar e um crime comum, cada justiça julga o seu crime.",
     "Súmula 90 do STJ."),
    ("E", "Em tempo de guerra, os crimes da lei penal comum não previstos no CPM nunca são crimes militares.",
     "São militares se praticados em zona de efetivas operações militares ou em território estrangeiro militarmente ocupado (art. 10, IV)."),
], 20)

SOURCES = [
    "Código Penal Militar, arts. 9º e 10 (Leis 9.299/1996, 13.491/2017 e 14.688/2023).",
    "Constituição Federal, arts. 5º, LXI, 124 e 125; CP, art. 64, II; Súmulas 47, 53, 78 e 90 do STJ.",
    SRC_A,
]
