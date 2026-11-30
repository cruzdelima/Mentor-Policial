# -- coding: utf-8 --
"""Direito Administrativo · Improbidade administrativa (Lei 8.429/1992) — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-improbidade-02", "DA", "DA-11", "aprofundado",
    "Improbidade administrativa (Lei 8.429/1992)", "Direito Administrativo · Improbidade",
    "administrativo_improbidade_aprofundado", "Administrativo_Improbidade_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Improbidade administrativa",
    ["Improbidade", "administrativa"],
    ["Lei 8.429/1992 com as mudanças da Lei 14.230/2021: dolo, sujeitos, espécies de atos,",
     "sanções, ação e prescrição, com 20 questões no estilo Cebraspe."],
    [("01", "Base", "art. 37, § 4º, da CF e exigência de dolo"),
     ("02", "Sujeitos", "agentes públicos, terceiros e entidades protegidas"),
     ("03", "Espécies", "enriquecimento ilícito, dano ao erário e princípios"),
     ("04", "Sanções e processo", "penas, ação, acordo e prescrição"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Improbidade administrativa — Direito Administrativo",
    "Base: Constituição Federal (art. 37, § 4º), Lei 8.429/1992 com a Lei 14.230/2021 e jurisprudência do STF.", 140)

THEORY = [
    exam("Como estudar este material",
         "A Lei 14.230/2021 reescreveu a Lei de Improbidade. A banca cobra as **novidades**: **só existe improbidade dolosa**, o rol do art. 11 "
         "virou **taxativo**, a **prescrição** é de **oito anos** e a tabela de **sanções** mudou. Estude a tabela do art. 12 até saber de cor."),

    h2("1. Base constitucional e conceito"),
    key("Art. 37, § 4º, da Constituição",
        "Os atos de improbidade administrativa importarão a **suspensão dos direitos políticos**, a **perda da função pública**, a **indisponibilidade "
        "dos bens** e o **ressarcimento ao erário**, na forma e gradação previstas em lei, **sem prejuízo da ação penal** cabível."),
    bl("A improbidade é ilícito de natureza **civil e político-administrativa**, não penal. As esferas são **independentes**.",
       "**Só há improbidade dolosa** (art. 1º, § 1º): consideram-se atos de improbidade as **condutas dolosas** tipificadas nos arts. 9º, 10 e 11.",
       "**Dolo** é a vontade livre e consciente de alcançar o **resultado ilícito**, não bastando a voluntariedade do agente (§ 2º). O mero exercício da "
       "função, sem prova de ato doloso com fim ilícito, afasta a responsabilidade (§ 3º).",
       "Não configura improbidade a ação ou omissão decorrente de **divergência interpretativa** da lei, baseada em jurisprudência, ainda que não "
       "pacificada (§ 8º).",
       "Aplicam-se ao sistema da improbidade os **princípios do direito administrativo sancionador** (§ 4º).",
       "O STF (Tema 1.199) decidiu que a revogação da modalidade **culposa** retroage aos processos **sem trânsito em julgado**, mas os novos prazos "
       "de prescrição **não retroagem**."),

    h2("2. Sujeitos"),
    tb(["Sujeito", "Quem é"], [0.22, 0.78], [
        ("**Ativo: agente público**", "O agente político, o servidor público e todo aquele que exerce, ainda que transitoriamente ou sem remuneração, por eleição, "
         "nomeação, designação, contratação ou qualquer outra forma de investidura ou vínculo, mandato, cargo, emprego ou função nas entidades protegidas (art. 2º)"),
        ("**Ativo: terceiro**", "Quem, mesmo não sendo agente público, **induza ou concorra dolosamente** para a prática do ato (art. 3º). O terceiro **não** "
         "responde sozinho: precisa haver um agente público envolvido"),
        ("**Passivo**", "Administração **direta e indireta** de todos os Poderes e entes, e entidades **privadas** que recebam subvenção, benefício ou incentivo "
         "de órgão público, ou para cuja criação ou custeio o erário haja concorrido (art. 1º, §§ 5º a 7º)"),
    ]),
    nt("O **sucessor** ou herdeiro de quem causou dano ao erário ou enriqueceu ilicitamente responde até o **limite do valor da herança** (art. 8º)."),

    h2("3. As três espécies de atos"),
    tb(["Espécie", "Núcleo", "Exemplos"], [0.22, 0.3, 0.48], [
        ("**Art. 9º — Enriquecimento ilícito**", "Auferir **vantagem patrimonial indevida** em razão do cargo", "Receber propina; usar em obra particular veículos ou "
         "servidores públicos; adquirir bens desproporcionais à renda; receber vantagem para omitir ato de ofício"),
        ("**Art. 10 — Prejuízo ao erário**", "Ação ou omissão dolosa que cause **perda patrimonial**, desvio, apropriação ou dilapidação de bens", "Facilitar a incorporação "
         "de bem público ao patrimônio particular; **frustrar a licitude** de licitação com perda patrimonial efetiva; conceder benefício fiscal sem as "
         "formalidades legais"),
        ("**Art. 11 — Violação dos princípios**", "Ação ou omissão dolosa que viole a honestidade, a imparcialidade e a legalidade, caracterizada por uma das "
         "condutas **listadas** (rol **taxativo**)", "Revelar fato sigiloso; negar publicidade a atos oficiais; frustrar o caráter **concorrencial de "
         "concurso público**; deixar de prestar contas quando obrigado (com dolo de ocultar irregularidades); **nepotismo**; publicidade com promoção "
         "pessoal"),
    ]),
    trap("Pegadinha: rol do art. 11",
         "Antes de 2021, o art. 11 tinha rol **exemplificativo** (“notadamente”). Hoje o caput diz “caracterizada por **uma das seguintes condutas**”: "
         "o rol é **taxativo**. E a conduta do art. 11 exige **dolo específico** e lesividade relevante ao bem jurídico."),

    h2("4. Sanções (art. 12)"),
    tb(["", "Art. 9º (enriquecimento)", "Art. 10 (dano ao erário)", "Art. 11 (princípios)"], [0.22, 0.26, 0.26, 0.26], [
        ("Perda de bens acrescidos", "Sim", "Sim (se concorrer)", "—"),
        ("Perda da função pública", "**Sim**", "**Sim**", "**Não**"),
        ("Suspensão dos direitos políticos", "**Até 14 anos**", "**Até 12 anos**", "**Não**"),
        ("Multa civil", "Até o **valor do acréscimo** patrimonial", "Até o **valor do dano**", "Até **24 vezes** a remuneração"),
        ("Proibição de contratar / receber benefícios", "**Até 14 anos**", "**Até 12 anos**", "**Até 4 anos**"),
    ]),
    bl("As sanções podem ser aplicadas **isolada ou cumulativamente**, de acordo com a gravidade do fato (art. 12, caput).",
       "O **ressarcimento** integral do dano, quando houver, **não é sanção**: é consequência obrigatória.",
       "A **perda da função** e a **suspensão dos direitos políticos** só se efetivam com o **trânsito em julgado** da sentença (art. 20).",
       "A autoridade judicial pode determinar o **afastamento** do agente do cargo, sem prejuízo da remuneração, quando necessário à instrução ou para "
       "evitar a iminente prática de novos ilícitos, por até **90 dias**, prorrogáveis uma vez (art. 20, §§ 1º e 2º)."),

    h2("5. Processo"),
    bl("**Representação**: qualquer pessoa pode representar à autoridade administrativa competente para que seja instaurada investigação (art. 14). "
       "Representar sabendo que o acusado é **inocente** é **crime** (art. 19).",
       "**Ação de improbidade**: proposta pelo **Ministério Público**. O STF (ADIs 7.042 e 7.043) restabeleceu a legitimidade concorrente da **pessoa "
       "jurídica lesada**. Segue o procedimento comum do CPC.",
       "**Indisponibilidade de bens** (art. 16): exige demonstração de **perigo de dano irreparável** ou de risco ao resultado útil do processo; recai "
       "sobre bens que assegurem o **integral ressarcimento** do dano, **sem incluir a multa civil**.",
       "**Acordo de não persecução civil** (art. 17-B): o MP pode celebrá-lo, desde que haja, no mínimo, o **integral ressarcimento** do dano e a "
       "reversão da vantagem indevida; depende de **homologação judicial**.",
       "**Posse e exercício** de agente público ficam condicionados à apresentação de **declaração de imposto de renda** (art. 13)."),
    key("Prescrição (art. 23)",
        "A ação prescreve em **8 anos**, contados da **ocorrência do fato** ou, nas infrações **permanentes**, do dia em que **cessou a permanência**. "
        "Interrompida a prescrição (por exemplo, pelo ajuizamento da ação), o prazo recomeça pela **metade** (**4 anos**) — é a prescrição "
        "**intercorrente**. São **imprescritíveis** as ações de **ressarcimento** ao erário fundadas em ato **doloso** de improbidade (STF, Tema 897)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Somente dolo**; dolo = vontade de alcançar o resultado ilícito; divergência interpretativa não é improbidade.",
       "**Terceiro** responde se induzir ou concorrer **dolosamente**, nunca sozinho.",
       "**Art. 11** com rol **taxativo**; sem perda da função nem suspensão de direitos políticos.",
       "**Sanções**: 14 / 12 anos (arts. 9º e 10); multa de até 24 vezes a remuneração (art. 11).",
       "**Prescrição**: 8 anos; intercorrente de 4 anos; ressarcimento por ato doloso imprescritível.",
       "**Indisponibilidade** sem incluir multa; **ANPC** com ressarcimento integral."),
]

QUIZ = quiz([
    ("C", "Os atos de improbidade administrativa importarão a suspensão dos direitos políticos, a perda da função pública, a indisponibilidade dos bens e o ressarcimento ao erário, sem prejuízo da ação penal cabível.",
     "Art. 37, § 4º, da Constituição."),
    ("E", "Após a Lei 14.230/2021, admite-se a improbidade administrativa culposa nos casos de dano ao erário.",
     "Só há improbidade dolosa (art. 1º, § 1º)."),
    ("C", "Considera-se dolo, para fins da Lei de Improbidade, a vontade livre e consciente de alcançar o resultado ilícito, não bastando a voluntariedade do agente.",
     "Art. 1º, § 2º."),
    ("E", "O particular que concorre dolosamente para o ato de improbidade pode ser processado isoladamente, sem a presença de agente público no polo passivo.",
     "O terceiro responde quando induz ou concorre com agente público; não há improbidade praticada só por particular."),
    ("C", "Não configura improbidade a ação ou omissão decorrente de divergência interpretativa da lei, baseada em jurisprudência, ainda que não pacificada.",
     "Art. 1º, § 8º."),
    ("E", "O rol de condutas que violam os princípios da Administração, previsto no art. 11 da Lei 8.429/1992, é exemplificativo.",
     "Após a Lei 14.230/2021, o rol é taxativo."),
    ("C", "Na hipótese de enriquecimento ilícito, o agente pode sofrer a suspensão dos direitos políticos por até catorze anos.",
     "Art. 12, I."),
    ("E", "Os atos que atentam contra os princípios da Administração sujeitam o agente à perda da função pública e à suspensão dos direitos políticos por até cinco anos.",
     "Para o art. 11, as sanções são multa civil de até 24 vezes a remuneração e proibição de contratar por até 4 anos."),
    ("C", "A perda da função pública e a suspensão dos direitos políticos só se efetivam com o trânsito em julgado da sentença condenatória.",
     "Art. 20."),
    ("E", "A ação de improbidade prescreve em cinco anos, contados do término do mandato ou do exercício do cargo em comissão.",
     "O prazo é de oito anos, contados da ocorrência do fato ou da cessação da permanência (art. 23)."),

    ("C", "Interrompida a prescrição, o prazo da ação de improbidade recomeça a correr pela metade do prazo previsto no caput do art. 23.",
     "Prescrição intercorrente de quatro anos."),
    ("E", "A indisponibilidade de bens decretada na ação de improbidade pode recair sobre valores destinados ao pagamento da multa civil.",
     "Recai sobre bens que assegurem o integral ressarcimento, sem incidir sobre a multa civil (art. 16, § 10)."),
    ("C", "O acordo de não persecução civil exige, no mínimo, o integral ressarcimento do dano e a reversão à pessoa jurídica lesada da vantagem indevida obtida.",
     "Art. 17-B."),
    ("E", "Segundo o STF, a revogação da modalidade culposa de improbidade não alcança os processos em curso, sem trânsito em julgado.",
     "Tema 1.199: a revogação retroage aos processos sem trânsito em julgado; os novos prazos prescricionais não retroagem."),
    ("C", "Recebimento de vantagem econômica para omitir ato de ofício constitui ato de improbidade que importa enriquecimento ilícito.",
     "Art. 9º, X."),
    ("E", "As entidades privadas que recebem subvenção de órgão público não podem ser sujeitos passivos de ato de improbidade.",
     "Estão protegidas pela lei (art. 1º, §§ 6º e 7º)."),
    ("C", "Constitui crime a representação por ato de improbidade contra agente público quando o autor da denúncia o sabe inocente.",
     "Art. 19."),
    ("E", "O sucessor de quem causou dano ao erário responde pela integralidade do dano, ainda que supere o valor da herança.",
     "Responde até o limite do valor da herança (art. 8º)."),
    ("C", "São imprescritíveis as ações de ressarcimento ao erário fundadas na prática de ato doloso tipificado na Lei de Improbidade.",
     "STF, Tema 897."),
    ("E", "A ação de improbidade administrativa tem natureza penal, de modo que a absolvição criminal sempre impede a condenação por improbidade.",
     "A improbidade tem natureza civil; as instâncias são independentes."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, art. 37, § 4º.",
    "Lei 8.429/1992, arts. 1º a 3º, 8º a 14, 16, 17, 17-B, 19, 20 e 23, com a redação da Lei 14.230/2021.",
    "Supremo Tribunal Federal: Temas 897 e 1.199; ADIs 7.042 e 7.043.",
    "Doutrina: Di Pietro, Direito administrativo; Carvalho Filho, Manual de direito administrativo.",
    SRC_A,
]
