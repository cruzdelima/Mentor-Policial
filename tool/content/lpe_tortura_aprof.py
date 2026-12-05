# -- coding: utf-8 --
"""Legislação Penal Especial · Tortura (Lei 9.455/1997) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-04"

MATERIAL = material(
    "lpe-tortura-02", "LPE", TOPIC, "aprofundado",
    "Tortura (Lei 9.455/1997)", "Legislação Penal Especial · Tortura",
    "lpe_tortura_aprofundado", "LPE_Tortura_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 9.455/1997",
    ["Crime de", "tortura"],
    ["Modalidades (prova, crime, discriminação, castigo, contra preso e a nova tortura doméstica da Lei 15.410/2026), omissão,",
     "qualificadoras, aumentos, perda do cargo e extraterritorialidade, com 20 questões no estilo Cebraspe."],
    [("01", "Fundamentos", "CF, tratados e bem jurídico"),
     ("02", "Modalidades do art. 1º", "tortura-prova, crime, discriminação, castigo e contra preso"),
     ("03", "Tortura doméstica", "a modalidade da Lei 15.410/2026"),
     ("04", "Omissão, qualificadoras e aumentos", "§§ 2º a 4º"),
     ("05", "Efeitos e regras", "perda do cargo, vedações, regime e extraterritorialidade"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 9.455/1997 (Tortura) — Legislação Penal Especial",
    "Base: CF, art. 5º, III e XLIII; Lei 9.455/1997 (com a Lei 15.410/2026); Convenção da ONU contra a Tortura (Decreto 40/1991); STF e STJ.", 90)

THEORY = [
    exam("Como estudar este material",
         "A lei é curta e muito cobrada de policiais. Itens frequentes: a tortura **pode** ser praticada por **particular** (crime comum), salvo a "
         "tortura-castigo e a contra preso; a **discriminação** que a lei menciona é só **racial ou religiosa**; a **perda do cargo** é **automática**; e "
         "a **omissão** tem pena **menor** (detenção). Novidade de 2026: a tortura no contexto de **violência doméstica** contra a mulher."),

    h2("1. Fundamentos"),
    bl("CF, art. 5º, III: ninguém será submetido a **tortura** nem a tratamento desumano ou degradante. Inciso XLIII: a tortura é **inafiançável** e "
       "insuscetível de **graça ou anistia**, e é **equiparada a hediondo**.",
       "Diferentemente da Convenção da ONU (que exige agente público), a lei brasileira trata a tortura, em regra, como **crime comum**: qualquer pessoa "
       "pode praticá-la.",
       "**Bem jurídico**: a **dignidade da pessoa humana** e a integridade física e mental."),

    h2("2. Modalidades do art. 1º (reclusão de 2 a 8 anos)"),
    tb(["Modalidade", "Conduta", "Sujeito ativo"], [0.22, 0.56, 0.22], [
        ("**Tortura-prova** (I, a)", "Constranger alguém com **violência ou grave ameaça**, causando **sofrimento físico ou mental**, para obter "
         "**informação, declaração ou confissão** da vítima ou de terceira pessoa", "Comum"),
        ("**Tortura-crime** (I, b)", "O mesmo constrangimento para provocar **ação ou omissão de natureza criminosa** (a vítima é forçada a cometer crime; "
         "contravenção não basta)", "Comum"),
        ("**Tortura-discriminação** (I, c)", "O mesmo constrangimento em razão de **discriminação racial ou religiosa** (a lei não menciona orientação "
         "sexual, gênero ou outras)", "Comum"),
        ("**Tortura-castigo** (II)", "Submeter alguém, **sob sua guarda, poder ou autoridade**, com violência ou grave ameaça, a **intenso** sofrimento físico "
         "ou mental, como forma de aplicar **castigo pessoal** ou **medida de caráter preventivo**", "**Próprio**: quem tem guarda, poder ou autoridade "
         "sobre a vítima (pais, tutores, carcereiros)"),
        ("**Tortura do preso** (§ 1º)", "Submeter **pessoa presa** ou sujeita a **medida de segurança** a sofrimento físico ou mental, por intermédio da prática "
         "de ato **não previsto em lei** ou não resultante de medida legal", "Em regra, agente público, mas a doutrina admite particular"),
    ]),
    bl("Nas modalidades do inciso I, o crime é **formal**: consuma-se com o **sofrimento** causado, ainda que o torturador **não obtenha** a confissão ou a "
       "conduta pretendida.",
       "Na tortura-castigo, exige-se sofrimento **intenso**; castigos moderados podem configurar **maus-tratos** (CP, art. 136).",
       "O § 1º **não** exige violência ou grave ameaça nem finalidade específica: basta impor sofrimento ao preso por ato ilegal (por exemplo, deixá-lo "
       "sem alimentação ou em cela insalubre como forma de punição)."),

    h2("3. Tortura no contexto de violência doméstica (Lei 15.410/2026)"),
    key("Nova modalidade (Lei Bárbara Penna)",
        "A Lei 15.410/2026 incluiu na Lei de Tortura a conduta de **submeter mulher, de forma reiterada**, a **intenso sofrimento físico ou mental**, no "
        "contexto de **violência doméstica e familiar**. A pena é a do art. 1º (**reclusão de 2 a 8 anos**), com regime inicial fechado. Distingue-se da "
        "lesão corporal e da **violência psicológica** (CP, art. 147-B) pela **reiteração** e pela **intensidade** do sofrimento."),

    h2("4. Omissão, qualificadoras e aumentos"),
    tb(["Dispositivo", "Regra"], [0.22, 0.78], [
        ("**§ 2º Omissão**", "Quem se **omite** em face dessas condutas, quando tinha o **dever de evitá-las ou apurá-las**: **detenção de 1 a 4 anos**. Pena "
         "**bem menor** que a do torturador; por isso, a doutrina entende que essa modalidade **não** é equiparada a hedionda e não tem regime fechado "
         "inicial obrigatório"),
        ("**§ 3º Qualificadoras**", "Se resulta **lesão corporal grave ou gravíssima**: reclusão de **4 a 10 anos**; se resulta **morte**: reclusão de **8 a 16 "
         "anos** (preterdoloso; se a morte for querida, há homicídio qualificado pela tortura, CP, art. 121, § 2º, III)"),
        ("**§ 4º Aumento de 1/6 a 1/3**", "Se o crime é cometido por **agente público**; contra **criança, gestante, pessoa com deficiência, adolescente ou "
         "maior de 60 anos**; ou mediante **sequestro**"),
    ]),

    h2("5. Efeitos e regras"),
    bl("**Perda do cargo** (§ 5º): a condenação acarreta a **perda do cargo, função ou emprego público** e a **interdição** para seu exercício pelo "
       "**dobro do prazo** da pena aplicada. É efeito **automático** (não precisa ser motivado na sentença), segundo o STJ.",
       "**Vedações** (§ 6º): o crime é **inafiançável** e insuscetível de **graça ou anistia** (o indulto também é vedado pela CF e pela Lei 8.072/1990).",
       "**Regime** (§ 7º): o condenado iniciará o cumprimento em regime **fechado**, salvo na omissão (§ 2º). Há forte entendimento, à luz do HC 111.840 do "
       "STF, de que o regime deve ser fixado pelas regras do CP.",
       "**Extraterritorialidade** (art. 2º): a lei aplica-se ainda que o crime não tenha sido cometido no Brasil, sendo a **vítima brasileira** ou "
       "encontrando-se o agente em local sob **jurisdição brasileira**.",
       "**Competência**: em regra, Justiça **Estadual**; será **Federal** se praticada por servidor federal no exercício da função ou nas hipóteses do "
       "art. 109 da CF. Praticada por **militar em serviço**, a tortura é **crime militar por extensão** (CPM, art. 9º, II, com a Lei "
       "13.491/2017), julgado pela Justiça Militar.",
       "**Prescrição**: a tortura **não** é imprescritível no Brasil (imprescritíveis são o racismo e a ação de grupos armados contra a ordem "
       "constitucional)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Crime comum, salvo tortura-castigo (próprio).",
       "Discriminação: só racial ou religiosa.",
       "Formal: consuma-se com o sofrimento, ainda que sem a confissão.",
       "Omissão: detenção de 1 a 4; qualificadoras 4-10 e 8-16; aumento de 1/6 a 1/3.",
       "Perda do cargo automática, pelo dobro da pena; não é imprescritível."),
]

QUIZ = quiz([
    ("C", "O crime de tortura, na modalidade tortura-prova, pode ser praticado por particular.", "Crime comum."),
    ("E", "A tortura-discriminação abrange o constrangimento motivado por orientação sexual.", "A lei menciona só discriminação racial ou religiosa."),
    ("C", "A tortura-prova consuma-se com o sofrimento imposto à vítima, ainda que o agente não obtenha a confissão pretendida.", "Crime formal."),
    ("E", "A tortura-castigo pode ser praticada por qualquer pessoa, independentemente de vínculo com a vítima.", "Exige guarda, poder ou autoridade."),
    ("C", "Constranger alguém, mediante violência, a praticar crime, causando-lhe sofrimento físico, configura tortura.", "Tortura-crime."),
    ("E", "Constranger alguém a praticar contravenção penal, com sofrimento físico, configura a tortura-crime.", "Exige ação de natureza criminosa."),
    ("C", "Submeter pessoa presa a sofrimento físico ou mental, por ato não previsto em lei, configura tortura.", "§ 1º."),
    ("E", "Quem se omite diante da tortura, tendo o dever de evitá-la, responde com as mesmas penas do torturador.", "Detenção de 1 a 4 anos."),
    ("C", "Se da tortura resulta morte, a pena é de reclusão de 8 a 16 anos.", "§ 3º."),
    ("E", "A pena da tortura não sofre aumento quando praticada por agente público.", "Aumenta de 1/6 a 1/3."),
    ("C", "A tortura praticada contra maior de 60 anos tem a pena aumentada de 1/6 a 1/3.", "§ 4º, II."),
    ("E", "A perda do cargo público decorrente da condenação por tortura depende de fundamentação específica na sentença.", "Efeito automático."),
    ("C", "A condenação por tortura acarreta a interdição para o exercício de cargo público pelo dobro do prazo da pena aplicada.", "§ 5º."),
    ("E", "O crime de tortura é imprescritível, segundo a Constituição.", "Imprescritíveis: racismo e ação de grupos armados."),
    ("C", "A Lei de Tortura aplica-se a crime cometido no exterior contra vítima brasileira.", "Art. 2º."),
    ("E", "A tortura é crime afiançável, desde que praticada sem resultado morte.", "Inafiançável."),
    ("C", "A Lei 15.410/2026 incluiu como tortura a submissão reiterada de mulher a intenso sofrimento físico ou mental no contexto de violência "
     "doméstica e familiar.", "Lei Bárbara Penna."),
    ("E", "A nova modalidade de tortura doméstica dispensa a reiteração da conduta.", "Exige conduta reiterada."),
    ("C", "Na tortura-castigo, exige-se que o sofrimento imposto seja intenso.", "Inciso II."),
    ("E", "A tortura é crime próprio de agente público em todas as suas modalidades.", "Em regra, é comum."),
], 20)

SOURCES = ["CF, art. 5º, III, XLII a XLIV; Lei 9.455/1997 (com a Lei 15.410/2026); Lei 8.072/1990, art. 2º; Decreto 40/1991; STF, HC 111.840; "
           "jurisprudência do STJ (perda do cargo automática).", SRC_A]
