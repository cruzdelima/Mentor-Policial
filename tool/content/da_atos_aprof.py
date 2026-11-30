# -- coding: utf-8 --
"""Direito Administrativo · Atos administrativos — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-atos-02", "DA", "DA-07", "aprofundado",
    "Atos administrativos", "Direito Administrativo · Atos administrativos",
    "administrativo_atos_aprofundado", "Administrativo_Atos_Administrativos_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Atos administrativos",
    ["Atos", "administrativos"],
    ["Conceito, elementos, atributos, classificação, espécies, convalidação e extinção",
     "(anulação, revogação, cassação), com 20 questões no estilo Cebraspe."],
    [("01", "Elementos", "competência, finalidade, forma, motivo e objeto"),
     ("02", "Atributos", "presunção, imperatividade, autoexecutoriedade, tipicidade"),
     ("03", "Classificação e espécies", "vinculados, discricionários, licença, autorização"),
     ("04", "Extinção e convalidação", "anulação, revogação, cassação e saneamento"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Atos administrativos: elementos, atributos, classificação, espécies, convalidação e extinção — Direito Administrativo",
    "Base: Lei 4.717/1965 (art. 2º), Lei 9.784/1999 (arts. 50 a 55), súmulas do STF e doutrina.", 180)

THEORY = [
    exam("Como estudar este material",
         "É o assunto mais cobrado de Direito Administrativo. Decore os **cinco elementos** (COM-FI-FOR-M-OB), os **atributos** (PATI), a "
         "diferença entre **anulação e revogação** e o que pode ser **convalidado** (competência e forma, em regra). Licença × autorização "
         "e permissão também caem muito."),

    h2("1. Conceito e fatos administrativos"),
    bl("**Ato administrativo** é a manifestação unilateral de vontade da Administração (ou de quem lhe faça as vezes), que, agindo nessa "
       "qualidade, tem por fim imediato **adquirir, resguardar, transferir, modificar, extinguir e declarar direitos**, ou impor obrigações, "
       "sob regime de **direito público** e sujeita a **controle judicial**.",
       "**Fato administrativo** é a atividade **material** da Administração (ex.: pavimentar uma rua, demolir um prédio) — não é declaração de "
       "vontade.",
       "**Atos da Administração** é expressão mais ampla: inclui atos de direito privado (ex.: locação de imóvel pela Administração) e atos "
       "políticos.",
       "**Silêncio** administrativo não é ato: só produz efeitos quando a **lei** assim determinar."),

    h2("2. Elementos (requisitos de validade)"),
    p("Pela Lei da Ação Popular (Lei 4.717/1965, art. 2º), os elementos são **cinco**:"),
    tb(["Elemento", "Conceito", "Vinculado?", "Vício típico"], [0.15, 0.43, 0.14, 0.28], [
        ("**Competência** (sujeito)", "Poder atribuído por **lei** ao agente para praticar o ato. É **irrenunciável**, **imprescritível** e **improrrogável**; "
         "pode ser **delegada** ou **avocada**", "Sim", "Excesso de poder; usurpação de função; função de fato"),
        ("**Finalidade**", "O **interesse público** (sentido amplo) e o resultado específico previsto na lei (sentido estrito)", "Sim", "Desvio de finalidade"),
        ("**Forma**", "O modo de exteriorização (em regra, **escrita**) e as formalidades do procedimento", "Sim (em regra)", "Vício de forma; falta de motivação obrigatória"),
        ("**Motivo**", "A situação de **fato e de direito** que autoriza ou exige o ato", "Vinculado ou discricionário", "Motivo inexistente ou falso"),
        ("**Objeto** (conteúdo)", "O efeito jurídico imediato: o que o ato **determina** (ex.: a demissão, a licença)", "Vinculado ou discricionário", "Objeto ilícito, impossível ou indeterminado"),
    ]),
    key("Mnemônico: COM-FI-FOR-M-OB",
        "**COM**petência, **FI**nalidade, **FOR**ma: sempre **vinculados**. **M**otivo e **OB**jeto: onde mora o **mérito** dos atos discricionários "
        "(conveniência e oportunidade)."),
    bl("**Motivo × motivação**: motivo é o fato; **motivação** é a **exposição** dos motivos, que integra a **forma**.",
       "A Lei 9.784/1999 (art. 50) exige motivação, com indicação dos fatos e fundamentos jurídicos, quando os atos: neguem, limitem ou afetem "
       "direitos; imponham deveres, encargos ou **sanções**; decidam processos de concurso ou seleção; dispensem ou declarem inexigível licitação; "
       "decidam recursos; deixem de aplicar jurisprudência firmada; importem anulação, revogação, suspensão ou convalidação.",
       "**Motivação aliunde** (per relationem): admite-se que o ato remeta a pareceres ou decisões anteriores, que passam a integrá-lo (art. 50, § 1º).",
       "**Agente de fato** (investidura irregular): os atos praticados perante terceiros de **boa-fé** são mantidos (teoria da aparência)."),

    h2("3. Atributos (PATI)"),
    tb(["Atributo", "Significado", "Presente em"], [0.24, 0.5, 0.26], [
        ("**Presunção de legitimidade e veracidade**", "Presume-se que o ato foi praticado conforme a lei e que os fatos alegados são verdadeiros. É "
         "presunção **relativa** (juris tantum): **inverte o ônus da prova**", "**Todos** os atos"),
        ("**Autoexecutoriedade**", "A Administração executa o ato **sem ordem judicial**", "Só quando a **lei** prevê ou em **urgência**"),
        ("**Tipicidade**", "O ato deve corresponder a figuras **definidas em lei** para produzir determinado resultado (Di Pietro)", "Atos unilaterais"),
        ("**Imperatividade** (poder extroverso)", "O ato se **impõe** ao particular, independentemente da sua concordância, criando obrigações", "Atos que impõem "
         "obrigações; **não** está nos atos **enunciativos** nem nos **negociais** (licença, autorização)"),
    ]),
    nt("Alguns autores separam a autoexecutoriedade em **exigibilidade** (meios indiretos de coerção, como a multa) e **executoriedade** (meios "
       "diretos, como a demolição ou a apreensão)."),

    h2("4. Classificação"),
    tb(["Critério", "Tipos"], [0.24, 0.76], [
        ("Destinatários", "**Gerais** (abstratos, para todos: regulamentos) × **individuais** (destinatários certos: nomeação)"),
        ("Liberdade", "**Vinculados** × **discricionários**"),
        ("Formação da vontade", "**Simples** (um órgão) × **complexos** (dois ou mais órgãos se fundem para formar **um só ato**: ex.: nomeação de "
         "Ministro do STF, que depende do Senado e do Presidente) × **compostos** (um ato principal e outro **acessório** que o aprova ou ratifica: ex.: "
         "ato que depende de visto ou homologação)"),
        ("Efeitos", "**Constitutivos** (criam, modificam ou extinguem direitos) × **declaratórios** (reconhecem situação preexistente) × **enunciativos**"),
        ("Prerrogativas", "**De império** (supremacia: desapropriação) × **de gestão** (administração de bens e serviços, sem supremacia) × **de expediente**"),
        ("Exequibilidade", "**Perfeito** (completou o ciclo de formação), **válido** (conforme a lei), **eficaz** (apto a produzir efeitos), **pendente** "
         "(sujeito a termo ou condição), **consumado** (já produziu todos os efeitos)"),
    ]),

    h2("5. Espécies"),
    tb(["Espécie", "Exemplos"], [0.22, 0.78], [
        ("**Normativos**", "Decretos, regulamentos, regimentos, resoluções, instruções normativas"),
        ("**Ordinatórios**", "Disciplinam o funcionamento interno: instruções, circulares, avisos, **portarias**, ordens de serviço, ofícios, despachos"),
        ("**Negociais**", "Coincidem a vontade da Administração e a pretensão do particular: **licença**, **autorização**, **permissão**, aprovação, visto, "
         "homologação, dispensa, renúncia"),
        ("**Enunciativos**", "Certificam ou atestam fatos, ou emitem opinião: **certidões**, **atestados**, **pareceres**, apostilas"),
        ("**Punitivos**", "Aplicam sanções: multa, interdição de atividade, destruição de coisas, penalidades disciplinares"),
    ]),
    tb(["", "Licença", "Autorização", "Permissão (de uso)"], [0.16, 0.28, 0.28, 0.28], [
        ("Natureza", "**Vinculado**", "**Discricionário**", "**Discricionário**"),
        ("Precariedade", "**Definitivo** (não pode ser revogado à vontade; gera direito)", "**Precário**", "**Precário**"),
        ("Interesse", "Do particular, que preenche os requisitos legais", "Predominantemente do **particular**", "Interesse do particular e **também público**"),
        ("Exemplos", "Licença para construir, para dirigir (CNH), para exercer profissão", "Porte de arma, uso de bem público para festa privada", "Banca de jornal em calçada, feira"),
    ]),
    trap("Pegadinha: licença × autorização",
         "**Licença** = **vinculada** e **definitiva**: preenchidos os requisitos, o particular **tem direito**. **Autorização** = **discricionária** e "
         "**precária**. A banca inverte. Atenção: a **permissão de serviço público** é **contrato** (Lei 8.987/1995), não ato unilateral."),

    h2("6. Extinção dos atos"),
    tb(["Forma", "Motivo", "Quem", "Efeitos"], [0.16, 0.34, 0.24, 0.26], [
        ("**Anulação** (invalidação)", "**Ilegalidade**", "**Administração** (de ofício ou provocada) **ou Judiciário**", "**Ex tunc** (retroage), "
         "ressalvados terceiros de boa-fé"),
        ("**Revogação**", "**Conveniência e oportunidade** (mérito) de ato **válido**", "**Só a Administração** que praticou o ato", "**Ex nunc** (não retroage); respeita direitos adquiridos"),
        ("**Cassação**", "O **beneficiário descumpriu** as condições para manter o ato", "Administração", "Ex nunc"),
        ("**Caducidade**", "**Lei nova** torna incompatível a situação antes permitida", "—", "Ex nunc"),
        ("**Contraposição**", "Ato posterior de efeitos opostos (ex.: exoneração extingue os efeitos da nomeação)", "Administração", "Ex nunc"),
    ]),
    key("Não podem ser revogados",
        "Atos **vinculados**; atos que já **exauriram** seus efeitos (consumados); atos que geraram **direitos adquiridos** (Súmula 473 do STF); atos "
        "**enunciativos** (certidões, atestados, pareceres); atos que integram um **procedimento** já superado (preclusão); atos **complexos** por um "
        "só dos órgãos; e quando **exaurida a competência** da autoridade."),
    bl("O Judiciário **não revoga** atos de outros Poderes; só **anula**. Mas revoga os **seus próprios** atos administrativos.",
       "Prazo para a Administração **anular** atos que geram efeitos favoráveis: **5 anos**, salvo **má-fé** (Lei 9.784/1999, art. 54)."),

    h2("7. Convalidação (saneamento)"),
    bl("Correção, com efeitos **retroativos** (ex tunc), de ato com **vício sanável**, desde que **não acarrete lesão ao interesse público nem "
       "prejuízo a terceiros** (Lei 9.784/1999, art. 55).",
       "Vícios **sanáveis**: de **competência** (desde que **não** seja competência **exclusiva**) e de **forma** (desde que a forma **não** seja "
       "**essencial** à validade do ato). É a **ratificação** pela autoridade competente.",
       "Vícios **insanáveis**: **finalidade**, **motivo** e **objeto** (ilícito). Para o objeto, admite-se às vezes a **conversão** (sanatória), "
       "que transforma o ato inválido em outro, válido, de categoria diferente.",
       "A convalidação é, para a Lei 9.784/1999, uma **faculdade** (“poderão ser convalidados”); parte da doutrina (Weida Zancaner) entende que é "
       "**dever** quando possível.",
       "**Estabilização**: decorrido o prazo do art. 54, o ato ilegal favorável se torna inatacável pela Administração (salvo má-fé)."),

    h2("8. Como o Cebraspe cobra"),
    bl("**Elementos**: competência, finalidade e forma vinculados; motivo e objeto, mérito.",
       "**Motivo × motivação**; teoria dos motivos determinantes; art. 50 da Lei 9.784/1999.",
       "**Atributos**: presunção (todos, relativa); imperatividade (não nos negociais e enunciativos); autoexecutoriedade (lei ou urgência).",
       "**Complexo × composto**; perfeito × válido × eficaz.",
       "**Licença** (vinculada, definitiva) × **autorização** (discricionária, precária).",
       "**Anulação** (ilegal, ex tunc, Administração ou Judiciário) × **revogação** (mérito, ex nunc, só Administração).",
       "**Convalidação**: competência não exclusiva e forma não essencial."),
]

QUIZ = quiz([
    ("C", "São elementos do ato administrativo a competência, a finalidade, a forma, o motivo e o objeto.",
     "Lei 4.717/1965, art. 2º."),
    ("E", "Nos atos discricionários, a competência e a finalidade integram o mérito administrativo, podendo ser livremente escolhidas pelo administrador.",
     "Competência, finalidade e forma são vinculadas; o mérito está no motivo e no objeto."),
    ("C", "Motivo é a situação de fato e de direito que autoriza a prática do ato; motivação é a exposição desses motivos.",
     "A motivação integra a forma."),
    ("E", "A presunção de legitimidade dos atos administrativos é absoluta, não admitindo prova em contrário.",
     "É relativa (juris tantum); inverte o ônus da prova."),
    ("C", "A imperatividade não está presente nos atos negociais, como a licença e a autorização, nem nos atos enunciativos.",
     "Esses atos não impõem obrigações ao particular contra a sua vontade."),
    ("E", "Todo ato administrativo é dotado de autoexecutoriedade, independentemente de previsão legal.",
     "A autoexecutoriedade existe quando a lei a prevê ou em situação de urgência."),
    ("C", "A licença é ato vinculado e definitivo, enquanto a autorização é ato discricionário e precário.",
     "Preenchidos os requisitos, o particular tem direito à licença."),
    ("E", "A revogação do ato administrativo produz efeitos retroativos e pode ser feita pelo Poder Judiciário no controle dos atos do Executivo.",
     "A revogação produz efeitos ex nunc e é privativa da Administração que praticou o ato."),
    ("C", "A anulação decorre de ilegalidade e pode ser declarada pela própria Administração ou pelo Poder Judiciário.",
     "Efeitos, em regra, ex tunc."),
    ("E", "Os atos vinculados podem ser revogados por motivo de conveniência e oportunidade.",
     "Atos vinculados não podem ser revogados: não há juízo de mérito."),

    ("C", "Os atos que apresentarem defeitos sanáveis poderão ser convalidados pela própria Administração, em decisão na qual se evidencie não acarretarem lesão ao interesse público nem prejuízo a terceiros.",
     "Lei 9.784/1999, art. 55."),
    ("E", "O vício de finalidade pode ser convalidado pela autoridade superior, desde que não haja prejuízo a terceiros.",
     "Vícios de finalidade, motivo e objeto são insanáveis."),
    ("C", "O vício de competência pode ser convalidado, salvo se se tratar de competência exclusiva.",
     "Ratificação pela autoridade competente."),
    ("E", "A cassação é a extinção do ato administrativo em razão da superveniência de lei que torna inadmissível a situação antes permitida.",
     "Essa é a caducidade. A cassação decorre do descumprimento, pelo beneficiário, das condições do ato."),
    ("C", "O ato complexo resulta da manifestação de dois ou mais órgãos, cujas vontades se fundem para formar um único ato.",
     "Ex.: nomeação de ministro do STF."),
    ("E", "O ato composto é aquele formado pela vontade de dois ou mais órgãos que se fundem em ato único, sem relação de acessoriedade.",
     "Essa é a definição de ato complexo. No composto, há um ato principal e outro acessório (visto, aprovação)."),
    ("C", "As certidões, os atestados e os pareceres são atos enunciativos e, por isso, não podem ser revogados.",
     "Não há juízo de conveniência a revogar."),
    ("E", "O silêncio da Administração produz, em regra, efeitos de deferimento do pedido do particular.",
     "O silêncio só produz efeitos quando a lei o determinar."),
    ("C", "A Lei 9.784/1999 exige motivação dos atos administrativos que imponham ou agravem deveres, encargos ou sanções.",
     "Art. 50, II."),
    ("E", "Ato perfeito é aquele que está em conformidade com a lei, ainda que não tenha concluído seu ciclo de formação.",
     "Perfeito é o ato que concluiu o ciclo de formação; conformidade com a lei é validade."),
], 20)

SOURCES = [
    "Lei 4.717/1965, art. 2º; Lei 9.784/1999, arts. 11 a 17 e 50 a 55; Lei 8.987/1995.",
    "Supremo Tribunal Federal: Súmulas 346 e 473.",
    "Doutrina: Di Pietro, Direito administrativo; Hely Lopes Meirelles, Direito administrativo brasileiro; Bandeira de Mello, Curso de direito "
    "administrativo; Weida Zancaner, Da convalidação e da invalidação dos atos administrativos.",
    SRC_A,
]
