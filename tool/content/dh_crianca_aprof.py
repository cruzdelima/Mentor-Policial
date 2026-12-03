# -- coding: utf-8 --
"""Direitos Humanos · Convenção sobre os Direitos da Criança (Decreto 99.710/1990) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:convencao-sobre-os-direitos-da-crianca-decreto-9"

MATERIAL = material(
    "dh-crianca-02", "DH", TOPIC, "aprofundado",
    "Convenção sobre os Direitos da Criança (Decreto 99.710/1990)", "Direitos Humanos · Proteção específica",
    "direitos_humanos_crianca_aprofundado", "Direitos_Humanos_Convencao_Crianca_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Convenção de 1989",
    ["Convenção sobre os", "Direitos da Criança"],
    ["Convenção da ONU de 1989 (Decreto 99.710/1990): conceito de criança, princípios, direitos,",
     "justiça juvenil e Comitê, com 20 questões no estilo Cebraspe."],
    [("01", "Origem e conceito", "ONU, 1989, Decreto 99.710/1990 e quem é criança"),
     ("02", "Princípios", "não discriminação, interesse superior, vida e participação"),
     ("03", "Família e proteção", "convivência familiar, adoção, violência e exploração"),
     ("04", "Justiça juvenil e guerra", "privação de liberdade, pena de morte e recrutamento"),
     ("05", "Comitê e Protocolos", "relatórios, protocolos facultativos e o ECA"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Convenção sobre os Direitos da Criança (Decreto 99.710/1990) — Direitos Humanos",
    "Base: Convenção sobre os Direitos da Criança (ONU, 1989), Decreto 99.710/1990, e Protocolos Facultativos (Decretos 5.006 e 5.007/2004).", 90)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **conceito de criança** (menor de **18 anos**, salvo maioridade antes), os **quatro princípios** (não discriminação, "
         "**interesse superior**, vida e desenvolvimento, **opinião da criança**), a proibição de **pena de morte e prisão perpétua sem livramento** "
         "para menores de 18 e as **idades** de recrutamento (**15 anos** na Convenção; **18** no Protocolo)."),

    h2("1. Origem e conceito"),
    bl("Adotada pela **Assembleia Geral da ONU** em **20 de novembro de 1989**; entrou em vigor internacional em **1990**; promulgada no Brasil pelo "
       "**Decreto 99.710/1990**. É o tratado de direitos humanos **mais ratificado** do mundo.",
       "Consagra a **doutrina da proteção integral**: a criança é **sujeito de direitos**, e não objeto de tutela.",
       "Antecedentes: **Declaração de Genebra** (1924) e **Declaração dos Direitos da Criança** da ONU (1959)."),
    key("Quem é criança (art. 1º)",
        "Criança é **todo ser humano com menos de 18 anos de idade**, **a não ser que**, em conformidade com a lei aplicável à criança, a "
        "**maioridade seja alcançada antes**. Atenção: no **ECA**, criança é a pessoa de **até 12 anos incompletos** e adolescente, a de **12 a 18**; "
        "para a Convenção, ambos são “criança”."),

    h2("2. Princípios"),
    tb(["Princípio", "Regra"], [0.3, 0.7], [
        ("**Não discriminação** (art. 2º)", "Direitos assegurados a toda criança, sem distinção de raça, cor, sexo, idioma, religião, opinião, origem, "
         "**deficiência**, nascimento ou qualquer condição **da criança, de seus pais ou representantes**"),
        ("**Interesse superior da criança** (art. 3º)", "Em todas as ações relativas às crianças, de instituições públicas ou privadas, tribunais, "
         "autoridades administrativas ou órgãos legislativos, deve ser considerado **primordialmente** o interesse maior da criança"),
        ("**Vida, sobrevivência e desenvolvimento** (art. 6º)", "Direito **inerente** à vida; os Estados asseguram ao máximo a sobrevivência e o "
         "desenvolvimento"),
        ("**Opinião e participação** (art. 12)", "A criança capaz de formar seus próprios juízos tem direito de **expressar suas opiniões livremente** "
         "sobre todos os assuntos que a afetem, com o devido peso segundo **idade e maturidade**; deve ser **ouvida** em processos judiciais ou "
         "administrativos"),
    ]),
    bl("Os Estados adotarão as medidas para implementar os direitos; quanto aos direitos **econômicos, sociais e culturais**, **até o máximo dos "
       "recursos disponíveis** e, quando necessário, por **cooperação internacional** (art. 4º).",
       "Prevalece sempre a norma **mais favorável** à criança, interna ou internacional (art. 41)."),

    h2("3. Família, identidade e proteção"),
    bl("A criança será **registrada imediatamente após o nascimento** e terá direito a um **nome**, a uma **nacionalidade** e, na medida do possível, "
       "a **conhecer seus pais e ser cuidada por eles** (art. 7º); os Estados preservam sua **identidade** (art. 8º).",
       "A criança **não será separada dos pais contra a vontade deles**, salvo quando a separação, sujeita a **revisão judicial**, for necessária "
       "ao **interesse maior** da criança (maus-tratos, descuido); se separada, tem direito de **manter contato** regular com ambos (art. 9º).",
       "Ambos os pais têm **obrigações comuns** com a educação e o desenvolvimento da criança (art. 18).",
       "Proteção contra **todas as formas de violência** física ou mental, abuso, negligência, maus-tratos e exploração, inclusive **abuso sexual**, "
       "enquanto sob a guarda dos pais ou de qualquer responsável (art. 19).",
       "**Adoção** (art. 21): o interesse maior da criança é a **consideração primordial**; a **adoção internacional** é medida **subsidiária**, quando "
       "a criança não puder ser cuidada adequadamente no país de origem, e não pode gerar **benefícios financeiros indevidos**.",
       "Ensino **primário obrigatório e gratuito** para todos; disciplina escolar compatível com a **dignidade** da criança (art. 28).",
       "Proteção contra a **exploração econômica** e o trabalho perigoso; os Estados fixam **idade mínima** para o trabalho (art. 32). Proteção "
       "contra **drogas** (art. 33), **exploração e abuso sexual** (art. 34) e **venda, tráfico e sequestro** (art. 35).",
       "Crianças **refugiadas** e com **deficiência** têm proteção especial (arts. 22 e 23)."),

    h2("4. Justiça juvenil e conflitos armados"),
    key("Privação de liberdade (art. 37)",
        "Nenhuma criança será submetida a **tortura** ou a tratamento cruel, desumano ou degradante. **Não** serão impostas **pena de morte** nem "
        "**prisão perpétua sem possibilidade de livramento** por delitos cometidos por **menores de 18 anos**. A detenção ou prisão será usada "
        "apenas como **último recurso** e pelo **mais breve período** de tempo. A criança privada de liberdade ficará **separada dos adultos**, "
        "salvo se o contrário atender a seu interesse maior, e terá direito de manter contato com a família e a **assistência jurídica**."),
    bl("Os Estados estabelecerão uma **idade mínima** abaixo da qual se presume que a criança **não tem capacidade para infringir a lei penal**, e "
       "medidas alternativas à internação, como orientação, liberdade vigiada e programas educativos (art. 40). No Brasil, a "
       "**inimputabilidade** vai até os **18 anos** (CF, art. 228), e o ECA aplica **medidas socioeducativas** a partir dos **12**."),
    tb(["Conflitos armados", "Regra"], [0.34, 0.66], [
        ("Convenção (art. 38)", "Os Estados se absterão de **recrutar menores de 15 anos** e adotarão medidas para que **menores de 15** não "
         "participem **diretamente** das hostilidades; entre **15 e 18**, devem dar prioridade aos **mais velhos**"),
        ("Protocolo Facultativo (Decreto 5.006/2004)", "Eleva para **18 anos** a idade para **participação direta** nas hostilidades e para o "
         "**recrutamento obrigatório**"),
    ]),

    h2("5. Comitê, Protocolos e o ECA"),
    bl("**Comitê dos Direitos da Criança**: peritos de elevada reputação moral, eleitos a **título pessoal** para **4 anos**; hoje são **18 "
       "membros** (eram 10 no texto original, aumentados por emenda).",
       "Os Estados apresentam **relatórios** em **2 anos** a partir da entrada em vigor e, depois, **a cada 5 anos** (art. 44).",
       "**Protocolos Facultativos**: sobre **venda de crianças, prostituição e pornografia infantis** (Decreto 5.007/2004); sobre o **envolvimento em "
       "conflitos armados** (Decreto 5.006/2004); e um terceiro, que institui **procedimento de comunicações** (petições) ao Comitê.",
       "O **ECA** (Lei 8.069/1990) e o art. 227 da Constituição internalizam a proteção integral e a **prioridade absoluta**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Criança**: menor de **18**, salvo maioridade antes.",
       "**Interesse superior**: consideração **primordial** em todas as ações.",
       "**Opinião**: a criança é **ouvida**, conforme idade e maturidade.",
       "**Art. 37**: sem pena de morte nem **perpétua sem livramento** para menores de 18; prisão como **último recurso**.",
       "**Guerra**: **15 anos** na Convenção; **18** no Protocolo.",
       "**Relatórios**: em **2 anos** e, depois, a cada **5**."),
]

QUIZ = quiz([
    ("C", "Para a Convenção sobre os Direitos da Criança, criança é todo ser humano com menos de dezoito anos, salvo se a maioridade for alcançada antes.",
     "Art. 1º."),
    ("E", "A Convenção sobre os Direitos da Criança, como o ECA, considera criança apenas a pessoa com até doze anos incompletos.",
     "Para a Convenção, criança é o menor de 18 anos."),
    ("C", "A Convenção foi promulgada no Brasil pelo Decreto 99.710/1990.",
     "Adotada pela ONU em 1989."),
    ("E", "A proibição de discriminação na Convenção alcança apenas a condição da própria criança, e não a de seus pais.",
     "Alcança a condição da criança, de seus pais ou representantes legais (art. 2º, 1)."),
    ("C", "Em todas as ações relativas às crianças, o interesse maior da criança deve ser considerado primordialmente.",
     "Art. 3º, 1."),
    ("E", "A Convenção não assegura à criança o direito de ser ouvida em processos judiciais que a afetem.",
     "Assegura (art. 12, 2)."),
    ("C", "A criança será registrada imediatamente após seu nascimento e terá direito a um nome e a uma nacionalidade.",
     "Art. 7º."),
    ("E", "Pela Convenção, a criança não pode ser separada dos pais em nenhuma hipótese.",
     "Pode, quando necessário ao seu interesse maior, sujeito a revisão judicial (art. 9º)."),
    ("C", "A adoção internacional é medida subsidiária, cabível quando a criança não puder ser adequadamente cuidada em seu país de origem.",
     "Art. 21, b."),
    ("E", "A Convenção exige que o ensino secundário seja obrigatório e gratuito para todos.",
     "Obrigatório e gratuito é o ensino primário (art. 28, a)."),
    ("C", "Não será imposta pena de morte nem prisão perpétua sem possibilidade de livramento por delitos cometidos por menores de dezoito anos.",
     "Art. 37, a."),
    ("E", "Pela Convenção, a prisão de criança pode ser a primeira medida, desde que por prazo indeterminado.",
     "Só como último recurso e pelo mais breve período (art. 37, b)."),
    ("C", "A criança privada de liberdade deve ficar separada dos adultos, salvo se o contrário atender ao seu interesse maior.",
     "Art. 37, c."),
    ("E", "A Convenção fixa em doze anos a idade mínima de responsabilidade penal para todos os Estados.",
     "Cada Estado estabelece a idade mínima (art. 40, 3, a)."),
    ("C", "Pela Convenção, os Estados se absterão de recrutar pessoas menores de quinze anos para as forças armadas.",
     "Art. 38, 3."),
    ("E", "O Protocolo Facultativo sobre conflitos armados reduziu para catorze anos a idade mínima para participação direta nas hostilidades.",
     "Elevou para dezoito anos."),
    ("C", "Prevalecem as normas mais favoráveis à realização dos direitos da criança, previstas na legislação interna ou no direito internacional.",
     "Art. 41."),
    ("E", "Os Estados devem apresentar relatórios ao Comitê dos Direitos da Criança anualmente.",
     "Em dois anos da entrada em vigor e, depois, a cada cinco anos (art. 44)."),
    ("C", "Os membros do Comitê dos Direitos da Criança exercem suas funções a título pessoal.",
     "Art. 43, 2."),
    ("E", "A Convenção não trata da proteção da criança contra a exploração sexual.",
     "O art. 34 trata de exploração e abuso sexual."),
], 20)

SOURCES = [
    "Convenção sobre os Direitos da Criança (ONU, 1989), Decreto 99.710/1990.",
    "Protocolos Facultativos: Decretos 5.006/2004 e 5.007/2004.",
    "Constituição Federal, arts. 227 e 228; Lei 8.069/1990 (ECA).",
    SRC_A,
]
