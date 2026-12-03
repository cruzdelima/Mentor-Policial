# -- coding: utf-8 --
"""Direito Penal Militar · Crime, excludentes e imputabilidade penal — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-03"

MATERIAL = material(
    "dpm-imputabilidade-02", "DPM", TOPIC, "aprofundado",
    "Imputabilidade penal no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_imputabilidade_aprofundado", "Penal_Militar_Imputabilidade_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 29 a 52",
    ["Crime e imputabilidade", "no CPM"],
    ["Causalidade, tentativa, dolo e culpa, erro, obediência hierárquica, excludentes e",
     "imputabilidade, com 20 questões no estilo Cebraspe."],
    [("01", "Crime", "causalidade, omissão, consumação, tentativa e crime impossível"),
     ("02", "Dolo, culpa e erro", "erro de direito, erro de fato e erro sobre a pessoa"),
     ("03", "Culpabilidade", "coação, obediência hierárquica e estado de necessidade exculpante"),
     ("04", "Excludentes de crime", "estado de necessidade justificante, legítima defesa e excesso"),
     ("05", "Imputabilidade", "doença mental, embriaguez e menores de 18 anos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Imputabilidade penal — Direito Penal Militar",
    "Base: CPM, arts. 29 a 52, com a redação da Lei 14.688/2023.", 90)

THEORY = [
    exam("Como estudar este material",
         "O CPM adota a teoria **diferenciadora**: há **dois estados de necessidade**, um que **exclui o crime** (art. 43, bem sacrificado "
         "**consideravelmente inferior**) e outro que **exclui a culpabilidade** (art. 39, para proteger pessoa próxima, mesmo sacrificando bem "
         "**superior**). Também cobra a **obediência hierárquica** (ordem **manifestamente criminosa** não exime) e a imputabilidade, que, com a **Lei "
         "14.688/2023**, passou a ser simplesmente aos **18 anos**."),

    h2("1. Crime, causalidade e tentativa"),
    bl("**Causalidade** (art. 29): o resultado só é imputável a quem lhe deu causa; causa é a ação ou omissão **sem a qual o resultado não teria "
       "ocorrido**. A **causa superveniente relativamente independente** exclui a imputação quando, **por si só**, produziu o resultado; os fatos "
       "anteriores são imputados a quem os praticou.",
       "**Omissão relevante** (art. 29, § 2º): quando o omitente **devia e podia agir**. O dever incumbe a quem tem **obrigação legal** de cuidado, "
       "proteção ou vigilância, a quem **assumiu** a responsabilidade de impedir o resultado e a quem **criou o risco** com seu comportamento "
       "anterior.",
       "**Tentativa** (art. 30): iniciada a execução, o crime não se consuma por circunstâncias **alheias à vontade** do agente. Pune-se com a pena "
       "do crime **diminuída de um a dois terços**, podendo o juiz, no caso de **excepcional gravidade**, aplicar a **pena do crime consumado**. "
       "Esta última regra **não existe** no CP comum.",
       "**Desistência voluntária e arrependimento eficaz** (art. 31): o agente responde só pelos **atos já praticados**.",
       "**Crime impossível** (art. 32): por **ineficácia absoluta do meio** ou **impropriedade absoluta do objeto**, não há pena."),

    h2("2. Dolo, culpa e erro"),
    bl("**Doloso**: o agente quis o resultado ou **assumiu o risco** de produzi-lo. **Culposo**: deixou de empregar a cautela, atenção ou diligência "
       "ordinária ou especial a que estava obrigado, **não prevendo** o resultado previsível ou, prevendo-o, supondo **levianamente** que não se "
       "realizaria ou que poderia evitá-lo. Salvo os casos expressos, só se pune o crime **doloso** (art. 33).",
       "**Resultado que agrava a pena** (art. 34): o agente só responde se o causou **ao menos culposamente**."),
    tb(["Erro", "Regra do CPM"], [0.24, 0.76], [
        ("**Erro de direito** (art. 35)", "A pena pode ser **atenuada ou substituída** por outra menos grave quando o agente, salvo em crime que atente "
         "contra o **dever militar**, supõe **lícito** o fato, por ignorância ou erro de interpretação da lei, **se escusáveis**. **Não isenta de pena**"),
        ("**Erro de fato** (art. 36)", "**Isento de pena** quem, por erro **plenamente escusável**, supõe **inexistente** circunstância de fato que constitui "
         "o crime ou **existente** situação de fato que tornaria a ação legítima. Se o erro deriva de **culpa**, responde por crime **culposo**; se "
         "**provocado por terceiro**, este responde"),
        ("**Erro sobre a pessoa** (art. 37)", "Responde como se tivesse praticado o crime contra a pessoa **visada**; não se consideram as condições da "
         "vítima real, e sim as da pretendida"),
    ]),
    trap("Pegadinha: erro de direito",
         "No CP comum, o erro de proibição **inevitável isenta** de pena. No CPM, o erro de direito apenas **atenua ou substitui** a pena, e **nem isso** "
         "nos crimes contra o **dever militar**."),

    h2("3. Culpabilidade: coação e obediência hierárquica"),
    key("Art. 38",
        "**Não é culpado** quem comete o crime: **a)** sob **coação irresistível** ou que lhe suprima a faculdade de agir segundo a própria vontade; "
        "**b)** em **estrita obediência a ordem direta de superior hierárquico**, em **matéria de serviço**. Responde pelo crime o **autor da "
        "coação ou da ordem**. Se a ordem do superior tem por objeto a prática de ato **manifestamente criminoso**, ou há **excesso** nos atos ou na "
        "forma da execução, é **punível também o inferior hierárquico** (§ 2º, Lei 14.688/2023)."),
    bl("Nos crimes em que há **violação do dever militar**, o agente **não pode invocar coação irresistível senão quando física ou material** "
       "(art. 40).",
       "**Estado de necessidade exculpante** (art. 39): não é igualmente culpado quem, para proteger **direito próprio** ou de pessoa a quem está "
       "ligado por **estreitas relações de parentesco ou afeição**, contra perigo certo e atual, que não provocou nem podia de outro modo evitar, "
       "sacrifica direito alheio, **ainda quando superior** ao direito protegido, desde que **não lhe era razoavelmente exigível** conduta diversa.",
       "Nos casos dos arts. 38 e 39, se o agente **podia resistir** à coação, se a ordem **não era manifestamente ilegal** ou se era razoavelmente "
       "exigível o sacrifício, o juiz pode **atenuar** a pena (art. 41)."),

    h2("4. Exclusão de crime"),
    bl("**Não há crime** quando o agente pratica o fato em **estado de necessidade**, em **legítima defesa**, em **estrito cumprimento do dever "
       "legal** ou em **exercício regular de direito** (art. 42).",
       "**Também não há crime** quando o **comandante** de navio, aeronave ou praça de guerra, na iminência de **perigo ou grave calamidade**, compele "
       "os subalternos, **por meios violentos**, a executar serviços e manobras urgentes para **salvar a unidade ou vidas**, ou evitar o desânimo, o "
       "terror, a desordem, a **rendição**, a revolta ou o saque (art. 42, parágrafo único).",
       "**Estado de necessidade justificante** (art. 43): o agente pratica o fato para preservar direito seu ou alheio de perigo certo e atual, que "
       "não provocou nem podia evitar, **desde que o mal causado, por sua natureza e importância, seja consideravelmente inferior ao mal evitado**, e "
       "o agente **não era legalmente obrigado** a arrostar o perigo.",
       "**Legítima defesa** (art. 44): quem, usando **moderadamente** dos meios necessários, repele **injusta agressão, atual ou iminente**, a direito "
       "seu ou de outrem.",
       "**Excesso culposo** (art. 45): responde por culpa, se o fato é punível a esse título. **Não é punível** o excesso quando resulta de **escusável "
       "surpresa ou perturbação de ânimo**. No **excesso doloso** (art. 46), o juiz **pode atenuar** a pena.",
       "**Elementos não constitutivos** (art. 47): deixam de ser elementos do crime a qualidade de **superior ou inferior**, quando **não conhecida** pelo "
       "agente, e a qualidade de superior, inferior, oficial de dia, de serviço ou de quarto, **sentinela**, vigia ou plantão, quando a ação é praticada "
       "**em repulsa a agressão**."),
    tb(["Estado de necessidade", "Natureza", "Bem sacrificado"], [0.3, 0.3, 0.4], [
        ("**Justificante** (art. 43)", "Exclui o **crime** (ilicitude)", "**Consideravelmente inferior** ao preservado"),
        ("**Exculpante** (art. 39)", "Exclui a **culpabilidade**", "Pode ser **superior**, para proteger a si ou pessoa próxima"),
    ]),

    h2("5. Imputabilidade"),
    bl("**Inimputável** (art. 48): quem, no momento da ação ou omissão, **não possui a capacidade** de entender o caráter ilícito do fato ou de "
       "determinar-se de acordo com esse entendimento, em virtude de **doença mental**, **desenvolvimento mental incompleto ou retardado** (critério "
       "**biopsicológico**). Fica sujeito a **medida de segurança**.",
       "**Semi-imputável** (art. 48, parágrafo único): se a capacidade estava apenas **consideravelmente reduzida**, a pena pode ser **diminuída de um "
       "a dois terços**, sem prejuízo da substituição por medida de segurança (art. 113).",
       "**Embriaguez** (art. 49): só exclui a imputabilidade a embriaguez **completa**, proveniente de **caso fortuito ou força maior**; se a "
       "capacidade era apenas **reduzida**, a pena pode ser **diminuída de um a dois terços**. A embriaguez voluntária ou culposa **não exclui** a "
       "imputabilidade e é **agravante** para o militar (art. 70).",
       "**Menores** (art. 50, Lei 14.688/2023): o **menor de 18 anos** é penalmente **inimputável**, ficando sujeito às normas da **legislação "
       "especial**. Os arts. **51 e 52**, que equiparavam o maior de 16 ao maior de 18 em certos casos, foram **revogados**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Tentativa**: redução de 1/3 a 2/3, mas **pena do consumado** em caso de **excepcional gravidade**.",
       "**Erro de direito**: **atenua ou substitui**; não isenta; não vale nos crimes contra o **dever militar**.",
       "**Obediência hierárquica**: exclui a culpabilidade, **salvo** ordem **manifestamente criminosa** ou excesso.",
       "**Coação** nos crimes contra o dever militar: só a **física ou material**.",
       "**Dois estados de necessidade**: justificante (bem **consideravelmente inferior**) e exculpante (bem até **superior**).",
       "**Menor de 18**: inimputável; arts. 51 e 52 **revogados**."),
]

QUIZ = quiz([
    ("C", "No CPM, a omissão é relevante como causa quando o omitente devia e podia agir para evitar o resultado.",
     "Art. 29, § 2º."),
    ("E", "No CPM, a tentativa é sempre punida com a pena do crime consumado reduzida de um a dois terços, sem exceção.",
     "Em caso de excepcional gravidade, o juiz pode aplicar a pena do consumado (art. 30, parágrafo único)."),
    ("C", "Na desistência voluntária, o agente responde apenas pelos atos já praticados.",
     "Art. 31."),
    ("E", "Há crime tentado punível quando a consumação é impossível por ineficácia absoluta do meio.",
     "É crime impossível, sem pena (art. 32)."),
    ("C", "O agente só responde pelo resultado que agrava especialmente a pena se o causou ao menos culposamente.",
     "Art. 34."),
    ("E", "No CPM, o erro de direito escusável isenta de pena o agente.",
     "Apenas permite atenuar ou substituir a pena (art. 35)."),
    ("C", "O erro de direito não se aplica aos crimes que atentam contra o dever militar.",
     "Art. 35."),
    ("E", "No erro de fato provocado por terceiro, responde pelo crime apenas quem agiu em erro.",
     "Responde o terceiro que provocou o erro (art. 36, § 2º)."),
    ("C", "Não é culpado quem comete o crime em estrita obediência a ordem direta de superior hierárquico, em matéria de serviço.",
     "Art. 38, b."),
    ("E", "O inferior que cumpre ordem manifestamente criminosa do superior fica isento de pena, respondendo apenas o superior.",
     "É punível também o inferior (art. 38, § 2º)."),
    ("C", "Nos crimes contra o dever militar, a coação irresistível só pode ser invocada se for física ou material.",
     "Art. 40."),
    ("E", "O estado de necessidade exculpante do CPM exige que o bem sacrificado seja inferior ao protegido.",
     "Pode ser até superior, se não era razoavelmente exigível conduta diversa (art. 39)."),
    ("C", "No estado de necessidade justificante do CPM, o mal causado deve ser consideravelmente inferior ao mal evitado.",
     "Art. 43."),
    ("E", "O comandante que compele subalternos, por meios violentos, a executar manobras urgentes para salvar o navio comete crime de violência contra inferior.",
     "Não há crime (art. 42, parágrafo único)."),
    ("C", "Não é punível o excesso quando resulta de escusável surpresa ou perturbação de ânimo em face da situação.",
     "Art. 45, parágrafo único."),
    ("E", "No excesso doloso, o CPM veda a atenuação da pena.",
     "O juiz pode atenuar a pena (art. 46)."),
    ("C", "A qualidade de superior hierárquico deixa de ser elemento do crime quando não é conhecida pelo agente.",
     "Art. 47, I."),
    ("E", "No CPM, a embriaguez completa voluntária exclui a imputabilidade.",
     "Só a embriaguez completa de caso fortuito ou força maior (art. 49)."),
    ("C", "Com a Lei 14.688/2023, o menor de dezoito anos é penalmente inimputável para o CPM, sujeito à legislação especial.",
     "Art. 50."),
    ("E", "O CPM ainda equipara o maior de dezesseis anos ao maior de dezoito quando revela suficiente desenvolvimento psíquico.",
     "Os arts. 51 e 52 foram revogados pela Lei 14.688/2023."),
], 20)

SOURCES = ["Código Penal Militar, arts. 29 a 52, com a redação da Lei 14.688/2023; CF, art. 228.", SRC_A]
