# -- coding: utf-8 --
"""Direito Administrativo · Poderes administrativos e poder de polícia — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-poderes-02", "DA", "DA-06", "aprofundado",
    "Poderes administrativos e poder de polícia", "Direito Administrativo · Poderes administrativos",
    "administrativo_poderes_aprofundado", "Administrativo_Poderes_Administrativos_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Poderes administrativos",
    ["Poderes", "administrativos"],
    ["Uso e abuso de poder, discricionariedade e vinculação, poderes regulamentar, hierárquico,",
     "disciplinar e de polícia, com 20 questões no estilo Cebraspe."],
    [("01", "Uso e abuso", "excesso de poder e desvio de finalidade"),
     ("02", "Vinculado e discricionário", "mérito administrativo e seus limites"),
     ("03", "Regulamentar e hierárquico", "decretos, delegação e avocação"),
     ("04", "Disciplinar e de polícia", "sanções, atributos e ciclo de polícia"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Poderes administrativos: uso e abuso; discricionariedade e vinculação; regulamentar; hierárquico; disciplinar; de polícia — Direito Administrativo",
    "Base: Constituição Federal, Código Tributário Nacional (art. 78), Lei 9.784/1999 e jurisprudência do STF e do STJ.", 150)

THEORY = [
    exam("Como estudar este material",
         "Para quem vai ser oficial, o **poder de polícia** é o coração do assunto: conceito do art. 78 do CTN, **atributos**, **ciclo de polícia** "
         "e **delegação**. A banca também cobra **abuso de poder** (excesso × desvio) e a diferença entre poder **hierárquico** e **disciplinar**."),

    h2("1. Natureza: poderes-deveres"),
    bl("Os poderes administrativos são **instrumentos** para a realização do interesse público, e não privilégios do agente.",
       "Por isso são **poderes-deveres** (deveres-poderes): o agente **não pode deixar de exercê-los** quando a lei exige. A omissão também é ilegal.",
       "São **irrenunciáveis** e devem ser exercidos nos **limites da lei**."),

    h2("2. Uso e abuso de poder"),
    tb(["Espécie de abuso", "O que é", "Vício do ato"], [0.22, 0.5, 0.28], [
        ("**Excesso de poder**", "O agente atua **além da sua competência**", "**Competência**"),
        ("**Desvio de poder** (desvio de finalidade)", "O agente é competente, mas atua com **finalidade diversa** do interesse público ou da prevista na lei "
         "(ex.: remover servidor para puni-lo)", "**Finalidade**"),
        ("**Omissão**", "O agente **deixa de agir** quando devia", "—"),
    ]),
    nt("O abuso de poder pode ser combatido por **mandado de segurança** (art. 5º, LXIX), **direito de petição** (art. 5º, XXXIV, a) e, conforme "
       "o caso, configura crime da **Lei 13.869/2019** (abuso de autoridade)."),

    h2("3. Poder vinculado e poder discricionário"),
    tb(["", "Vinculado", "Discricionário"], [0.18, 0.41, 0.41], [
        ("Liberdade", "**Nenhuma**: a lei define todos os elementos", "Margem de escolha quanto à **conveniência e oportunidade** (mérito)"),
        ("Exemplos", "Licença para construir, aposentadoria compulsória, concessão de licença para dirigir a quem preenche os requisitos",
         "Autorização de uso de bem público, escolha do momento de uma operação, nomeação para cargo em comissão"),
        ("Controle judicial", "Pleno (legalidade)", "Só da **legalidade**: o Judiciário **não** substitui o **mérito**, mas controla a razoabilidade e a "
         "proporcionalidade, os **motivos** e a **finalidade**"),
    ]),
    bl("A discricionariedade não é **arbitrariedade**: a liberdade existe **dentro da lei**. Ato arbitrário é ilegal.",
       "Elementos sempre **vinculados**: **competência**, **finalidade** e **forma**. O **mérito** está no **motivo** e no **objeto** dos atos discricionários.",
       "**Teoria dos motivos determinantes**: se a Administração declara um motivo, fica vinculada a ele; motivo falso ou inexistente invalida o ato, "
       "mesmo quando a motivação não era obrigatória (ex.: exoneração de cargo em comissão por suposta falta funcional inexistente)."),

    h2("4. Poder regulamentar (normativo)"),
    bl("Competência do Chefe do Executivo para expedir **decretos e regulamentos** para a **fiel execução das leis** (art. 84, IV). Esse poder é "
       "**indelegável** (art. 84, parágrafo único).",
       "O regulamento de execução **não pode inovar** na ordem jurídica: não cria direitos nem obrigações que a lei não previu. Se extrapolar, "
       "o **Congresso** pode **sustar** o ato (art. 49, V).",
       "**Decreto autônomo** (art. 84, VI, incluído pela EC 32/2001): dispõe sobre a organização e o funcionamento da administração federal, "
       "**sem aumento de despesa nem criação ou extinção de órgãos**, e sobre a **extinção de cargos ou funções vagos**. Essas matérias **podem "
       "ser delegadas** aos Ministros, ao PGR e ao AGU.",
       "Em sentido amplo, o poder normativo abrange também **resoluções, portarias, instruções normativas** e os atos das **agências reguladoras**."),

    h2("5. Poder hierárquico"),
    p("É o poder de **organizar, distribuir e escalonar** as funções dos órgãos e de **ordenar e rever** a atuação dos subordinados, dentro da "
      "**mesma pessoa jurídica**. Dele decorrem:"),
    bl("**Dar ordens** e **fiscalizar** os subordinados (o subordinado deve cumprir, salvo ordens **manifestamente ilegais**).",
       "**Rever** os atos dos subordinados (anular ou revogar).",
       "**Delegar** competências: pode haver delegação a órgãos ou agentes **mesmo não subordinados** hierarquicamente (Lei 9.784/1999, art. 12).",
       "**Avocar** competências: chamar para si a competência do subordinado, em caráter **excepcional e temporário**, por motivos relevantes "
       "devidamente justificados (art. 15)."),
    key("Não podem ser delegados (Lei 9.784/1999, art. 13)",
        "I – a edição de **atos de caráter normativo**; II – a decisão de **recursos administrativos**; III – as matérias de **competência "
        "exclusiva** do órgão ou autoridade. Mnemônico: **NORMA, RECURSO, EXCLUSIVA** (“CE-NO-RE”)."),
    bl("O ato de delegação e sua revogação devem ser **publicados**; a delegação é **revogável a qualquer tempo**; as decisões tomadas por "
       "delegação consideram-se editadas **pelo delegado** (art. 14, § 3º). Contra o ato do delegado, cabe mandado de segurança contra o delegado "
       "(Súmula 510 do STF).",
       "**Não há hierarquia** entre a Administração direta e a indireta (há **tutela**), nem entre os Poderes, nem na função **jurisdicional** e "
       "**legislativa** típicas."),

    h2("6. Poder disciplinar"),
    bl("Poder de **apurar infrações** e **aplicar penalidades** aos **servidores** e às demais pessoas sujeitas à **disciplina administrativa** "
       "(ex.: particulares que **contratam** com a Administração, alunos de escola pública).",
       "**Não** alcança particulares sem vínculo especial com a Administração (para esses, o instrumento é o **poder de polícia**).",
       "É **discricionário** quanto à **escolha e gradação** da pena em alguns casos (quando a lei dá margem), mas é **vinculado** quanto ao "
       "**dever de apurar** e de punir quando comprovada a infração.",
       "Exige **processo** com **contraditório e ampla defesa** e **motivação** da penalidade."),
    trap("Pegadinha: hierárquico × disciplinar",
         "O poder disciplinar **decorre** do hierárquico em relação aos servidores, mas é mais amplo: alcança também **particulares com vínculo "
         "especial** (contratados), que não são subordinados. E a punição de um **particular comum** por infração de trânsito é **poder de polícia**, "
         "não disciplinar."),

    h2("7. Poder de polícia"),
    key("Conceito legal (CTN, art. 78)",
        "Considera-se poder de polícia a atividade da administração pública que, **limitando ou disciplinando direito, interesse ou liberdade**, "
        "regula a prática de ato ou abstenção de fato, em razão de interesse público concernente à **segurança**, à **higiene**, à **ordem**, aos "
        "**costumes**, à disciplina da produção e do mercado, ao exercício de atividades econômicas dependentes de concessão ou autorização do "
        "Poder Público, à **tranquilidade pública** ou ao respeito à propriedade e aos direitos individuais ou coletivos. Seu exercício regular "
        "**justifica a cobrança de taxa** (art. 145, II, da CF)."),
    tb(["", "Polícia administrativa", "Polícia judiciária"], [0.18, 0.41, 0.41], [
        ("Incide sobre", "**Bens, direitos e atividades**", "**Pessoas** (autores de infrações penais)"),
        ("Caráter", "Predominantemente **preventivo** (também repressivo)", "Predominantemente **repressivo** (apuração de crimes)"),
        ("Regime", "Direito Administrativo", "Direito Processual Penal"),
        ("Quem exerce", "Diversos órgãos (vigilância sanitária, Detran, fiscais, **Polícia Militar** no policiamento ostensivo)", "Polícia Civil e Federal (e a polícia judiciária militar nos crimes militares)"),
    ]),
    tb(["Atributo", "Significado"], [0.26, 0.74], [
        ("**Discricionariedade**", "Em regra, há margem quanto ao momento, à forma e aos meios (mas há atos de polícia vinculados, como a licença)"),
        ("**Autoexecutoriedade**", "A Administração executa suas decisões **sem ordem judicial** (ex.: apreensão de mercadoria estragada, dissolução de "
         "reunião ilícita). A **multa**, porém, não pode ser cobrada à força: exige execução judicial"),
        ("**Coercibilidade**", "As medidas são **impostas** ao particular, independentemente da sua concordância, inclusive com uso moderado da força"),
    ]),
    tb(["Ciclo de polícia", "Exemplo (trânsito)", "Delegável a pessoa de direito privado?"], [0.26, 0.42, 0.32], [
        ("1. **Ordem** (legislação)", "O CTB fixa a velocidade máxima", "**Não** (só a lei)"),
        ("2. **Consentimento**", "Emissão da CNH, licenciamento", "**Sim**"),
        ("3. **Fiscalização**", "Radar, vistoria", "**Sim**"),
        ("4. **Sanção**", "Aplicação da multa", "**Sim**, se a entidade for **estatal de capital majoritariamente público**, que preste exclusivamente "
         "serviço público próprio do Estado em regime não concorrencial (STF, Tema 532)"),
    ]),
    bl("O STF (RE 633.782, Tema 532) admitiu a delegação das fases de **consentimento, fiscalização e sanção** a **pessoas jurídicas de direito "
       "privado integrantes da Administração indireta** com essas características. A fase de **ordem** (legislação) é **indelegável**.",
       "A **particulares** comuns não se delega poder de polícia; pode-se contratar apenas **atos materiais** de apoio (ex.: instalar e operar radar, "
       "sem aplicar a multa).",
       "**Guardas municipais** podem aplicar multas de trânsito (STF, RE 658.570).",
       "**Prescrição**: a ação punitiva da Administração Pública **federal** por infração à legislação em vigor prescreve em **cinco anos** (Lei 9.873/1999).",
       "Limites: **legalidade**, **proporcionalidade** (vedação de excesso) e respeito aos direitos fundamentais. Sanção desproporcional é ilegal."),

    h2("8. Como o Cebraspe cobra"),
    bl("**Poder-dever**: irrenunciável; omissão é abuso.",
       "**Excesso** (competência) × **desvio** (finalidade).",
       "**Discricionário**: mérito = conveniência e oportunidade; Judiciário controla legalidade, motivos e proporcionalidade.",
       "**Regulamentar**: fiel execução; indelegável; decreto autônomo (art. 84, VI).",
       "**Hierárquico**: delegar (salvo normativo, recurso, exclusiva) e avocar (excepcional e temporária).",
       "**Disciplinar**: servidores e particulares com vínculo.",
       "**Polícia**: art. 78 do CTN; atributos; ciclo; delegação (Tema 532); administrativa × judiciária."),
]

QUIZ = quiz([
    ("C", "Os poderes administrativos são irrenunciáveis e configuram verdadeiros poderes-deveres, de modo que a omissão do agente, quando a lei impõe a atuação, é ilegal.",
     "São instrumentos para o interesse público."),
    ("E", "Configura excesso de poder a conduta do agente competente que pratica o ato visando a finalidade diversa do interesse público.",
     "Isso é desvio de poder (de finalidade). Excesso é atuar além da competência."),
    ("C", "No ato discricionário, o Poder Judiciário não pode substituir o juízo de conveniência e oportunidade do administrador, mas pode controlar a legalidade, a razoabilidade e a proporcionalidade da escolha.",
     "O mérito fica com a Administração."),
    ("E", "Segundo a teoria dos motivos determinantes, a Administração não fica vinculada aos motivos que declarou quando a motivação era facultativa.",
     "Declarado o motivo, a validade do ato depende da sua veracidade, ainda que a motivação fosse dispensável."),
    ("C", "O decreto regulamentar expedido para a fiel execução da lei não pode criar obrigações não previstas em lei.",
     "Regulamento de execução não inova."),
    ("E", "O poder regulamentar para a fiel execução das leis pode ser delegado pelo presidente da República aos ministros de Estado.",
     "É indelegável. Só as matérias do art. 84, VI (decreto autônomo), XII e XXV, primeira parte, podem ser delegadas."),
    ("C", "Não podem ser objeto de delegação a edição de atos normativos, a decisão de recursos administrativos e as matérias de competência exclusiva.",
     "Lei 9.784/1999, art. 13."),
    ("E", "A avocação de competência de órgão hierarquicamente inferior é regra geral, dispensando justificativa.",
     "É permitida em caráter excepcional e temporário, por motivos relevantes devidamente justificados (art. 15)."),
    ("C", "O poder disciplinar alcança, além dos servidores, os particulares que mantêm vínculo especial com a Administração, como os contratados.",
     "Não alcança particulares sem vínculo especial."),
    ("E", "A multa aplicada pela Administração no exercício do poder de polícia é dotada de autoexecutoriedade, podendo ser cobrada à força sem intervenção do Judiciário.",
     "A cobrança forçada da multa depende de execução judicial."),

    ("C", "O exercício regular do poder de polícia autoriza a cobrança de taxa.",
     "Art. 145, II, da Constituição e art. 78 do CTN."),
    ("E", "A polícia administrativa incide sobre pessoas, enquanto a polícia judiciária incide sobre bens, direitos e atividades.",
     "Invertido: a administrativa incide sobre bens, direitos e atividades; a judiciária, sobre pessoas."),
    ("C", "O policiamento ostensivo realizado pela Polícia Militar é manifestação de polícia administrativa, de caráter predominantemente preventivo.",
     "A polícia judiciária, de caráter repressivo, cabe às polícias civil e federal."),
    ("E", "Segundo o STF, a fase de ordem de polícia, consistente na edição de normas restritivas, pode ser delegada a sociedade de economia mista.",
     "A ordem de polícia (legislação) é indelegável; podem ser delegadas o consentimento, a fiscalização e a sanção, nas condições do Tema 532."),
    ("C", "Segundo o STF, é constitucional a delegação do poder de polícia, por meio de lei, a pessoas jurídicas de direito privado integrantes da Administração indireta de capital social majoritariamente público que prestem exclusivamente serviço público de atuação própria do Estado e em regime não concorrencial.",
     "Tema 532 (RE 633.782)."),
    ("E", "A coercibilidade, atributo do poder de polícia, exige o consentimento prévio do particular para a imposição da medida.",
     "As medidas são impostas independentemente da concordância do particular."),
    ("C", "O poder hierárquico permite à autoridade superior rever os atos dos subordinados, anulando-os ou revogando-os.",
     "Decorre do controle hierárquico."),
    ("E", "Há relação hierárquica entre a União e as autarquias federais, razão pela qual o ministro pode avocar as competências do presidente de autarquia.",
     "Entre direta e indireta há tutela (controle finalístico), não hierarquia."),
    ("C", "Os elementos competência, finalidade e forma são vinculados mesmo nos atos discricionários.",
     "O mérito reside no motivo e no objeto."),
    ("E", "A aplicação de multa de trânsito a um motorista particular é manifestação do poder disciplinar da Administração.",
     "É poder de polícia: o motorista não tem vínculo especial com a Administração."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, XXXIV e LXIX, 49, V, 84, IV e VI, e 145, II; Código Tributário Nacional, art. 78.",
    "Lei 9.784/1999, arts. 11 a 17; Lei 9.873/1999; Lei 13.869/2019.",
    "Supremo Tribunal Federal: RE 633.782 (Tema 532); RE 658.570; Súmula 510.",
    "Doutrina: Hely Lopes Meirelles, Direito administrativo brasileiro; Di Pietro, Direito administrativo.",
    SRC_A,
]
