# -- coding: utf-8 --
"""Legislação Penal Especial · Racismo e injúria racial (Lei 7.716/1989) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:racismo-e-injuria-racial-lei-7-716-1989"

MATERIAL = material(
    "lpe-racismo-02", "LPE", TOPIC, "aprofundado",
    "Racismo e injúria racial (Lei 7.716/1989)", "Legislação Penal Especial · Crimes de preconceito",
    "legislacao_penal_racismo_aprofundado", "Legislacao_Penal_Racismo_Injuria_Racial_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 7.716/1989",
    ["Racismo e", "injúria racial"],
    ["Mandado constitucional, crimes de discriminação, injúria racial após a Lei 14.532/2023, racismo recreativo,",
     "religioso e nas redes, efeitos da condenação e jurisprudência do STF, com 20 questões no estilo Cebraspe."],
    [("01", "Base constitucional", "imprescritível, inafiançável e reclusão"),
     ("02", "Crimes de discriminação", "impedir acesso, recusar, obstar (arts. 3º a 14)"),
     ("03", "Injúria racial", "art. 2º-A e a diferença para o art. 20"),
     ("04", "Art. 20 e aumentos", "incitação, nazismo, redes, esporte, recreativo, funcionário"),
     ("05", "Jurisprudência", "HC 154.248, ADO 26 e efeitos da condenação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Racismo e injúria racial (Lei 7.716/1989) — Legislação Penal Especial",
    "Base: CF, art. 5º, XLI e XLII; Lei 7.716/1989, com a Lei 14.532/2023; STF, HC 154.248, ADO 26 e MI 4733.", 80)

THEORY = [
    exam("Como estudar este material",
         "Desde a **Lei 14.532/2023**, a **injúria racial** saiu do Código Penal e passou a ser crime da Lei 7.716/1989 (art. 2º-A), com pena de **2 a 5 "
         "anos**. A banca cobra essa mudança, a diferença entre **injúria racial** (ofende **pessoa determinada**) e **racismo** (atinge a **coletividade**), "
         "as **causas de aumento** (recreativo, funcionário público, redes sociais) e a decisão do STF que equiparou a **homotransfobia** ao racismo."),

    h2("1. Base constitucional"),
    bl("A lei punirá **qualquer discriminação atentatória** dos direitos e liberdades fundamentais (CF, art. 5º, XLI).",
       "A **prática do racismo** constitui crime **inafiançável e imprescritível**, sujeito à pena de **reclusão** (art. 5º, XLII).",
       "A Lei 7.716/1989 pune os crimes resultantes de discriminação ou preconceito de **raça, cor, etnia, religião ou procedência nacional** (art. 1º).",
       "A ação penal é **pública incondicionada** em todos os crimes da lei, inclusive na injúria racial."),

    h2("2. Crimes de discriminação (arts. 3º a 14)"),
    p("São condutas de **impedir, obstar, recusar ou negar** acesso ou atendimento por motivo de raça, cor, etnia, religião ou procedência nacional. "
      "Exemplos: impedir acesso a **cargo público** ou promoção (art. 3º); negar **emprego** em empresa privada (art. 4º); recusar atendimento em "
      "**estabelecimento comercial** (art. 5º); impedir a **inscrição de aluno** em escola (art. 6º); impedir hospedagem em **hotel** (art. 7º); impedir "
      "acesso a **restaurantes, bares**, clubes, salões e elevadores sociais (arts. 8º a 11); impedir o **casamento** ou a convivência familiar (art. 14). "
      "As penas, em geral, são de **reclusão de 1 a 3 anos**, mais graves em alguns casos: **2 a 5 anos** para o acesso a cargo público e ao emprego "
      "privado, e **3 a 5 anos** para a escola."),

    h2("3. Injúria racial (art. 2º-A)"),
    key("Art. 2º-A (Lei 14.532/2023)",
        "**Injuriar** alguém, ofendendo-lhe a **dignidade ou o decoro**, em razão de **raça, cor, etnia ou procedência nacional**: reclusão de **2 a 5 anos** "
        "e multa. A pena é **aumentada de metade** se o crime for cometido mediante **concurso de duas ou mais pessoas**."),
    tb(["", "Injúria racial (art. 2º-A)", "Racismo (art. 20)"], [0.18, 0.41, 0.41], [
        ("**Vítima**", "**Pessoa determinada**", "**Coletividade** indeterminada (o grupo)"),
        ("**Conduta**", "Ofender a dignidade ou o decoro (xingar com elemento racial)", "**Praticar, induzir ou incitar** a discriminação ou o preconceito"),
        ("**Pena**", "Reclusão de **2 a 5 anos** e multa", "Reclusão de **1 a 3 anos** e multa (forma simples)"),
        ("**Motivo**", "Raça, cor, etnia ou procedência nacional", "Raça, cor, etnia, **religião** ou procedência nacional"),
    ]),
    nt("A injúria com elemento de **religião**, **idade** ou **deficiência** continua no **Código Penal** (art. 140, § 3º), com pena de reclusão de 1 a 3 anos."),

    h2("4. Art. 20 e causas de aumento"),
    tb(["Dispositivo", "Conteúdo e pena"], [0.22, 0.78], [
        ("**Art. 20, caput**", "**Praticar, induzir ou incitar** a discriminação ou preconceito de raça, cor, etnia, religião ou procedência nacional: reclusão de **1 a 3 "
         "anos** e multa"),
        ("**§ 1º**", "Fabricar, comercializar, distribuir ou veicular símbolos que usem a **cruz suástica** ou gamada, para divulgação do **nazismo**: reclusão de **2 a 5 "
         "anos** e multa"),
        ("**§ 2º**", "Crime cometido por **meio de comunicação social**, **redes sociais**, internet ou publicação de qualquer natureza: reclusão de **2 a 5 anos** e multa"),
        ("**§ 2º-A**", "No contexto de atividades **esportivas, religiosas, artísticas ou culturais** destinadas ao público: reclusão de **2 a 5 anos**, multa e "
         "**proibição de frequência** a esses locais por **3 anos**"),
        ("**§ 2º-B**", "Quem **obstar, impedir ou empregar violência** contra manifestações ou práticas **religiosas** incorre nas penas do *caput*"),
        ("**§ 3º**", "O juiz pode determinar o **recolhimento** de exemplares, a cessação de transmissões e a **interdição** de mensagens ou páginas na internet"),
    ]),
    tb(["Causa de aumento", "Fração"], [0.62, 0.38], [
        ("**Racismo recreativo** (art. 20-A): crime em contexto ou com intuito de **descontração, diversão ou recreação**", "**1/3 até a metade**"),
        ("**Funcionário público** (art. 20-B) no exercício das funções ou a pretexto de exercê-las", "**1/3**"),
    ]),
    bl("**Art. 20-C**: na interpretação da lei, o juiz deve tratar como **discriminatória** qualquer atitude ou tratamento dado a pessoa ou grupo minoritário que "
       "cause **constrangimento, humilhação, vergonha, medo ou exposição indevida** e que usualmente não se dispensaria a outros grupos em razão da cor, "
       "etnia, religião ou procedência.",
       "**Art. 20-D**: a vítima deve estar **acompanhada de advogado ou defensor público** em todos os atos processuais, cíveis e criminais."),

    h2("5. Jurisprudência e efeitos da condenação"),
    bl("**STF, HC 154.248 (2021)**: a injúria racial é **espécie de racismo** e, portanto, **imprescritível**. A Lei 14.532/2023 consolidou esse entendimento.",
       "**STF, ADO 26 e MI 4733 (2019)**: as condutas **homofóbicas e transfóbicas** enquadram-se nos crimes da Lei 7.716/1989 (racismo em sentido social), até "
       "que o Congresso edite lei específica. Em 2023, o STF esclareceu que a **ofensa** homofóbica a pessoa determinada configura **injúria racial**.",
       "**Efeitos** (arts. 16 e 18): **perda do cargo** ou função pública, para o servidor, e **suspensão do funcionamento** do estabelecimento particular por **até "
       "3 meses**. Esses efeitos **não são automáticos**: devem ser **motivadamente declarados** na sentença."),
    trap("Pegadinha: imprescritível não significa inafiançável apenas",
         "O racismo é **inafiançável e imprescritível**, mas **não** é insuscetível de graça ou anistia por força da CF (esse regime é o dos **hediondos**, da tortura, "
         "do tráfico e do terrorismo). Também **não** é crime hediondo."),

    h2("6. Como o Cebraspe cobra"),
    bl("Injúria racial: **Lei 7.716/1989, art. 2º-A**, reclusão de **2 a 5 anos**; concurso de 2 ou mais: **+ metade**.",
       "Injúria racial: **pessoa determinada**; racismo: **coletividade**.",
       "Religião, idade e deficiência na injúria: **CP, art. 140, § 3º**.",
       "Redes sociais, nazismo e esporte: **2 a 5 anos**.",
       "Recreativo: **+1/3 a 1/2**; funcionário público: **+1/3**.",
       "Racismo: **inafiançável, imprescritível**, reclusão, ação **incondicionada**.",
       "Homotransfobia: punida como **racismo** (ADO 26)."),
]

QUIZ = quiz([
    ("C", "Desde a Lei 14.532/2023, a injúria em razão de raça, cor, etnia ou procedência nacional é crime previsto na Lei 7.716/1989.", "Art. 2º-A."),
    ("E", "A injúria racial continua prevista no § 3º do art. 140 do Código Penal, com pena de reclusão de um a três anos.",
     "Passou para o art. 2º-A da Lei 7.716/1989, com pena de 2 a 5 anos."),
    ("C", "A pena da injúria racial é aumentada de metade se o crime for cometido mediante concurso de duas ou mais pessoas.", "Art. 2º-A, parágrafo único."),
    ("E", "A injúria em razão da religião da vítima passou a ser crime da Lei 7.716/1989.", "Continua no CP (art. 140, § 3º)."),
    ("C", "Na injúria racial, a ofensa dirige-se a pessoa determinada; no racismo do art. 20, atinge-se a coletividade.", "Doutrina e jurisprudência."),
    ("E", "O crime do art. 20 da Lei 7.716/1989 não abrange a discriminação por motivo de religião.", "Abrange raça, cor, etnia, religião ou procedência nacional."),
    ("C", "Veicular símbolo que utilize a cruz suástica para fins de divulgação do nazismo é crime punido com reclusão de dois a cinco anos e multa.", "Art. 20, § 1º."),
    ("E", "A prática do racismo por meio de redes sociais tem a mesma pena da forma simples do art. 20.", "É forma qualificada: 2 a 5 anos (art. 20, § 2º)."),
    ("C", "O crime cometido em contexto de descontração, diversão ou recreação tem a pena aumentada de um terço até a metade.", "Art. 20-A (racismo recreativo)."),
    ("E", "O funcionário público que comete crime da Lei 7.716/1989 no exercício das funções tem a pena aumentada de dois terços.", "Aumento de 1/3 (art. 20-B)."),
    ("C", "A Constituição determina que a prática do racismo é crime inafiançável e imprescritível, sujeito à pena de reclusão.", "CF, art. 5º, XLII."),
    ("E", "O racismo é crime hediondo e insuscetível de graça ou anistia por expressa previsão constitucional.", "Não está no art. 5º, XLIII, nem na Lei 8.072/1990."),
    ("C", "Para o STF, a injúria racial é espécie do gênero racismo e, por isso, imprescritível.", "HC 154.248."),
    ("E", "O STF decidiu que condutas homotransfóbicas não podem ser enquadradas na Lei 7.716/1989 sem lei específica.", "ADO 26 e MI 4733 enquadraram essas condutas."),
    ("C", "Nos crimes de racismo cometidos em atividades esportivas destinadas ao público, além da reclusão, pode ser imposta a proibição de frequência a esses locais por três anos.",
     "Art. 20, § 2º-A."),
    ("E", "A perda do cargo público é efeito automático da condenação por crime da Lei 7.716/1989.", "Deve ser motivadamente declarada (art. 18)."),
    ("C", "A suspensão do funcionamento do estabelecimento particular pode ser imposta por até três meses.", "Art. 16."),
    ("E", "A ação penal na injúria racial depende de representação da vítima.", "É pública incondicionada."),
    ("C", "Recusar atendimento em estabelecimento comercial por motivo de cor é crime da Lei 7.716/1989.", "Art. 5º."),
    ("E", "Na Lei 7.716/1989, a vítima não tem direito a assistência de advogado nos atos processuais.", "Deve estar acompanhada de advogado ou defensor público (art. 20-D)."),
], 20)

SOURCES = ["CF, art. 5º, XLI e XLII; Lei 7.716/1989, com a Lei 14.532/2023; CP, art. 140, § 3º; STF, HC 154.248, ADO 26 e MI 4733.", SRC_A]
