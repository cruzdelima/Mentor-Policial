# -- coding: utf-8 --
"""Direito Penal · Extinção da punibilidade — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-09"

MATERIAL = material(
    "dp-extincao-02", "DP", TOPIC, "aprofundado",
    "Extinção da punibilidade e prescrição", "Direito Penal · Punibilidade",
    "direito_penal_extincao_aprofundado", "Direito_Penal_Extincao_Punibilidade_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 100 a 120",
    ["Extinção da", "punibilidade"],
    ["Causas do art. 107, ação penal e decadência (inclusive o prazo de 12 meses na violência doméstica),",
     "renúncia, perdão, perdão judicial e prescrição, com 20 questões no estilo Cebraspe."],
    [("01", "Causas do art. 107", "morte, anistia, graça, indulto, abolitio e outras"),
     ("02", "Ação penal e decadência", "6 meses e o novo prazo de 12 meses"),
     ("03", "Renúncia, perdão e retratação", "ação privada e perdão judicial"),
     ("04", "Prescrição punitiva", "tabela do art. 109, termos iniciais e redução"),
     ("05", "Interrupção e suspensão", "arts. 116 e 117; prescrição executória"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Extinção da punibilidade — Direito Penal",
    "Base: CP, arts. 100 a 120, com as Leis 13.964/2019, 15.160/2025 e 15.438/2026.", 85)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **rol do art. 107**, a **tabela da prescrição** (art. 109), a **redução pela metade** (menor de 21 ou maior de 70), as **causas "
         "interruptivas** (art. 117) e as súmulas que vedam a **prescrição virtual** e afastam a reincidência da prescrição punitiva. Atenção ao novo prazo "
         "de **12 meses** para a representação na violência doméstica (Lei 15.438/2026)."),

    h2("1. Causas de extinção da punibilidade (art. 107)"),
    tb(["Inciso", "Causa", "Observação"], [0.1, 0.32, 0.58], [
        ("I", "**Morte do agente**", "Extingue a punibilidade à vista da **certidão de óbito** (CPP, art. 62); a pena não passa aos herdeiros"),
        ("II", "**Anistia, graça ou indulto**", "**Anistia**: lei do Congresso, apaga o **fato** e os efeitos penais. **Graça** (individual) e **indulto** (coletivo): "
         "decreto do **Presidente**, extinguem só a **pena** (efeitos secundários permanecem). Vedados para **hediondos**, tortura, tráfico e terrorismo (CF, "
         "art. 5º, XLIII)"),
        ("III", "***Abolitio criminis***", "Lei que deixa de considerar o fato crime"),
        ("IV", "**Prescrição, decadência ou perempção**", "Perempção: inércia do querelante na **ação privada** (CPP, art. 60)"),
        ("V", "**Renúncia** ou **perdão aceito**", "Só na **ação penal privada**"),
        ("VI", "**Retratação**", "Nos casos admitidos em lei (calúnia e difamação, art. 143; falso testemunho, art. 342, § 2º)"),
        ("IX", "**Perdão judicial**", "Nos casos previstos em lei (ex.: homicídio culposo, art. 121, § 5º)"),
    ]),
    bl("O rol do art. 107 é **exemplificativo**: há outras causas, como a reparação do dano no **peculato culposo** (art. 312, § 3º) e o pagamento do "
       "tributo nos crimes tributários.",
       "A sentença que concede **perdão judicial** é **declaratória** da extinção da punibilidade e não subsiste qualquer efeito condenatório (**Súmula 18 do "
       "STJ**); não gera **reincidência** (art. 120).",
       "No **concurso de crimes**, a extinção da punibilidade incide sobre a pena de **cada crime, isoladamente** (art. 119)."),

    h2("2. Ação penal e decadência (arts. 100 a 106)"),
    bl("A ação penal é **pública**, salvo quando a lei a declara **privativa do ofendido**. A pública pode depender de **representação** do ofendido ou de "
       "**requisição do Ministro da Justiça** (art. 100).",
       "A **representação** é **irretratável depois de oferecida a denúncia** (art. 102).",
       "**Decadência** (art. 103): o ofendido perde o direito de **queixa ou representação** se não o exercer em **6 meses**, contados do dia em que soube "
       "**quem é o autor** do crime. O prazo é **decadencial** (inclui o dia do começo e não se suspende nem se interrompe).",
       "**Novidade (Lei 15.438/2026)**: nos crimes de **violência doméstica e familiar contra a mulher**, o prazo de decadência é de **12 meses** (art. 103, "
       "parágrafo único).",
       "**Ação privada subsidiária** da pública: cabe se o MP **não oferece denúncia no prazo legal** (art. 100, § 3º)."),

    h2("3. Renúncia, perdão e retratação"),
    tb(["Instituto", "Momento", "Características"], [0.18, 0.27, 0.55], [
        ("**Renúncia** (art. 104)", "**Antes** da queixa", "**Unilateral** (não depende de aceitação); pode ser **tácita** (ato incompatível com a vontade de processar). "
         "Receber a **indenização** do dano **não** implica renúncia (salvo no JECrim)"),
        ("**Perdão do ofendido** (arts. 105 e 106)", "**Depois** da queixa e **antes do trânsito**", "**Bilateral**: só produz efeito se **aceito**. Concedido a um "
         "dos querelados, **aproveita a todos** (mas não produz efeito em relação ao que o recusar)"),
        ("**Retratação** (art. 143)", "**Antes da sentença**", "Na **calúnia** e na **difamação**, o querelado que se retrata **cabalmente** fica isento de pena. "
         "**Não** cabe na **injúria**"),
    ]),

    h2("4. Prescrição da pretensão punitiva"),
    p("Antes do trânsito em julgado, a prescrição regula-se pelo **máximo da pena privativa cominada** ao crime (art. 109):"),
    tb(["Pena máxima em abstrato", "Prescreve em"], [0.55, 0.45], [
        ("**Superior a 12 anos**", "**20 anos**"),
        ("**Superior a 8 e até 12**", "**16 anos**"),
        ("**Superior a 4 e até 8**", "**12 anos**"),
        ("**Superior a 2 e até 4**", "**8 anos**"),
        ("**De 1 até 2**", "**4 anos**"),
        ("**Inferior a 1 ano**", "**3 anos**"),
    ]),
    bl("A **multa** prescreve em **2 anos**, quando for a única cominada ou aplicada (art. 114).",
       "Os prazos são **reduzidos pela metade** quando o agente era, ao tempo do crime, **menor de 21 anos**, ou, na data da sentença, **maior de 70** (art. 115), "
       "**salvo** nos crimes com **violência sexual contra a mulher** (Lei 15.160/2025).",
       "**Termo inicial** (art. 111): do dia da **consumação**; da **cessação** da atividade criminosa (tentativa); da cessação da **permanência**; da data em "
       "que o fato se tornou **conhecido**, na bigamia e na falsificação de registro civil; e, nos crimes contra a **dignidade sexual de criança ou "
       "adolescente**, da data em que a vítima completar **18 anos**, salvo se a ação já tiver sido proposta.",
       "**Prescrição retroativa** e **superveniente** (art. 110, § 1º): depois da sentença condenatória com trânsito para a acusação, regula-se pela **pena "
       "aplicada**. A retroativa **não** pode ter termo inicial anterior à **denúncia ou queixa**.",
       "É **inadmissível** a extinção da punibilidade pela prescrição com base em **pena hipotética** (prescrição **virtual**) (**Súmula 438 do STJ**).",
       "A **reincidência não** influi no prazo da prescrição da pretensão **punitiva** (**Súmula 220 do STJ**); ela aumenta em **1/3** apenas a prescrição "
       "**executória** (art. 110)."),

    h2("5. Interrupção, suspensão e prescrição executória"),
    tb(["Causas interruptivas (art. 117)", "Causas impeditivas ou suspensivas (art. 116)"], [0.5, 0.5], [
        ("Recebimento da **denúncia ou queixa**", "Questão prejudicial pendente em outro processo"),
        ("**Pronúncia** e decisão confirmatória da pronúncia", "Agente cumprindo pena **no estrangeiro**"),
        ("Publicação da **sentença ou acórdão condenatórios** recorríveis", "Pendência de embargos de declaração ou de recursos aos tribunais superiores **inadmissíveis**"),
        ("**Início ou continuação** do cumprimento da pena", "Enquanto não cumprido ou rescindido o **acordo de não persecução penal**"),
        ("**Reincidência**", "Após o trânsito, enquanto o condenado estiver **preso por outro motivo**"),
    ]),
    bl("Interrompida a prescrição, o prazo **recomeça do zero** (salvo no início ou continuação do cumprimento da pena).",
       "A interrupção relativa a um dos autores **estende-se aos demais** (salvo nos casos de início do cumprimento e reincidência), e, nos crimes conexos "
       "julgados no mesmo processo, a interrupção de um alcança os outros (art. 117, § 1º).",
       "A **prescrição executória** começa do **trânsito em julgado** da sentença condenatória (art. 112, I) e regula-se pela **pena aplicada**, aumentada de "
       "**1/3** se o condenado for **reincidente**."),
    trap("Pegadinha: oferecimento x recebimento",
         "A prescrição se interrompe com o **recebimento** da denúncia, e **não** com o seu oferecimento."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Anistia** apaga o fato; **graça e indulto** extinguem a pena.",
       "Decadência: **6 meses** do conhecimento da **autoria**; violência doméstica contra a mulher: **12 meses**.",
       "Renúncia: **unilateral**, antes da queixa; perdão: **bilateral**, depois.",
       "Retratação: **calúnia e difamação**, não injúria.",
       "Tabela: **20, 16, 12, 8, 4, 3**; multa isolada: **2 anos**.",
       "Metade: menor de **21** no fato ou maior de **70** na sentença, salvo violência sexual contra mulher.",
       "Sem prescrição **virtual** (Súm. 438); reincidência **não** afeta a punitiva (Súm. 220)."),
]

QUIZ = quiz([
    ("C", "A morte do agente extingue a punibilidade.", "Art. 107, I."),
    ("E", "A graça e o indulto apagam o fato criminoso e todos os seus efeitos, inclusive a reincidência.", "Extinguem só a pena; os efeitos secundários permanecem."),
    ("C", "A anistia é concedida por lei.", "CF, art. 48, VIII; ela alcança o fato."),
    ("E", "A renúncia ao direito de queixa depende da aceitação do querelado.", "É unilateral."),
    ("C", "O perdão concedido a um dos querelados aproveita a todos, sem produzir efeito em relação ao que o recusar.", "Art. 106, I e III."),
    ("E", "A retratação do querelado, antes da sentença, o isenta de pena nos crimes de calúnia, difamação e injúria.", "Não cabe na injúria (art. 143)."),
    ("C", "A sentença que concede o perdão judicial é declaratória da extinção da punibilidade, não subsistindo qualquer efeito condenatório.", "Súmula 18 do STJ."),
    ("E", "O prazo decadencial para a queixa conta-se da data do fato, em qualquer caso.", "Conta-se do dia em que o ofendido soube quem é o autor (art. 103)."),
    ("C", "Nos crimes de violência doméstica e familiar contra a mulher, o prazo de decadência do direito de representação é de doze meses.",
     "Art. 103, parágrafo único (Lei 15.438/2026)."),
    ("E", "A representação do ofendido pode ser retratada mesmo após o oferecimento da denúncia.", "É irretratável depois de oferecida a denúncia (art. 102)."),
    ("C", "Antes do trânsito em julgado, o crime cuja pena máxima seja superior a doze anos prescreve em vinte anos.", "Art. 109, I."),
    ("E", "O crime com pena máxima de quatro anos prescreve em doze anos.", "Pena superior a 2 e até 4: 8 anos (art. 109, IV)."),
    ("C", "A prescrição da pena de multa, quando for a única cominada, ocorre em dois anos.", "Art. 114, I."),
    ("E", "Os prazos prescricionais são reduzidos pela metade quando o agente era maior de 70 anos na data do fato.",
     "O critério é ser maior de 70 na data da sentença (ou menor de 21 na data do fato) (art. 115)."),
    ("C", "É inadmissível a extinção da punibilidade pela prescrição da pretensão punitiva com fundamento em pena hipotética.", "Súmula 438 do STJ."),
    ("E", "A reincidência aumenta em um terço o prazo da prescrição da pretensão punitiva.", "Só influi na executória (Súmula 220 do STJ e art. 110)."),
    ("C", "O curso da prescrição interrompe-se pelo recebimento da denúncia.", "Art. 117, I."),
    ("E", "O oferecimento da denúncia interrompe a prescrição.", "É o recebimento que interrompe."),
    ("C", "Nos crimes contra a dignidade sexual de criança ou adolescente, a prescrição começa a correr da data em que a vítima completar 18 anos, salvo se a ação já tiver sido proposta.",
     "Art. 111, V."),
    ("E", "No concurso de crimes, a extinção da punibilidade incide sobre a soma das penas.", "Incide sobre a pena de cada um, isoladamente (art. 119)."),
], 20)

SOURCES = ["CP, arts. 100 a 120, com as Leis 13.964/2019, 15.160/2025 e 15.438/2026; CPP, arts. 60 e 62; Súmulas 18, 220 e 438 do STJ.", SRC_A]
