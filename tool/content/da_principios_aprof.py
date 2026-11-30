# -- coding: utf-8 --
"""Direito Administrativo · Princípios da Administração Pública — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-principios-02", "DA", "DA-02", "aprofundado",
    "Princípios da Administração Pública", "Direito Administrativo · Princípios",
    "administrativo_principios_aprofundado", "Administrativo_Principios_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Princípios",
    ["Princípios da", "Administração"],
    ["LIMPE (art. 37 da Constituição) e princípios implícitos: autotutela, razoabilidade,",
     "continuidade, motivação e segurança jurídica, com 20 questões no estilo Cebraspe."],
    [("01", "Expressos", "legalidade, impessoalidade, moralidade, publicidade e eficiência"),
     ("02", "Nepotismo", "Súmula Vinculante 13 e publicidade pessoal"),
     ("03", "Implícitos", "autotutela, razoabilidade, proporcionalidade, motivação"),
     ("04", "Outros", "continuidade, segurança jurídica, especialidade, hierarquia"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Princípios do Direito Administrativo — Direito Administrativo",
    "Base: Constituição Federal (art. 37), Lei 9.784/1999 (art. 2º), súmulas do STF e doutrina.", 130)

THEORY = [
    exam("Como estudar este material",
         "É um dos assuntos mais cobrados da matéria. A banca troca o **conteúdo** de um princípio pelo de outro (impessoalidade × "
         "moralidade), cobra a **Súmula Vinculante 13** (nepotismo) e as **Súmulas 346 e 473** do STF (autotutela). Memorize o **LIMPE** e a "
         "lista do art. 2º da Lei 9.784/1999."),

    h2("1. Princípios expressos (art. 37, caput)"),
    key("Texto da Constituição — LIMPE",
        "A administração pública direta e indireta de qualquer dos Poderes da União, dos Estados, do Distrito Federal e dos Municípios obedecerá "
        "aos princípios de **L**egalidade, **I**mpessoalidade, **M**oralidade, **P**ublicidade e **E**ficiência. (A **eficiência** foi incluída "
        "pela **EC 19/1998**.)"),
    nt("Os princípios valem para a Administração **direta e indireta**, de **todos os Poderes** e de **todos os entes** federativos, inclusive "
       "para as empresas estatais."),

    h2("2. Legalidade"),
    bl("Para o **particular**: pode fazer tudo o que a lei **não proíbe** (autonomia da vontade, art. 5º, II).",
       "Para a **Administração**: só pode fazer o que a lei **permite ou determina** (**legalidade estrita**). Sem lei, não há atuação.",
       "Hoje se fala em **juridicidade**: a Administração se submete não só à lei, mas ao **Direito** como um todo (Constituição, princípios).",
       "Exceções ou restrições temporárias à legalidade: **medidas provisórias**, **estado de defesa** e **estado de sítio**.",
       "**Decreto autônomo** (art. 84, VI): o Presidente pode, por decreto, dispor sobre organização e funcionamento da administração federal, "
       "quando **não implicar aumento de despesa nem criação ou extinção de órgãos**, e extinguir **cargos vagos**."),

    h2("3. Impessoalidade"),
    p("Tem três sentidos que a banca cobra:"),
    tb(["Sentido", "Conteúdo"], [0.28, 0.72], [
        ("**Finalidade**", "A Administração deve buscar sempre o **interesse público**; ato praticado para beneficiar ou prejudicar alguém é "
         "**desvio de finalidade**"),
        ("**Isonomia**", "Tratamento igual aos administrados: concurso público, licitação, ordem cronológica de precatórios"),
        ("**Vedação à promoção pessoal**", "Os atos são do **órgão**, não do agente. A publicidade oficial **não pode** conter nomes, símbolos ou "
         "imagens que caracterizem **promoção pessoal** de autoridades ou servidores (art. 37, § 1º)"),
    ]),
    bl("Teoria do **órgão** e reconhecimento dos atos do **agente de fato** (investido irregularmente): os atos praticados perante terceiros de "
       "boa-fé são mantidos, porque são imputados ao órgão, e não à pessoa.",
       "Impedimento e suspeição em processos administrativos (Lei 9.784/1999, arts. 18 a 21) também concretizam a impessoalidade."),

    h2("4. Moralidade"),
    bl("Exige atuação **ética**, com **probidade, boa-fé e lealdade**. Não basta ser legal: o ato tem de ser honesto.",
       "A moralidade é **jurídica** (administrativa), não a moral comum: sua violação **invalida** o ato.",
       "Instrumentos de defesa: **ação popular** (art. 5º, LXXIII), **ação de improbidade** (art. 37, § 4º), controle pelos Tribunais de Contas.",
       "**Nepotismo** viola a moralidade e a impessoalidade, independentemente de lei que o proíba."),
    key("Súmula Vinculante 13 (nepotismo)",
        "A nomeação de **cônjuge, companheiro ou parente em linha reta, colateral ou por afinidade, até o terceiro grau, inclusive**, da autoridade "
        "nomeante ou de servidor da mesma pessoa jurídica investido em cargo de direção, chefia ou assessoramento, para o exercício de **cargo em "
        "comissão ou de confiança** ou, ainda, de **função gratificada** na administração pública direta e indireta em qualquer dos Poderes da "
        "União, dos Estados, do DF e dos Municípios, compreendido o **ajuste mediante designações recíprocas** (nepotismo cruzado), viola a "
        "Constituição Federal."),
    bl("O STF entende que a SV 13 **não se aplica**, em regra, à nomeação para **cargos políticos** (Ministro, Secretário de Estado ou "
       "Municipal), salvo fraude ou falta de qualificação técnica do nomeado.",
       "Parentes até o **terceiro grau**: pais, filhos, avós, netos, irmãos, tios, sobrinhos, bisavós e bisnetos; e os afins (sogro, genro, "
       "nora, cunhado). **Primo** é parente de **quarto** grau: **não** entra na súmula."),

    h2("5. Publicidade"),
    bl("Os atos devem ser **divulgados** para produzir efeitos externos e permitir o **controle**. A publicidade é **requisito de eficácia**, "
       "não de validade (o ato existe e é válido, mas só produz efeitos após publicado).",
       "**Exceções** (sigilo): segurança da sociedade e do Estado (art. 5º, XXXIII) e defesa da **intimidade** ou do interesse social (art. 5º, LX).",
       "A **Lei de Acesso à Informação** (Lei 12.527/2011) concretiza o princípio: publicidade como **regra**, sigilo como **exceção**; "
       "transparência **ativa** (divulgar independentemente de pedido) e **passiva** (responder a pedidos).",
       "O STF considerou legítima a divulgação, em sítio oficial, do **nome e da remuneração** dos servidores (ARE 652.777, Tema 483)."),

    h2("6. Eficiência"),
    bl("Incluído pela **EC 19/1998** (reforma administrativa): exige **rendimento, qualidade, economicidade e rapidez**, com menor custo.",
       "Manifestações na Constituição: **avaliação especial de desempenho** como condição para a estabilidade (art. 41, § 4º); perda do cargo "
       "por **insuficiência de desempenho** (art. 41, § 1º, III); **contrato de desempenho** com órgãos e entidades (art. 37, § 8º); escolas de governo.",
       "A eficiência **não** se sobrepõe à legalidade: o administrador não pode descumprir a lei a pretexto de ser eficiente."),

    h2("7. Princípios implícitos (reconhecidos)"),
    tb(["Princípio", "Conteúdo"], [0.28, 0.72], [
        ("**Supremacia do interesse público**", "Prevalência do interesse coletivo; fundamenta as prerrogativas"),
        ("**Indisponibilidade do interesse público**", "O administrador não é dono do interesse público; fundamenta as sujeições"),
        ("**Autotutela**", "A Administração **anula** seus atos ilegais e **revoga** os inconvenientes ou inoportunos, sem precisar do Judiciário"),
        ("**Razoabilidade e proporcionalidade**", "Os meios devem ser **adequados**, **necessários** e **proporcionais** ao fim; vedação de excessos"),
        ("**Motivação**", "Indicação dos **fatos e fundamentos jurídicos** da decisão (Lei 9.784/1999, art. 50)"),
        ("**Continuidade do serviço público**", "O serviço não pode parar; limita a greve e a exceção do contrato não cumprido"),
        ("**Segurança jurídica**", "Proteção da **confiança** e da **boa-fé** do administrado; vedação de aplicação retroativa de nova interpretação"),
        ("**Especialidade**", "As entidades da indireta só atuam nas **finalidades** previstas na lei que as criou ou autorizou"),
        ("**Hierarquia**", "Relação de subordinação entre órgãos e agentes (não existe entre entes da direta e da indireta)"),
        ("**Tutela (controle finalístico)**", "A direta supervisiona a indireta quanto ao cumprimento das finalidades, sem hierarquia"),
    ]),
    key("Autotutela: Súmulas 346 e 473 do STF",
        "**Súmula 346**: a administração pública pode declarar a nulidade dos seus próprios atos. **Súmula 473**: a administração pode **anular** "
        "seus próprios atos, quando eivados de vícios que os tornem **ilegais**, porque deles não se originam direitos; ou **revogá-los**, por "
        "motivo de **conveniência ou oportunidade**, respeitados os direitos adquiridos, e ressalvada, em todos os casos, a apreciação judicial."),
    bl("**Prazo** para anular atos que geram efeitos favoráveis ao destinatário: **cinco anos**, contados da data em que foram praticados, "
       "salvo comprovada **má-fé** (Lei 9.784/1999, art. 54).",
       "Quando a anulação ou revogação afetar interesses de terceiros, deve-se assegurar o **contraditório e a ampla defesa**."),
    tb(["Lei 9.784/1999, art. 2º — princípios do processo administrativo"], [1.0], [
        ("Legalidade, **finalidade**, **motivação**, **razoabilidade**, **proporcionalidade**, moralidade, **ampla defesa**, **contraditório**, "
         "**segurança jurídica**, **interesse público** e eficiência.",),
    ]),

    h2("8. Como o Cebraspe cobra"),
    bl("**LIMPE** e a origem da eficiência (EC 19/1998).",
       "**Legalidade**: particular pode o que não é proibido; Administração só o que a lei permite.",
       "**Impessoalidade**: finalidade, isonomia, vedação de promoção pessoal.",
       "**SV 13**: até o 3º grau; inclui nepotismo cruzado; não alcança, em regra, cargos políticos.",
       "**Publicidade**: requisito de eficácia; exceções do art. 5º.",
       "**Autotutela**: anula (ilegal) e revoga (mérito); 5 anos para anular atos favoráveis, salvo má-fé."),
]

QUIZ = quiz([
    ("C", "Os princípios da legalidade, impessoalidade, moralidade, publicidade e eficiência aplicam-se à administração direta e indireta de qualquer dos Poderes da União, dos estados, do Distrito Federal e dos municípios.",
     "Art. 37, caput, da Constituição."),
    ("E", "O princípio da eficiência integra a redação original do caput do art. 37 da Constituição de 1988.",
     "A eficiência foi incluída pela EC 19/1998."),
    ("C", "Enquanto ao particular é lícito fazer tudo o que a lei não proíbe, à Administração só é permitido fazer o que a lei autoriza.",
     "É a distinção clássica da legalidade."),
    ("E", "A publicidade é requisito de validade do ato administrativo, de modo que o ato não publicado é nulo.",
     "A publicidade é requisito de eficácia: o ato válido só produz efeitos externos após a publicação."),
    ("C", "A vedação de que a publicidade dos atos e programas dos órgãos públicos contenha nomes, símbolos ou imagens que caracterizem promoção pessoal de autoridades concretiza o princípio da impessoalidade.",
     "Art. 37, § 1º."),
    ("E", "A nomeação de primo do prefeito para cargo em comissão na prefeitura configura nepotismo vedado pela Súmula Vinculante 13.",
     "O primo é parente de quarto grau; a súmula alcança parentes até o terceiro grau."),
    ("C", "A Súmula Vinculante 13 alcança o chamado nepotismo cruzado, isto é, o ajuste mediante designações recíprocas.",
     "Previsão expressa no texto da súmula."),
    ("E", "A Administração somente pode anular seus próprios atos ilegais mediante autorização do Poder Judiciário.",
     "Pela autotutela, a Administração anula seus atos ilegais de ofício (Súmulas 346 e 473 do STF)."),
    ("C", "A Administração pode revogar seus atos por motivo de conveniência ou oportunidade, respeitados os direitos adquiridos.",
     "Súmula 473 do STF."),
    ("E", "O direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os destinatários decai em dez anos, salvo comprovada má-fé.",
     "O prazo é de cinco anos (Lei 9.784/1999, art. 54)."),

    ("C", "A moralidade administrativa pode ser defendida por qualquer cidadão por meio de ação popular.",
     "Art. 5º, LXXIII, da Constituição."),
    ("E", "A vedação ao nepotismo depende da edição de lei formal em cada ente da Federação para ser aplicada.",
     "O STF entende que a vedação decorre diretamente dos princípios do art. 37 (moralidade e impessoalidade)."),
    ("C", "Segundo o STF, é legítima a publicação, em sítio eletrônico mantido pela Administração, dos nomes dos servidores e do valor dos correspondentes vencimentos.",
     "ARE 652.777 (Tema 483)."),
    ("E", "Em nome do princípio da eficiência, o administrador pode deixar de cumprir exigência legal que considere burocrática.",
     "A eficiência não se sobrepõe à legalidade."),
    ("C", "O princípio da especialidade impõe que as entidades da administração indireta atuem somente nas finalidades definidas na lei que as criou ou autorizou a sua criação.",
     "Decorre da descentralização por lei."),
    ("E", "Há relação hierárquica entre a administração direta e as entidades da administração indireta, que se submetem a ordens diretas dos ministérios.",
     "Entre direta e indireta há vinculação e controle finalístico (tutela), não hierarquia."),
    ("C", "A razoabilidade e a proporcionalidade impõem que as medidas administrativas sejam adequadas, necessárias e proporcionais à finalidade pretendida.",
     "Vedam excessos e medidas inúteis."),
    ("E", "A Súmula Vinculante 13 aplica-se, sem exceção, à nomeação de parentes para os cargos de secretário municipal e de ministro de Estado.",
     "Para o STF, em regra, a súmula não alcança os cargos de natureza política, salvo fraude ou inaptidão técnica manifesta."),
    ("C", "A Lei 9.784/1999 lista, entre os princípios do processo administrativo, a finalidade, a motivação, a razoabilidade, o contraditório e a segurança jurídica.",
     "Art. 2º da Lei 9.784/1999."),
    ("E", "O princípio da continuidade do serviço público impede, em qualquer hipótese, o exercício do direito de greve pelos servidores civis.",
     "Os servidores civis podem fazer greve, com limites (STF: Lei 7.783/1989). A vedação absoluta alcança policiais e militares."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, II, XXXIII, LX e LXXIII, 37, caput, §§ 1º, 4º e 8º, 41 e 84, VI.",
    "Lei 9.784/1999, arts. 2º, 18 a 21, 50 e 54; Lei 12.527/2011.",
    "Supremo Tribunal Federal: Súmulas 346 e 473; Súmula Vinculante 13; ARE 652.777.",
    "Doutrina: Di Pietro, Direito administrativo; Bandeira de Mello, Curso de direito administrativo.",
    SRC_A,
]
