# -- coding: utf-8 --
"""Direito Processual Penal · Princípios e aplicação da lei processual penal — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-01"

MATERIAL = material(
    "dpp-principios-02", "DPP", TOPIC, "aprofundado",
    "Princípios e aplicação da lei processual penal", "Direito Processual Penal · Teoria geral",
    "dpp_principios_aprofundado", "DPP_Principios_Aplicacao_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  Teoria geral",
    ["Princípios e aplicação", "da lei processual penal"],
    ["Sistema acusatório, princípios constitucionais e processuais, lei processual no tempo e no espaço",
     "e interpretação, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Sistemas processuais", "inquisitivo, acusatório e o art. 3º-A do CPP"),
     ("02", "Princípios constitucionais", "devido processo, contraditório, ampla defesa, presunção de inocência"),
     ("03", "Outros princípios", "não autoincriminação, juiz natural, publicidade, motivação, verdade"),
     ("04", "Lei processual no tempo", "aplicação imediata e normas mistas"),
     ("05", "Espaço e interpretação", "territorialidade, ressalvas e analogia"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Aplicação da lei processual no tempo, no espaço e em relação às pessoas; princípios — Direito Processual Penal",
    "Base: CF/1988, art. 5º; CPP, arts. 1º a 3º-A (Lei 13.964/2019); jurisprudência do STF e do STJ.", 100)

THEORY = [
    exam("Como estudar este material",
         "É o assunto de entrada do Processo Penal e aparece em quase toda prova. O Cebraspe cobra três coisas: (1) a **aplicação imediata** da lei "
         "processual (art. 2º) e a exceção das **normas mistas**; (2) o conteúdo dos princípios, sobretudo **presunção de inocência** e **não "
         "autoincriminação**; (3) a **estrutura acusatória** do art. 3º-A, incluída pelo Pacote Anticrime."),

    h2("1. Sistemas processuais"),
    tb(["Sistema", "Características"], [0.2, 0.8], [
        ("**Inquisitivo**", "Mesmo órgão acusa, defende e julga; réu como objeto; processo sigiloso e escrito; confissão como rainha das provas"),
        ("**Acusatório**", "Funções **separadas**: quem acusa (MP ou querelante) não julga; juiz **imparcial** e equidistante; contraditório, publicidade, "
         "réu como **sujeito de direitos**"),
        ("**Misto**", "Fase de investigação inquisitiva e fase judicial acusatória"),
    ]),
    key("Art. 3º-A do CPP",
        "“O processo penal terá **estrutura acusatória**, vedadas a **iniciativa do juiz na fase de investigação** e a **substituição da atuação "
        "probatória do órgão de acusação**.” O STF validou o dispositivo, mas admitiu que o juiz determine, de forma pontual e fundamentada, "
        "diligências **suplementares** para esclarecer dúvida relevante (ADIs 6298, 6299, 6300 e 6305, 2023)."),
    p("A doutrina majoritária afirma que a CF/1988 adotou o sistema **acusatório** (MP como titular privativo da ação penal pública, art. 129, I). O "
      "inquérito policial, por ser procedimento administrativo e pré-processual, conserva traços inquisitivos."),

    h2("2. Princípios constitucionais"),
    tb(["Princípio", "Conteúdo"], [0.26, 0.74], [
        ("**Devido processo legal** (art. 5º, LIV)", "Ninguém será privado da liberdade ou de seus bens sem o devido processo legal"),
        ("**Contraditório** (LV)", "Ciência e possibilidade de **reação** a cada ato (informação + participação)"),
        ("**Ampla defesa** (LV)", "**Defesa técnica** (por advogado, **indispensável**) + **autodefesa** (direito de presença e de audiência, "
         "dispensável). Súmula 523 do STF: a **falta** de defesa é nulidade absoluta; a **deficiência** só anula se houver prova de prejuízo"),
        ("**Presunção de inocência** (LVII)", "Ninguém será considerado culpado até o **trânsito em julgado**. Regra de **tratamento** (ninguém é "
         "tratado como culpado antes) e regra **probatória** (ônus da acusação; na dúvida, absolve: **in dubio pro reo**)"),
        ("**Juiz natural** (XXXVII e LIII)", "Juízo competente fixado **antes** do fato por regras gerais; proibidos os tribunais de exceção"),
        ("**Vedação das provas ilícitas** (LVI)", "São inadmissíveis as provas obtidas por meios ilícitos"),
        ("**Publicidade** (LX e art. 93, IX)", "Atos públicos; a lei pode restringi-la para defesa da **intimidade** ou do **interesse social**"),
        ("**Motivação** (art. 93, IX)", "Decisões judiciais fundamentadas, sob pena de nulidade"),
        ("**Duração razoável** (LXXVIII)", "Processo sem dilações indevidas"),
        ("**Plenitude de defesa** (XXXVIII)", "No **júri**: mais ampla que a ampla defesa (permite argumentos extrajurídicos)"),
    ]),
    p("Sobre a presunção de inocência, o STF decidiu (ADCs 43, 44 e 54, 2019) que a pena só pode ser executada após o **trânsito em julgado**; prisão "
      "antes disso só como **cautelar** (flagrante, preventiva, temporária). Exceção: condenação pelo **Tribunal do Júri**, cuja execução é "
      "**imediata**, em respeito à soberania dos veredictos (STF, Tema 1.068, 2024)."),

    h2("3. Outros princípios"),
    bl("**Não autoincriminação** (nemo tenetur se detegere): ninguém é obrigado a produzir prova contra si. Abrange o **direito ao silêncio** "
       "(art. 5º, LXIII), que **não importa confissão** nem pode prejudicar a defesa (art. 186, parágrafo único, do CPP), e o direito de **não "
       "participar** de provas que exijam comportamento ativo (bafômetro, reconstituição, padrão grafotécnico). Não protege quem mente sobre a "
       "**própria identidade** para ocultar maus antecedentes: isso é falsa identidade (Súmula 522 do STJ).",
       "**Verdade real** ou **processual**: busca da reconstrução mais fiel possível dos fatos, nos limites legais.",
       "**Favor rei**: na dúvida, interpreta-se a favor do acusado; só a **defesa** tem revisão criminal e embargos infringentes.",
       "**Oficialidade**: a persecução penal pública cabe a órgãos oficiais (polícia judiciária e MP).",
       "**Obrigatoriedade** e **indisponibilidade** da ação pública (ver o material de ação penal).",
       "**Identidade física do juiz** (art. 399, § 2º): o juiz que presidiu a instrução deve proferir a sentença.",
       "**Duplo grau de jurisdição**: direito de recorrer (decorre da Convenção Americana, art. 8.2.h).",
       "**Vedação da revisão pro societate**: não se rescinde absolvição transitada em julgado.",
       "**Paridade de armas**: igualdade de oportunidades entre acusação e defesa."),

    h2("4. Lei processual penal no tempo"),
    key("Art. 2º do CPP",
        "“A lei processual penal aplicar-se-á **desde logo**, sem prejuízo da **validade dos atos realizados** sob a vigência da lei anterior.” "
        "Princípio **tempus regit actum**: vale a lei do tempo do **ato processual**, e não a do tempo do crime."),
    bl("A lei processual **nova** aplica-se aos processos **em curso**, ainda que mais gravosa ao réu; os atos já praticados continuam válidos.",
       "**Normas mistas** (ou híbridas), com conteúdo **penal e processual** (por exemplo, as que tratam de representação, decadência, perempção, "
       "extinção da punibilidade), seguem a regra do **direito penal**: retroagem se benéficas e **não retroagem** se prejudiciais (CF, art. 5º, XL).",
       "Exemplo: a Lei 15.438/2026 ampliou de 6 para **12 meses** o prazo de representação nos crimes de violência doméstica contra a mulher. "
       "Por tratar de decadência (instituto penal), **não alcança** fatos anteriores à sua vigência.",
       "Exemplo histórico: o acordo de não persecução penal (norma mista e benéfica) alcança processos em curso sem trânsito em julgado (STF, "
       "HC 185.913, 2024)."),

    h2("5. Lei processual penal no espaço e interpretação"),
    p("**Territorialidade** (art. 1º): o CPP rege o processo penal em todo o território nacional, **ressalvados**: tratados e convenções "
      "internacionais; prerrogativas do Presidente, dos ministros e dos ministros do STF nos crimes de responsabilidade; a **Justiça Militar**; "
      "os tribunais especiais; e outras leis especiais. A lei processual brasileira **não** se aplica fora do país: um ato praticado no exterior segue a "
      "lei local (**lex fori**), e vem ao Brasil por **carta rogatória**."),
    bl("Art. 3º: a lei processual penal admite **interpretação extensiva** e **aplicação analógica**, bem como o suplemento dos **princípios gerais "
       "do direito**. Diferença do direito penal: no penal, a analogia **in malam partem** é proibida; no processo penal, a analogia é admitida.",
       "Aplicação em relação às **pessoas**: imunidades diplomáticas (Convenção de Viena), imunidades parlamentares (CF, art. 53) e foro por "
       "prerrogativa de função."),

    h2("6. Como o Cebraspe cobra"),
    bl("Lei processual nova aplica-se aos processos em curso, ainda que prejudicial; as mistas seguem a regra penal.",
       "Silêncio não é confissão; o réu não é obrigado a colaborar com prova ativa.",
       "Presunção de inocência: execução após o trânsito em julgado, salvo a do júri.",
       "Art. 3º-A: estrutura acusatória.",
       "Analogia é admitida no processo penal."),
]

QUIZ = quiz([
    ("C", "A lei processual penal aplica-se desde logo, sem prejuízo da validade dos atos realizados sob a vigência da lei anterior.", "Art. 2º do CPP."),
    ("E", "A lei processual penal nova que seja mais gravosa ao réu não se aplica aos processos em curso.", "Aplica-se desde logo (tempus regit actum)."),
    ("C", "As normas processuais de conteúdo misto, que repercutem no direito de punir, seguem a regra de irretroatividade da lei penal mais gravosa.",
     "CF, art. 5º, XL."),
    ("E", "A lei processual penal, assim como a lei penal, não admite aplicação analógica.", "Art. 3º do CPP admite analogia e interpretação extensiva."),
    ("C", "O silêncio do acusado no interrogatório não importará confissão nem poderá ser interpretado em prejuízo da defesa.", "Art. 186, parágrafo único."),
    ("E", "O condutor de veículo é obrigado a se submeter ao teste do etilômetro, sob pena de crime de desobediência.",
     "Não é obrigado a produzir prova contra si; a recusa gera só consequências administrativas."),
    ("C", "O processo penal brasileiro tem estrutura acusatória, vedada a iniciativa do juiz na fase de investigação.", "Art. 3º-A."),
    ("E", "A deficiência da defesa técnica constitui nulidade absoluta, independentemente de prova de prejuízo.",
     "Súmula 523 do STF: a falta é absoluta; a deficiência exige prejuízo."),
    ("C", "Segundo o STF, a pena imposta pelo Tribunal do Júri pode ser executada imediatamente, em razão da soberania dos veredictos.", "Tema 1.068."),
    ("E", "Pela presunção de inocência, é vedada qualquer prisão antes do trânsito em julgado da sentença condenatória.",
     "Admitem-se as prisões cautelares."),
    ("C", "A autodefesa é renunciável pelo acusado, ao passo que a defesa técnica é indispensável.", "Ampla defesa."),
    ("E", "O princípio da não autoincriminação autoriza o preso a atribuir-se falsa identidade para ocultar maus antecedentes.", "Súmula 522 do STJ."),
    ("C", "O princípio do juiz natural veda a criação de tribunais de exceção.", "CF, art. 5º, XXXVII."),
    ("E", "A publicidade dos atos processuais é absoluta, não podendo ser restringida por lei.", "Pode, para intimidade ou interesse social."),
    ("C", "A plenitude de defesa, assegurada no Tribunal do Júri, permite o uso de argumentos não jurídicos.", "Mais ampla que a ampla defesa."),
    ("E", "O CPP aplica-se, sem ressalvas, a todos os processos criminais em trâmite no território nacional, inclusive aos da Justiça Militar.",
     "Ressalvas do art. 1º, entre elas a Justiça Militar."),
    ("C", "A ampliação do prazo decadencial para representação, por ser norma de natureza penal, não alcança fatos anteriores à vigência da lei "
     "mais gravosa.", "Decadência é instituto penal."),
    ("E", "Pelo princípio do favor rei, a revisão criminal pode ser ajuizada tanto pela defesa quanto pela acusação.", "Só em favor do réu."),
    ("C", "A regra probatória decorrente da presunção de inocência impõe à acusação o ônus de provar a culpa do réu.", "In dubio pro reo."),
    ("E", "O STF declarou inconstitucional o art. 3º-A do CPP, por violar a autonomia do juiz na busca da verdade.",
     "Foi validado, com interpretação que admite diligências suplementares."),
], 20)

SOURCES = ["CF/1988, art. 5º e art. 93, IX; CPP, arts. 1º a 3º-A, 186 e 399; STF: ADCs 43, 44 e 54; ADIs 6298, 6299, 6300 e 6305; Tema 1.068; "
           "HC 185.913; Súmulas 523 do STF e 522 do STJ.", SRC_A]
