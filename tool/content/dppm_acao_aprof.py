# -- coding: utf-8 --
"""Direito Processual Penal Militar · Ação penal militar, sujeitos do processo e denúncia — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPPM-02"

MATERIAL = material(
    "dppm-acao-02", "DPPM", TOPIC, "aprofundado",
    "Ação penal militar, sujeitos do processo e denúncia", "Direito Processual Penal Militar · Ação penal",
    "processual_penal_militar_acao_aprofundado", "Processual_Penal_Militar_Acao_Penal_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 29 a 81",
    ["Ação penal militar,", "sujeitos e denúncia"],
    ["Ação penal pública, obrigatoriedade e indisponibilidade, juiz, Ministério Público, assistente,",
     "acusado e defensor, requisitos e prazos da denúncia, com 20 questões no estilo Cebraspe."],
    [("01", "Ação penal militar", "pública, obrigatória, indisponível; requisição"),
     ("02", "O processo", "início, efetivação e extinção (art. 35)"),
     ("03", "Juiz e MP", "impedimento, suspeição e atuação do Ministério Público"),
     ("04", "Assistente e defesa", "assistente de acusação, acusado, defensor"),
     ("05", "Denúncia", "requisitos, rejeição, prazos e prorrogação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ação penal militar — Direito Processual Penal Militar",
    "Base: CPPM, arts. 29 a 81, com a redação da Lei 14.752/2023 no art. 71.", 105)

THEORY = [
    exam("Como estudar este material",
         "A ação penal militar é **pública** e cabe ao **Ministério Público**. A banca cobra a **obrigatoriedade** (art. 30), a **indisponibilidade** "
         "(art. 32), os **limites do assistente** (não arrola testemunhas), o **início do processo** com o recebimento da denúncia, os **requisitos da "
         "denúncia** (até **6 testemunhas**) e os prazos de **5 e 15 dias**."),

    h2("1. Ação penal militar (arts. 29 a 33)"),
    tb(["Princípio ou regra", "O que diz o CPPM"], [0.3, 0.7], [
        ("**Ação pública** (art. 29)", "É **pública** e só pode ser promovida por **denúncia do Ministério Público**"),
        ("**Obrigatoriedade** (art. 30)", "A denúncia **deve** ser apresentada sempre que houver **prova de fato que, em tese, constitua crime** e **indícios de "
         "autoria**"),
        ("**Requisição** (art. 31)", "Nos crimes dos **arts. 136 a 141 do CPM** (contra a segurança externa), sendo o agente militar, a ação depende de "
         "**requisição** do Ministério (hoje, o Comando da Força) a que ele estiver subordinado, dirigida ao procurador-geral"),
        ("**Indisponibilidade** (art. 32)", "Apresentada a denúncia, o MP **não pode desistir** da ação penal (e também não desiste de recurso, art. 512)"),
        ("**Provocação** (art. 33)", "**Qualquer pessoa** pode provocar a iniciativa do MP, dando-lhe informações sobre o fato e a autoria"),
    ]),
    bl("Não existe, no processo penal militar, **ação penal privada** nem ação pública **condicionada à representação** do ofendido.",
       "A doutrina admite a **ação privada subsidiária** quando o MP fica **inerte**, por força da Constituição (art. 5º, LIX).",
       "Na Justiça Militar estadual, a ação é promovida pelo **Ministério Público estadual** (promotorias de justiça militar)."),

    h2("2. O processo penal militar (arts. 34 e 35)"),
    p("O direito de ação é exercido pelo **Ministério Público**, e o de defesa, pelo **acusado**, cabendo ao juiz exercer o poder de polícia do processo "
      "(art. 34). O processo **inicia-se com o recebimento da denúncia**, **efetiva-se com a citação** do acusado e **extingue-se** quando a sentença "
      "definitiva se torna **irrecorrível**, resolva ou não o mérito (art. 35)."),

    h2("3. Juiz e Ministério Público"),
    tb(["Situação", "Consequência"], [0.3, 0.7], [
        ("**Impedimento do juiz** (art. 37)", "Cônjuge ou parente até o **3º grau** atuando no processo, ou o próprio juiz tendo atuado como advogado, membro do "
         "MP, autoridade policial, perito ou testemunha. Os atos do juiz impedido são **inexistentes**"),
        ("**Suspeição do juiz** (art. 38)", "Amizade íntima ou inimizade, interesse, conselho às partes, entre outras hipóteses. O juiz deve **declarar-se** "
         "suspeito; se não o fizer, pode ser **recusado** pelas partes"),
        ("**Suspeição provocada** (art. 41)", "**Não** se reconhece a suspeição quando a parte **injuria** o juiz ou **de propósito** dá motivo para criá-la"),
        ("**Ministério Público** (art. 54)", "Fiscal da lei e titular da ação; pode **opinar pela absolvição**. Aplicam-se a ele impedimentos e suspeições "
         "(arts. 57 e 58)"),
    ]),
    key("Ponto-chave: MP que pede absolvição",
        "O MP pode **opinar pela absolvição** (art. 54, parágrafo único), mas o Conselho de Justiça **pode condenar** mesmo assim (art. 437, *b*). "
        "Pedir a absolvição **não é desistir** da ação, o que é vedado (art. 32)."),

    h2("4. Assistente, acusado e defensor"),
    h3("Assistente de acusação (arts. 60 a 68)"),
    tb(["Tema", "Regra"], [0.27, 0.73], [
        ("**Quem pode**", "O **ofendido**, seu **representante legal** ou, se morto, seu **sucessor** (ascendente, descendente ou irmão)"),
        ("**Admissão**", "Decide o **juiz**, **ouvido o MP** (art. 61); admite-se **até o trânsito em julgado** (art. 62)"),
        ("**Vedações**", "Não pode ser assistente o **corréu** no mesmo processo (art. 64)"),
        ("**Limites** (art. 65, § 1º)", "**Não arrola testemunhas** (só pode pedir a oitiva das referidas) e **não recorre**, **salvo** do despacho que "
         "**indefere a assistência**"),
        ("**Cassação** (art. 67)", "Se **tumultuar** o processo ou faltar com a disciplina judiciária"),
    ]),
    trap("Pegadinha: o assistente no CPPM é mais limitado",
         "No CPP comum, o assistente pode apelar supletivamente. No **CPPM**, ele **só recorre** da decisão que **indefere seu ingresso** e **não arrola "
         "testemunhas**."),
    h3("Acusado e defensor (arts. 69 a 76)"),
    bl("**Acusado** é aquele a quem se imputa a prática de infração penal em **denúncia recebida** (art. 69).",
       "**Nenhum acusado**, ainda que **ausente ou foragido**, será processado ou julgado **sem defensor** (art. 71). O juiz nomeia **defensor dativo** "
       "se o acusado não tiver advogado; o acusado habilitado pode defender-se **sozinho**.",
       "O defensor **não pode abandonar** o processo sem justo motivo comunicado previamente ao juiz; havendo abandono, o acusado é intimado para "
       "constituir outro e, se não o fizer, nomeia-se **defensor público ou dativo** (art. 71, §§ 6º e 8º, Lei 14.752/2023).",
       "O acusado **incapaz** recebe **curador** (art. 72).",
       "O acusado **oficial ou graduado** conserva as **prerrogativas do posto ou graduação**; se preso ou conduzido, é acompanhado por militar de "
       "hierarquia superior (art. 73)."),

    h2("5. Denúncia (arts. 77 a 81)"),
    h3("Requisitos (art. 77)"),
    bl("Designação do **juiz** a que se dirige; **qualificação** do acusado (ou esclarecimentos que permitam identificá-lo).",
       "**Tempo e lugar** do crime; qualificação do **ofendido** e designação da instituição prejudicada.",
       "**Exposição do fato** com todas as circunstâncias; **razões de convicção** ou presunção da delinquência.",
       "**Classificação** do crime.",
       "**Rol de testemunhas**, em número **não superior a seis**, com indicação da profissão e residência, e o das **informantes**. O rol pode ser "
       "**dispensado** se o MP tiver prova documental suficiente (parágrafo único)."),
    h3("Rejeição (art. 78)"),
    tb(["A denúncia não é recebida quando", "Observação"], [0.55, 0.45], [
        ("Não contiver os **requisitos** do art. 77", "O juiz pode devolvê-la ao MP para completá-la em **3 dias**"),
        ("O fato narrado **não constituir evidentemente crime** da competência da Justiça Militar", ""),
        ("Já estiver **extinta a punibilidade**", ""),
        ("For **manifesta a incompetência** do juiz ou a **ilegitimidade** do acusador", ""),
    ]),
    nt("Da decisão que **não recebe** a denúncia cabe **recurso em sentido estrito** (art. 516)."),
    h3("Prazos (art. 79)"),
    tb(["Situação", "Prazo para o MP oferecer a denúncia"], [0.32, 0.68], [
        ("**Acusado preso**", "**5 dias**, contados da data do recebimento dos autos"),
        ("**Acusado solto**", "**15 dias**"),
        ("**Prorrogação** (§ 1º)", "Por despacho do juiz, ao **dobro**; ou ao **triplo**, em caso **excepcional** e se o acusado **não estiver preso**"),
        ("**Atraso** (§ 2º)", "Sujeita o membro do MP a **pena disciplinar**, sem prejuízo da responsabilidade penal"),
    ]),
    bl("**Dilação para diligências** (art. 80): o MP pode **requisitar** diretamente de autoridades esclarecimentos e documentos, ou pedir ao juiz que "
       "os requisite.",
       "Se o MP pedir o **arquivamento** e o juiz **discordar**, os autos sobem ao **procurador-geral**, que oferece a denúncia, designa outro membro "
       "ou insiste no arquivamento (art. 397)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Ação **pública**, por **denúncia** do MP; **obrigatória** e **indisponível**.",
       "**Requisição** só nos crimes contra a **segurança externa** (CPM, arts. 136 a 141).",
       "Processo: **começa** com o recebimento da denúncia e se **efetiva** com a citação.",
       "Atos do juiz **impedido**: **inexistentes**.",
       "Assistente: **não arrola** testemunhas; só recorre do **indeferimento** da assistência.",
       "Denúncia: até **6 testemunhas**; prazos de **5 (preso)** e **15 (solto)** dias; triplo só com acusado **solto**."),
]

QUIZ = quiz([
    ("C", "A ação penal militar é pública e somente pode ser promovida por denúncia do Ministério Público.", "Art. 29."),
    ("E", "Apresentada a denúncia, o Ministério Público pode desistir da ação penal militar se novas provas indicarem a inocência do acusado.",
     "O MP não pode desistir da ação (art. 32); pode, porém, opinar pela absolvição."),
    ("C", "A denúncia deve ser apresentada sempre que houver prova de fato que, em tese, constitua crime e indícios de autoria.", "Art. 30."),
    ("E", "No processo penal militar, os crimes contra a honra são de ação penal privada.", "Não há ação privada no CPPM; a ação é pública (art. 29)."),
    ("C", "O processo penal militar inicia-se com o recebimento da denúncia e efetiva-se com a citação do acusado.", "Art. 35."),
    ("E", "Os atos praticados por juiz impedido são válidos até que a parte prejudicada argua o impedimento.", "São inexistentes (art. 37, parágrafo único)."),
    ("C", "A suspeição não pode ser reconhecida quando a parte injuria o juiz de propósito para provocá-la.", "Art. 41."),
    ("E", "O assistente de acusação pode arrolar testemunhas, desde que o faça antes do interrogatório.", "Não pode arrolar testemunhas (art. 65, § 1º)."),
    ("C", "A denúncia deve conter o rol de testemunhas, em número não superior a seis.", "Art. 77, *h*."),
    ("E", "Estando o acusado preso, o MP tem quinze dias para oferecer a denúncia.", "São 5 dias com o acusado preso e 15 com ele solto (art. 79)."),
    ("C", "Nos crimes contra a segurança externa praticados por militar, previstos nos arts. 136 a 141 do CPM, a ação penal depende de requisição.", "Art. 31."),
    ("E", "O MP que opina pela absolvição em alegações finais vincula o Conselho de Justiça, que não pode condenar o acusado.",
     "O Conselho pode condenar mesmo com o parecer absolutório (art. 437, *b*)."),
    ("C", "Nenhum acusado, ainda que ausente ou foragido, será processado ou julgado sem defensor.", "Art. 71."),
    ("E", "O assistente de acusação pode apelar da sentença absolutória quando o MP não recorrer.",
     "No CPPM, o assistente só recorre do despacho que indefere o pedido de assistência (art. 65, § 1º)."),
    ("C", "O corréu no mesmo processo não pode intervir como assistente de acusação.", "Art. 64."),
    ("E", "A prorrogação do prazo da denúncia ao triplo é admitida mesmo quando o acusado está preso.",
     "O triplo só cabe em caso excepcional e se o acusado não estiver preso (art. 79, § 1º)."),
    ("C", "A denúncia não será recebida se já estiver extinta a punibilidade.", "Art. 78, *c*."),
    ("E", "Faltando requisito à denúncia, o juiz deve rejeitá-la definitivamente, sem possibilidade de correção.",
     "Pode devolvê-la ao MP para que a complete em 3 dias (art. 78, § 1º)."),
    ("C", "O acusado oficial conserva as prerrogativas do posto e, se preso, é acompanhado por militar de hierarquia superior.", "Art. 73."),
    ("E", "O ofendido não pode ser admitido como assistente depois de iniciada a instrução criminal.",
     "A assistência é admitida até o trânsito em julgado da sentença (art. 62)."),
], 20)

SOURCES = ["CPPM, arts. 29 a 81, 397, 437 e 512, com a redação da Lei 14.752/2023 no art. 71; CF, art. 5º, LIX.", SRC_A]
