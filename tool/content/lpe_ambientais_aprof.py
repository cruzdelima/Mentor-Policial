# -- coding: utf-8 --
"""Legislação Penal Especial · Crimes ambientais (Lei 9.605/1998) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-12"

MATERIAL = material(
    "lpe-ambientais-02", "LPE", TOPIC, "aprofundado",
    "Crimes ambientais (Lei 9.605/1998)", "Legislação Penal Especial · Meio ambiente",
    "lpe_crimes_ambientais_aprofundado", "LPE_Crimes_Ambientais_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 9.605/1998",
    ["Crimes", "ambientais"],
    ["Responsabilidade da pessoa jurídica, penas, transação e suspensão com reparação do dano, crimes contra a fauna (maus-tratos a cães e gatos),",
     "a flora (incêndio), poluição, ordenamento urbano e administração ambiental, com 20 questões no estilo Cebraspe."],
    [("01", "Parte geral", "pessoa jurídica, dupla imputação e desconsideração"),
     ("02", "Penas e processo", "restritivas, sursis, transação e suspensão"),
     ("03", "Fauna", "caça, maus-tratos e pesca"),
     ("04", "Flora e poluição", "APP, incêndio, balões, madeira e poluição"),
     ("05", "Urbano e administração", "pichação, licenças, laudos falsos e competência"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 9.605/1998 (Crimes ambientais) — Legislação Penal Especial",
    "Base: CF, art. 225, § 3º; Lei 9.605/1998 (com as Leis 14.064/2020, 14.944/2024 e 15.190/2025); STF, RE 548.181 e RE 835.558.", 110)

THEORY = [
    exam("Como estudar este material",
         "Na fiscalização das rodovias, a PRF flagra transporte de **madeira sem licença**, **animais silvestres**, **carvão** e **pescado**. A banca "
         "cobra a **responsabilidade penal da pessoa jurídica** (sem dupla imputação), as regras especiais de **transação** e **suspensão** (dependem da "
         "reparação do dano) e as penas dos crimes mais comuns, como os **maus-tratos a cães e gatos** e o **incêndio**."),

    h2("1. Parte geral"),
    bl("**Responsabilidade da pessoa jurídica** (CF, art. 225, § 3º; art. 3º): a PJ responde penalmente quando a infração é cometida por **decisão de seu "
       "representante legal ou contratual**, ou de seu órgão colegiado, **no interesse ou benefício** da entidade. Não exclui a responsabilidade das "
       "pessoas físicas autoras, coautoras ou partícipes.",
       "**Dupla imputação**: o STF (RE 548.181) e o STJ **dispensam** a imputação simultânea da pessoa física: a PJ pode ser processada sozinha.",
       "**Desconsideração** da personalidade jurídica sempre que ela for obstáculo ao ressarcimento dos prejuízos (art. 4º).",
       "Responde também quem, sabendo da conduta criminosa de outrem, **deixa de impedir** sua prática quando podia agir para evitá-la: diretor, "
       "administrador, membro de conselho, auditor, gerente, preposto ou mandatário (art. 2º).",
       "**Ação penal**: **pública incondicionada** (art. 26).",
       "**Insignificância**: admitida **excepcionalmente** pelo STF e pelo STJ (por exemplo, pesca de pouquíssimos peixes sem dano relevante), não como regra."),

    h2("2. Penas e regras processuais"),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Restritivas** (art. 7º)", "São **autônomas** e substituem a privativa quando o crime for **culposo** ou a pena aplicada for **inferior a 4 anos**"),
        ("**Espécies** (art. 8º)", "Prestação de serviços à comunidade; **interdição temporária de direitos** (5 anos nos dolosos, 3 nos culposos); suspensão de "
         "atividades; prestação pecuniária; **recolhimento domiciliar**"),
        ("**Pessoa jurídica** (arts. 21 a 24)", "Multa; restritivas (suspensão de atividades, interdição de estabelecimento, **proibição de contratar** com o "
         "Poder Público por até **10 anos**); prestação de serviços à comunidade; **liquidação forçada** da PJ constituída para crimes ambientais"),
        ("**Sursis** (art. 16)", "Cabe nas condenações a pena privativa **não superior a 3 anos** (no CP, 2 anos)"),
        ("**Transação** (art. 27)", "Só pode ser proposta se houver **prévia composição do dano ambiental**, salvo comprovada impossibilidade"),
        ("**Suspensão do processo** (art. 28)", "A extinção da punibilidade depende de **laudo de constatação de reparação** do dano; se incompleta, o período de "
         "prova é prorrogado"),
        ("**Atenuantes** (art. 14)", "Baixo grau de instrução; **arrependimento** com reparação espontânea; **comunicação prévia** do perigo; colaboração com a "
         "fiscalização"),
    ]),

    h2("3. Crimes contra a fauna"),
    tb(["Artigo", "Conduta", "Pena"], [0.1, 0.66, 0.24], [
        ("**29**", "**Matar, perseguir, caçar, apanhar, utilizar** espécimes da fauna silvestre sem permissão; vender, **transportar**, ter em cativeiro "
         "espécimes ou produtos sem licença. Na **guarda doméstica** de espécie **não ameaçada**, o juiz pode deixar de aplicar a pena (**perdão judicial**)",
         "Detenção 6 meses a 1 ano e multa"),
        ("**30**", "Exportar **peles e couros** de anfíbios e répteis em bruto, sem autorização", "Reclusão 1 a 3"),
        ("**32**", "Praticar ato de **abuso ou maus-tratos**, ferir ou mutilar animais silvestres, domésticos ou domesticados; experiência dolorosa em animal vivo "
         "quando houver alternativa", "Detenção 3 meses a 1 ano e multa"),
        ("**32, § 1º-A**", "Maus-tratos a **cão ou gato** (Lei 14.064/2020)", "**Reclusão 2 a 5**, multa e **proibição da guarda**"),
        ("**34**", "**Pescar** em período ou local proibidos, espécimes com tamanho inferior ao permitido, ou **transportar** e comercializar pescado proibido",
         "Detenção 1 a 3 ou multa"),
        ("**35**", "Pescar com **explosivos** ou **substâncias tóxicas**", "Reclusão 1 a 5"),
    ]),
    p("Nos maus-tratos, a pena aumenta de **1/6 a 1/3** se ocorre a **morte** do animal (§ 2º). O tráfico **internacional** de animais silvestres é de "
      "competência da **Justiça Federal** (STF, RE 835.558)."),

    h2("4. Crimes contra a flora e poluição"),
    tb(["Artigo", "Conduta", "Pena"], [0.1, 0.66, 0.24], [
        ("**38**", "Destruir ou danificar **floresta de preservação permanente**, ainda que em formação (culposo: pena reduzida à metade)", "Detenção 1 a 3, ou "
         "multa, ou ambas"),
        ("**41**", "Provocar **incêndio** em **floresta** ou em demais formas de **vegetação** (redação atualizada pela Lei 14.944/2024). Culposo: detenção de 6 "
         "meses a 1 ano e multa", "**Reclusão 2 a 4** e multa"),
        ("**42**", "Fabricar, vender, transportar ou **soltar balões** que possam provocar incêndios", "Detenção 1 a 3 ou multa, ou ambas"),
        ("**46**", "Receber ou adquirir **madeira, lenha, carvão** e outros produtos de origem vegetal **sem exigir a licença**; vender, **transportar** ou "
         "guardar esses produtos sem licença válida", "Detenção 6 meses a 1 ano e multa"),
        ("**50-A**", "**Desmatar** floresta, plantada ou nativa, em **terras de domínio público** ou devolutas, sem autorização", "Reclusão 2 a 4 e multa"),
        ("**54**", "Causar **poluição** de qualquer natureza em níveis que resultem ou possam resultar em danos à saúde humana, mortandade de animais ou destruição "
         "significativa da flora (formas qualificadas: 1 a 5)", "Reclusão 1 a 4 e multa"),
        ("**56**", "Produzir, transportar, armazenar ou usar **produto tóxico** perigoso em desacordo com as exigências legais", "Reclusão 1 a 4 e multa"),
        ("**60**", "Construir, reformar, ampliar ou fazer funcionar estabelecimento potencialmente poluidor **sem licença** (redação da Lei 15.190/2025; aumento "
         "até o dobro se a atividade exigir estudo prévio de impacto ambiental)", "Detenção 6 meses a 2, ou multa, ou ambas"),
    ]),

    h2("5. Ordenamento urbano, administração ambiental e competência"),
    bl("**Pichação** (art. 65): pichar ou por outro meio conspurcar edificação ou monumento urbano: detenção de 3 meses a 1 ano e multa. O **grafite** "
       "realizado com o objetivo de valorizar o patrimônio, com **autorização** do proprietário (e do órgão competente, se for bem público), **não** é crime.",
       "**Art. 62**: destruir bem especialmente protegido por lei, ato administrativo ou decisão judicial (arquivo, museu, biblioteca): reclusão de 1 a 3.",
       "**Art. 66**: funcionário público que faz **afirmação falsa** ou enganosa, omite a verdade ou sonega informações em procedimento de licenciamento: "
       "reclusão de 1 a 3.",
       "**Art. 67**: funcionário que **concede licença** ou autorização em desacordo com as normas ambientais: detenção de 1 a 3 (admite forma culposa).",
       "**Art. 69**: **obstar ou dificultar** a ação fiscalizadora do Poder Público: detenção de 1 a 3.",
       "**Art. 69-A**: elaborar ou apresentar **estudo, laudo ou relatório** ambiental **falso** ou enganoso no licenciamento: reclusão de 3 a 6.",
       "**Competência**: em regra, **Justiça Estadual**. Será **Federal** quando houver lesão a bens, serviços ou interesse da **União** (unidade de "
       "conservação federal, rio interestadual, terras indígenas, mar territorial) ou caráter **transnacional**. A simples fiscalização pelo IBAMA não "
       "basta para atrair a Justiça Federal."),

    h2("6. Como o Cebraspe cobra"),
    bl("PJ responde penalmente sem dupla imputação; ação pública incondicionada.",
       "Transação exige prévia composição do dano; suspensão depende de laudo de reparação.",
       "Sursis até 3 anos; restritivas para pena inferior a 4 anos ou crime culposo.",
       "Maus-tratos a cão ou gato: reclusão 2 a 5; demais animais: detenção 3 meses a 1 ano.",
       "Incêndio: reclusão 2 a 4; madeira sem licença: art. 46; grafite autorizado não é crime."),
]

QUIZ = quiz([
    ("C", "A pessoa jurídica pode ser responsabilizada penalmente por crime ambiental cometido por decisão de seu representante legal, no seu interesse "
     "ou benefício.", "Art. 3º."),
    ("E", "Segundo o STF, a pessoa jurídica só pode ser processada por crime ambiental se houver imputação simultânea da pessoa física responsável.",
     "Dispensa a dupla imputação (RE 548.181)."),
    ("C", "Os crimes ambientais da Lei 9.605/1998 são de ação penal pública incondicionada.", "Art. 26."),
    ("E", "A transação penal nos crimes ambientais independe da composição do dano ambiental.", "Exige prévia composição (art. 27)."),
    ("C", "Na suspensão condicional do processo por crime ambiental, a extinção da punibilidade depende de laudo de constatação da reparação do dano.",
     "Art. 28."),
    ("E", "O sursis, nos crimes ambientais, só é cabível para condenações não superiores a 2 anos.", "Até 3 anos (art. 16)."),
    ("C", "As penas restritivas de direitos substituem a privativa de liberdade nos crimes ambientais culposos ou quando a pena aplicada for inferior a 4 "
     "anos.", "Art. 7º."),
    ("E", "A pessoa jurídica pode ser proibida de contratar com o Poder Público por até 20 anos.", "Até 10 anos."),
    ("C", "Praticar maus-tratos contra cão é punido com reclusão de 2 a 5 anos, multa e proibição da guarda.", "Art. 32, § 1º-A."),
    ("E", "Os maus-tratos contra animal silvestre têm a mesma pena dos maus-tratos contra cães e gatos.", "Detenção de 3 meses a 1 ano."),
    ("C", "Na guarda doméstica de espécie silvestre não ameaçada de extinção, o juiz pode deixar de aplicar a pena.", "Perdão judicial (art. 29, § 2º)."),
    ("E", "Pescar com explosivos é punido com a mesma pena da pesca em período proibido.", "Reclusão de 1 a 5 (art. 35)."),
    ("C", "Provocar incêndio em floresta ou em demais formas de vegetação é punido com reclusão de 2 a 4 anos e multa.", "Art. 41."),
    ("E", "Soltar balão que possa provocar incêndio em área urbana é fato atípico.", "Art. 42."),
    ("C", "Transportar madeira sem licença válida para todo o tempo da viagem configura crime ambiental.", "Art. 46, parágrafo único."),
    ("E", "O grafite realizado com autorização do proprietário do imóvel configura o crime de pichação.", "Não é crime (art. 65, § 2º)."),
    ("C", "Apresentar laudo ambiental falso no licenciamento é crime punido com reclusão de 3 a 6 anos.", "Art. 69-A."),
    ("E", "Os crimes ambientais são sempre de competência da Justiça Federal, por envolverem bem de uso comum do povo.", "Em regra, estadual."),
    ("C", "O tráfico internacional de animais silvestres é de competência da Justiça Federal.", "STF, RE 835.558."),
    ("E", "O princípio da insignificância nunca é admitido em crimes ambientais.", "Admitido excepcionalmente."),
], 20)

SOURCES = ["CF, art. 225, § 3º; Lei 9.605/1998, arts. 2º a 69-A (com as Leis 14.064/2020, 14.944/2024 e 15.190/2025); STF, RE 548.181 e RE 835.558.", SRC_A]
