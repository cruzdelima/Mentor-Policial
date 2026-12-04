# -- coding: utf-8 --
"""Direito Penal · Crimes contra a dignidade sexual — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-12"

MATERIAL = material(
    "dp-sexual-02", "DP", TOPIC, "aprofundado",
    "Crimes contra a dignidade sexual", "Direito Penal · Parte Especial",
    "direito_penal_dignidade_sexual_aprofundado", "Direito_Penal_Dignidade_Sexual_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 213 a 234-C",
    ["Crimes contra a", "dignidade sexual"],
    ["Estupro, violação sexual mediante fraude, importunação, assédio, registro da intimidade, estupro de vulnerável",
     "(com a Lei 15.353/2026), crimes contra vulneráveis, ação penal e aumentos, com 20 questões no estilo Cebraspe."],
    [("01", "Crimes contra a liberdade sexual", "estupro, fraude, importunação e assédio"),
     ("02", "Intimidade sexual", "registro não autorizado e divulgação de cenas"),
     ("03", "Estupro de vulnerável", "presunção absoluta (Lei 15.353/2026) e formas qualificadas"),
     ("04", "Outros crimes contra vulneráveis", "arts. 218 a 218-C"),
     ("05", "Ação penal e aumentos", "ação incondicionada, arts. 226, 234-A e 234-B"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a dignidade sexual — Direito Penal",
    "Base: CP, arts. 213 a 234-C, com as Leis 12.015/2009, 13.718/2018, 15.035/2024, 15.280/2025 e 15.353/2026.", 100)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **estupro como tipo misto** (conjunção carnal **ou** outro ato libidinoso), a **importunação sexual** (sem violência ou grave ameaça), a "
         "**presunção absoluta de vulnerabilidade** (agora expressa no § 4º-A do art. 217-A, Lei 15.353/2026) e a **ação penal pública incondicionada** em todos "
         "os crimes dos Capítulos I e II (Lei 13.718/2018). As penas dos crimes contra vulneráveis foram **elevadas** pela **Lei 15.280/2025**."),

    h2("1. Crimes contra a liberdade sexual"),
    tb(["Crime", "Conduta", "Pena"], [0.2, 0.52, 0.28], [
        ("**Estupro** (art. 213)", "**Constranger** alguém, mediante **violência ou grave ameaça**, a ter **conjunção carnal** ou a praticar ou permitir que com ele "
         "se pratique **outro ato libidinoso**", "Reclusão de **6 a 10 anos**; **8 a 12** se lesão grave ou vítima **entre 14 e 18 anos**; **12 a 30** se morte"),
        ("**Violação sexual mediante fraude** (art. 215)", "Ter conjunção carnal ou ato libidinoso mediante **fraude** ou meio que **dificulte** a livre manifestação "
         "da vontade", "Reclusão de **2 a 6 anos** (+ multa se visa vantagem econômica)"),
        ("**Importunação sexual** (art. 215-A)", "Praticar contra alguém, **sem anuência**, ato libidinoso para satisfazer a própria lascívia ou a de terceiro "
         "(ex.: ejacular em passageira no ônibus)", "Reclusão de **1 a 5 anos**, se não constituir crime mais grave"),
        ("**Assédio sexual** (art. 216-A)", "Constranger alguém para obter vantagem sexual, prevalecendo-se da condição de **superior hierárquico** ou **ascendência** "
         "inerentes a emprego, cargo ou função", "Detenção de **1 a 2 anos**; **+ até 1/3** se a vítima é menor de 18"),
    ]),
    bl("O estupro é **crime comum** (homem ou mulher, como autor ou vítima) e **tipo misto alternativo**: conjunção carnal e outro ato libidinoso contra a "
       "**mesma vítima, no mesmo contexto**, configuram **crime único**.",
       "O estupro, simples ou qualificado, é **hediondo** (Lei 8.072/1990, art. 1º, V).",
       "A importunação sexual é **subsidiária expressa** e **não** tem violência ou grave ameaça: se houver, é estupro."),
    trap("Pegadinha: importunação x estupro x contravenção",
         "O antigo \"beijo forçado\" ou o ato libidinoso praticado com **violência** é **estupro**. Sem violência e sem consentimento, é **importunação sexual** "
         "(art. 215-A), que substituiu a antiga contravenção de importunação ofensiva ao pudor (revogada em 2018)."),

    h2("2. Exposição da intimidade sexual"),
    tb(["Crime", "Pena e conteúdo"], [0.3, 0.7], [
        ("**Registro não autorizado da intimidade sexual** (art. 216-B)", "Produzir, fotografar, filmar ou registrar, sem autorização, cena de nudez ou ato sexual de "
         "caráter **íntimo e privado**: detenção de **6 meses a 1 ano** e multa. Na mesma pena incorre quem faz **montagem** para incluir pessoa nessa cena"),
        ("**Divulgação de cena de estupro, sexo ou nudez** (art. 218-C)", "Oferecer, vender, publicar ou divulgar cena de estupro ou estupro de vulnerável, ou, **sem "
         "consentimento** da vítima, cena de sexo, nudez ou pornografia: reclusão de **4 a 10 anos** e multa (Lei 15.280/2025). **+1/3 a 2/3** se o agente mantém ou manteve **relação íntima** "
         "com a vítima ou age por **vingança ou humilhação** (*revenge porn*)"),
    ]),

    h2("3. Estupro de vulnerável (art. 217-A)"),
    p("Ter **conjunção carnal** ou praticar **outro ato libidinoso** com **menor de 14 anos**: reclusão de **10 a 18 anos** e multa (Lei 15.280/2025). Incorre na mesma pena quem o faz "
      "com pessoa que, por **enfermidade ou deficiência mental**, não tem o necessário discernimento, ou que, por **qualquer outra causa**, **não pode "
      "oferecer resistência** (ex.: vítima embriagada ou dopada) (§ 1º)."),
    tb(["Resultado", "Pena"], [0.5, 0.5], [
        ("**Lesão corporal grave** (§ 3º)", "Reclusão de **12 a 24 anos** e multa"),
        ("**Morte** (§ 4º)", "Reclusão de **20 a 40 anos** e multa"),
    ]),
    key("Lei 15.353/2026: presunção absoluta de vulnerabilidade",
        "O novo **§ 4º-A** declara **absoluta** a presunção de vulnerabilidade e **inadmissível sua relativização**. O **§ 5º** diz que as penas se aplicam "
        "**independentemente** do **consentimento** da vítima, de sua **experiência sexual**, de ela ter mantido relações **anteriormente** ao crime ou da "
        "**gravidez** resultante. A lei consolidou a **Súmula 593 do STJ**."),
    trap("Pegadinha: penas antigas",
         "Até 2025, o estupro de vulnerável tinha pena de **8 a 15 anos** (com lesão grave, 10 a 20; com morte, 12 a 30). A **Lei 15.280/2025** elevou para "
         "**10 a 18**, **12 a 24** e **20 a 40 anos**, todas com multa. Questões antigas trazem os números revogados."),

    h2("4. Outros crimes contra vulneráveis"),
    tb(["Crime", "Pena e conteúdo"], [0.32, 0.68], [
        ("**Corrupção de menores** (art. 218)", "Induzir **menor de 14** a satisfazer a lascívia de outrem: reclusão de **6 a 14 anos** e multa"),
        ("**Satisfação de lascívia mediante presença** (art. 218-A)", "Praticar, na presença de menor de 14, ou induzi-lo a presenciar, ato libidinoso para satisfazer "
         "lascívia própria ou alheia: reclusão de **5 a 12 anos** e multa"),
        ("**Favorecimento da prostituição ou exploração sexual de vulnerável** (art. 218-B)", "Submeter, induzir ou atrair à prostituição **menor de 18** ou "
         "vulnerável: reclusão de **7 a 16 anos** e multa. Também responde quem tem **conjunção carnal** ou ato libidinoso com **menor de 18 e maior de 14** nessa "
         "situação, e o **proprietário ou gerente** do local (cuja licença é cassada)"),
    ]),
    nt("O **Estatuto da Criança e do Adolescente** (arts. 240 a 241-E) tipifica a produção, a venda, a divulgação e a posse de material pornográfico "
       "envolvendo criança ou adolescente."),

    h2("5. Ação penal, aumentos e sigilo"),
    bl("**Ação penal** (art. 225, Lei 13.718/2018): **pública incondicionada** em todos os crimes dos Capítulos I (liberdade sexual) e II (crimes sexuais contra "
       "vulnerável).",
       "**Aumentos do art. 226**: **+1/4** se cometido com o **concurso de duas ou mais pessoas**; **+ metade** se o agente é **ascendente**, padrasto, madrasta, tio, "
       "irmão, cônjuge, companheiro, tutor, curador, preceptor, empregador ou tem **autoridade** sobre a vítima; **+1/3 a 2/3** no **estupro coletivo** e no "
       "**estupro corretivo** (para controlar o comportamento social ou sexual da vítima).",
       "**Aumentos do art. 234-A**: **+ metade a 2/3** se resulta **gravidez**; **+1/3 a 2/3** se o agente **transmite doença sexualmente transmissível** que sabe "
       "ou deveria saber portar, ou se a vítima é **idosa** ou **pessoa com deficiência**.",
       "**Sigilo** (art. 234-B): os processos correm em **segredo de justiça**; mas, a partir da **condenação em 1ª instância**, ficam **públicos** o nome, o CPF e a "
       "tipificação do condenado por estupro, estupro de vulnerável e outros crimes listados, salvo decisão fundamentada, e o condenado é submetido a "
       "**monitoramento eletrônico** (Lei 15.035/2024)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Estupro: **violência ou grave ameaça**; conjunção carnal **ou** outro ato libidinoso; crime **único** no mesmo contexto.",
       "Importunação: **sem** anuência e **sem** violência: **1 a 5 anos**.",
       "Assédio: exige **superioridade hierárquica** ou ascendência funcional.",
       "Vulnerável: **menor de 14**, sem discernimento ou **sem possibilidade de resistir**; presunção **absoluta**; pena de **10 a 18 anos**.",
       "Consentimento e experiência sexual da vítima **não importam** (Súm. 593; Lei 15.353/2026).",
       "Ação penal: **pública incondicionada**.",
       "Concurso de pessoas: **+1/4**; estupro coletivo ou corretivo: **+1/3 a 2/3**."),
]

QUIZ = quiz([
    ("C", "O estupro pode ser praticado por meio de conjunção carnal ou de outro ato libidinoso, mediante violência ou grave ameaça.", "Art. 213."),
    ("E", "O estupro é crime próprio, que só pode ser cometido por homem contra mulher.", "É crime comum; qualquer pessoa pode ser autora ou vítima."),
    ("C", "A prática de conjunção carnal e de outro ato libidinoso contra a mesma vítima, no mesmo contexto, configura crime único de estupro.", "Tipo misto alternativo."),
    ("E", "A importunação sexual exige o emprego de violência ou grave ameaça.", "Exige ausência de anuência; havendo violência, é estupro."),
    ("C", "O assédio sexual exige que o agente se prevaleça de sua condição de superior hierárquico ou de ascendência inerente a emprego, cargo ou função.", "Art. 216-A."),
    ("E", "O estupro de vítima entre 14 e 18 anos é punido com a pena do *caput* do art. 213.", "É qualificado: 8 a 12 anos (art. 213, § 1º)."),
    ("C", "Pratica estupro de vulnerável quem mantém conjunção carnal com pessoa que, por qualquer causa, não pode oferecer resistência.", "Art. 217-A, § 1º."),
    ("E", "No estupro de vulnerável, o consentimento da vítima menor de 14 anos que já tinha experiência sexual afasta o crime.",
     "A presunção é absoluta (art. 217-A, §§ 4º-A e 5º; Súmula 593 do STJ)."),
    ("C", "A Lei 15.353/2026 tornou expressa a presunção absoluta de vulnerabilidade da vítima do estupro de vulnerável.", "Art. 217-A, § 4º-A."),
    ("E", "Os crimes contra a liberdade sexual são de ação penal pública condicionada à representação quando a vítima é maior de 18 anos.",
     "Desde a Lei 13.718/2018, a ação é pública incondicionada (art. 225)."),
    ("C", "A divulgação de cena de sexo sem o consentimento da vítima tem a pena aumentada se praticada por quem manteve relação íntima de afeto com ela.", "Art. 218-C, § 1º."),
    ("E", "O registro não autorizado da intimidade sexual não pune quem faz montagem para incluir pessoa em cena de nudez.", "Pune, com a mesma pena (art. 216-B, parágrafo único)."),
    ("C", "A pena dos crimes contra a liberdade sexual é aumentada de um quarto se o crime é cometido com o concurso de duas ou mais pessoas.", "Art. 226, I."),
    ("E", "O estupro corretivo não tem previsão legal específica no CP.", "É causa de aumento de 1/3 a 2/3 (art. 226, IV, *b*)."),
    ("C", "Nos crimes contra a dignidade sexual, a pena é aumentada se do crime resultar gravidez.", "Art. 234-A, III."),
    ("E", "O estupro simples não é hediondo, somente as formas qualificadas.", "O estupro é hediondo em todas as formas (Lei 8.072/1990)."),
    ("C", "Responde por favorecimento da exploração sexual quem pratica conjunção carnal com maior de 14 e menor de 18 anos submetido à prostituição.", "Art. 218-B, § 2º, I."),
    ("E", "Induzir menor de 14 anos a satisfazer a lascívia de outrem configura estupro de vulnerável.", "Configura corrupção de menores (art. 218)."),
    ("C", "A partir da condenação em primeira instância por estupro, o nome completo e o CPF do condenado tornam-se públicos, salvo decisão fundamentada em contrário.",
     "Art. 234-B, § 1º (Lei 15.035/2024)."),
    ("E", "Se do estupro de vulnerável resultar morte, a pena é de reclusão de doze a trinta anos.", "Desde a Lei 15.280/2025, é de 20 a 40 anos e multa (art. 217-A, § 4º)."),
], 20)

SOURCES = ["CP, arts. 213 a 234-C, com as Leis 12.015/2009, 13.718/2018, 15.035/2024, 15.280/2025 e 15.353/2026; Lei 8.072/1990; Súmula 593 do STJ.", SRC_A]
