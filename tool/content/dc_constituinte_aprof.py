# -- coding: utf-8 --
"""Direito Constitucional · Poder constituinte e mutação constitucional — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:poder-constituinte-e-mutacao-constitucional"
TOPIC_PM = "PMPE26_TEN:poder-constituinte-e-mutacao-constitucional"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-constituinte-02", "DC", TOPIC, "aprofundado",
    "Poder constituinte e mutação constitucional", "Direito Constitucional · Poder constituinte",
    "constitucional_constituinte_aprofundado", "Constitucional_Poder_Constituinte_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Poder constituinte",
    ["Poder", "constituinte"],
    ["Originário, derivado (reformador, revisor e decorrente), difuso e supranacional; emendas,",
     "cláusulas pétreas e direito intertemporal, com 20 questões no estilo Cebraspe."],
    [("01", "Originário", "titularidade, características e limites"),
     ("02", "Derivado", "reforma (art. 60), revisão (ADCT, art. 3º) e poder decorrente"),
     ("03", "Difuso", "mutação constitucional"),
     ("04", "Nova Constituição", "recepção, repristinação e desconstitucionalização"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Poder constituinte; mutação, recepção, repristinação e desconstitucionalização — Direito Constitucional",
    "Base: Constituição Federal de 1988 (art. 60; ADCT, art. 3º), jurisprudência do STF e doutrina.", 150)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra três blocos: as **características** de cada espécie de poder constituinte, a **letra do art. 60** (quem propõe, "
         "quórum, limites, cláusulas pétreas) e os **fenômenos** da sucessão de constituições (recepção, repristinação, "
         "desconstitucionalização, mutação). Os números do art. 60 caem quase sempre: memorize-os."),

    h2("1. Conceito e titularidade"),
    p("**Poder constituinte** é o poder de **criar** uma Constituição (originário) ou de **modificá-la e complementá-la** (derivado). A teoria "
      "foi sistematizada pelo abade **Emmanuel Sieyès**, às vésperas da Revolução Francesa, no panfleto **O que é o Terceiro Estado?**, que "
      "distinguiu o **poder constituinte** dos **poderes constituídos** (Legislativo, Executivo e Judiciário, criados pela Constituição)."),
    bl("**Titular** do poder constituinte: o **povo** (para Sieyès, a **nação**). A Constituição de 1988 adota a soberania popular: “todo o "
       "poder emana do povo” (art. 1º, parágrafo único).",
       "**Exercente**: quem exerce o poder em nome do titular, normalmente uma **assembleia constituinte** (exercício democrático) ou um "
       "governante que se impõe (exercício autocrático, que gera constituição outorgada).",
       "Formas de expressão: **assembleia** (convenção) ou **revolução** (outorga). A CF/88 foi elaborada pela Assembleia Nacional "
       "Constituinte instalada em 1º de fevereiro de 1987, convocada pela **EC 26/1985**."),

    h2("2. Poder constituinte originário"),
    p("É o poder que cria uma **nova Constituição** e, com ela, um novo Estado (do ponto de vista jurídico). Pode ser **histórico** "
      "(a primeira Constituição de um Estado) ou **revolucionário** (as que rompem com a ordem anterior)."),
    tb(["Característica", "Significado"], [0.26, 0.74], [
        ("**Inicial**", "Inaugura uma nova ordem jurídica; não se apoia em nenhuma norma anterior."),
        ("**Autônomo**", "Só ao seu exercente cabe definir o conteúdo da nova Constituição."),
        ("**Ilimitado** (juridicamente)", "Não se submete aos limites da ordem anterior. Para a corrente **positivista**, adotada no Brasil, "
         "não há limite jurídico; para os **jusnaturalistas**, ele se limita pelo direito natural. Doutrina moderna fala em limites materiais "
         "de fato (valores da sociedade, vedação de retrocesso em direitos humanos)."),
        ("**Incondicionado**", "Não segue nenhuma forma ou procedimento prefixado."),
        ("**Permanente**", "Não se esgota ao elaborar a Constituição: continua latente no povo e pode se manifestar de novo."),
    ]),
    trap("Pegadinha: direito adquirido",
         "Não há **direito adquirido contra a Constituição originária**. Ela pode suprimir situações consolidadas na ordem anterior "
         "(STF). Já as **emendas** devem respeitar o direito adquirido, que é garantia individual protegida como cláusula pétrea."),

    h2("3. Poder constituinte derivado"),
    p("É o poder criado pelo originário e previsto na própria Constituição. Por isso é **derivado**, **subordinado** (abaixo da Constituição) e "
      "**condicionado** (segue as formas que ela impõe). Tem **três espécies**: reformador, revisor e decorrente."),
    tb(["Espécie", "O que faz", "Onde está"], [0.2, 0.46, 0.34], [
        ("**Reformador**", "Altera a Constituição por meio de **emendas**", "Art. 60"),
        ("**Revisor**", "Revisão geral, feita uma única vez, cinco anos após a promulgação", "ADCT, art. 3º"),
        ("**Decorrente**", "Permite aos **Estados** elaborar as próprias constituições", "Art. 25 e ADCT, art. 11"),
    ]),

    h2("4. Poder reformador: o art. 60"),
    key("Iniciativa da proposta de emenda (art. 60, I a III)",
        "I – de **um terço, no mínimo**, dos membros da **Câmara dos Deputados** ou do **Senado Federal**; II – do **Presidente da República**; "
        "III – de **mais da metade das Assembleias Legislativas** das unidades da Federação, manifestando-se, cada uma delas, pela **maioria "
        "relativa** de seus membros."),
    tb(["Regra", "Conteúdo"], [0.28, 0.72], [
        ("Votação (§ 2º)", "Discussão e votação em **cada Casa** do Congresso, em **dois turnos**, aprovada se obtiver, em ambos, **três quintos** dos votos dos respectivos membros"),
        ("Promulgação (§ 3º)", "Pelas **Mesas da Câmara dos Deputados e do Senado Federal**, com o respectivo número de ordem"),
        ("Sanção ou veto", "**Não existem**: o Presidente não sanciona nem veta emenda"),
        ("Rejeição (§ 5º)", "Matéria de proposta **rejeitada ou havida por prejudicada** não pode ser objeto de nova proposta na **mesma sessão legislativa**"),
        ("Circunstâncias (§ 1º)", "A Constituição não pode ser emendada na vigência de **intervenção federal**, **estado de defesa** ou **estado de sítio**"),
    ]),
    nt("Não há **iniciativa popular** de emenda à Constituição Federal (a doutrina majoritária não a admite). Os **Tribunais**, o **PGR** e os "
       "**Municípios** também não têm iniciativa de PEC."),
    h3("Limites ao poder de reforma"),
    tb(["Limite", "Conteúdo"], [0.24, 0.76], [
        ("Formais (procedimentais)", "Iniciativa restrita, quórum de 3/5 em dois turnos nas duas Casas, promulgação pelas Mesas, vedação de reapresentação na mesma sessão"),
        ("Circunstanciais", "Proibição de emendar durante **intervenção federal, estado de defesa ou estado de sítio**"),
        ("Materiais expressos", "**Cláusulas pétreas** (art. 60, § 4º)"),
        ("Materiais implícitos", "Não se pode alterar o **titular** do poder constituinte, o **titular** do poder reformador nem o **próprio processo** do art. 60 "
         "(vedação da **dupla revisão**: suprimir uma cláusula pétrea para depois abolir o que ela protegia)"),
        ("Temporais", "Proibição de emendar por certo prazo. A CF/88 **não tem** limite temporal (a Constituição de 1824 tinha: quatro anos)"),
    ]),
    key("Cláusulas pétreas (art. 60, § 4º) — “FO-VO-SE-DI”",
        "Não será objeto de deliberação a proposta de emenda **tendente a abolir**: I – a **forma federativa de Estado**; II – o **voto direto, "
        "secreto, universal e periódico**; III – a **separação dos Poderes**; IV – os **direitos e garantias individuais**."),
    bl("“Tendente a abolir”: a emenda pode **alterar** a matéria protegida, desde que não atinja o seu **núcleo essencial** (STF).",
       "O **voto obrigatório** não é cláusula pétrea: só o direto, secreto, universal e periódico.",
       "Os **direitos e garantias individuais** não estão só no art. 5º: o STF reconheceu como cláusula pétrea a **anterioridade tributária** "
       "(art. 150, III, b), na ADI 939.",
       "Parlamentar pode impetrar **mandado de segurança** no STF para impedir a tramitação de PEC que viole cláusula pétrea (controle preventivo)."),

    h2("5. Poder revisor"),
    bl("Previsto no **art. 3º do ADCT**: revisão realizada **após cinco anos** da promulgação, pelo voto da **maioria absoluta** dos membros "
       "do Congresso Nacional, em **sessão unicameral**.",
       "Foi exercido em **1993-1994** e gerou **seis Emendas Constitucionais de Revisão** (ECR 1 a 6/1994).",
       "Está **exaurido**: não pode ser usado de novo. Uma nova revisão só por nova manifestação do poder originário.",
       "As emendas de revisão também se sujeitam às **cláusulas pétreas**."),

    h2("6. Poder decorrente"),
    bl("É o poder dos **Estados-membros** de se auto-organizarem por meio das próprias **constituições estaduais** (art. 25: “Os Estados "
       "organizam-se e regem-se pelas Constituições e leis que adotarem, observados os princípios desta Constituição”).",
       "O **ADCT, art. 11**, deu às Assembleias Legislativas um ano para elaborar as constituições estaduais. A Constituição de Pernambuco é "
       "de **5 de outubro de 1989**.",
       "Limites: os **princípios sensíveis** (art. 34, VII), os **princípios estabelecidos** (regras de organização impostas aos Estados) e os "
       "**princípios extensíveis** (normas de organização da União aplicáveis aos Estados, por simetria).",
       "A Constituição estadual é alterada por **emenda** aprovada pela Assembleia Legislativa, nos termos que ela própria fixa.",
       "**Municípios** não exercem poder decorrente (para a maioria), pois a Lei Orgânica municipal se submete às constituições federal e "
       "estadual. Sobre o **DF**, há divergência; o STF reconhece status de constituição local à sua Lei Orgânica para fins de controle."),

    h2("7. Poder difuso: a mutação constitucional"),
    p("**Mutação constitucional** é a mudança do **sentido** de uma norma constitucional **sem alteração do texto**. É um processo **informal** "
      "(também chamado de **poder constituinte difuso**), que acontece por **interpretação**, pelos **costumes** ou pela **prática** dos "
      "Poderes. Já a **reforma** é processo **formal**, que muda o texto por emenda."),
    tb(["", "Reforma", "Mutação"], [0.2, 0.4, 0.4], [
        ("Texto", "**Muda** o texto", "O texto **permanece**; muda o sentido"),
        ("Processo", "Formal (art. 60)", "Informal (interpretação, costume)"),
        ("Exemplo", "EC 45/2004 (reforma do Judiciário)", "Reconhecimento da **união estável homoafetiva** (ADI 4.277) a partir do art. 226, § 3º"),
    ]),
    bl("Limite da mutação: não pode contrariar o **texto** nem os **princípios** da Constituição. Mutação que viola a Constituição é "
       "**mutação inconstitucional**.",
       "Outro exemplo discutido: o papel do Senado no controle difuso (art. 52, X) e a eficácia das decisões do STF."),

    h2("8. Poder constituinte supranacional"),
    p("É o poder de elaborar uma Constituição **supranacional**, para uma comunidade de Estados que cedem parte da soberania (ex.: o projeto de "
      "Constituição Europeia). Titular: o **cidadão universal** ou os povos dos Estados envolvidos. É tema mais teórico."),

    h2("9. Nova Constituição e o direito anterior"),
    tb(["Fenômeno", "Conceito", "No Brasil"], [0.22, 0.46, 0.32], [
        ("**Recepção**", "As normas anteriores **materialmente compatíveis** com a nova Constituição continuam válidas, ganhando novo fundamento de validade. "
         "A forma pode mudar: o **CTN** (lei ordinária) foi recebido como **lei complementar**; o **Código Penal** (decreto-lei) vale como lei ordinária.", "**Admitida**"),
        ("**Não recepção**", "As normas **incompatíveis** são **revogadas** pela nova Constituição.", "STF: é revogação, **não** inconstitucionalidade superveniente"),
        ("**Repristinação**", "Restauração da vigência de norma revogada porque a norma revogadora deixou de vigorar.", "Só **expressa** (LINDB, art. 2º, § 3º); não é automática"),
        ("**Desconstitucionalização**", "As normas da Constituição anterior compatíveis com a nova continuam vigendo como **leis ordinárias**.", "**Não** é automática; só se houver previsão expressa"),
        ("**Recepção material de normas constitucionais**", "Normas da Constituição anterior que continuam valendo **como normas constitucionais**, por prazo certo, por previsão expressa.", "Ex.: **ADCT, art. 34** (sistema tributário anterior)"),
    ]),
    trap("Pegadinha: inconstitucionalidade superveniente",
         "Lei anterior incompatível com a Constituição nova **não** é “inconstitucional”: é **não recepcionada** (revogada). Por isso não cabe "
         "ADI contra lei anterior a 1988; o instrumento é a **ADPF** (art. 1º, parágrafo único, I, da Lei 9.882/1999)."),
    nt("Efeito repristinatório (diferente da repristinação): quando o STF declara uma lei inconstitucional com efeito retroativo, a lei que ela "
       "havia revogado volta a valer, porque a lei nula não poderia ter revogado nada."),

    h2("10. Como o Cebraspe cobra"),
    bl("**Características**: originário inicial, ilimitado, incondicionado, permanente; derivado subordinado e condicionado.",
       "**Art. 60**: 1/3 da Câmara **ou** do Senado; Presidente; **mais da metade** das Assembleias por **maioria relativa**; dois turnos; **3/5**; "
       "promulgação pelas **Mesas**; sem sanção nem veto.",
       "**Cláusulas pétreas**: forma federativa; voto direto, secreto, universal e periódico; separação dos Poderes; direitos e garantias "
       "individuais. **República e voto obrigatório não.**",
       "**Revisão**: cinco anos, maioria absoluta, sessão unicameral, exaurida.",
       "**Direito intertemporal**: recepção sim; inconstitucionalidade superveniente não; repristinação e desconstitucionalização só expressas.",
       "**Mutação**: muda o sentido sem mudar o texto."),
]

QUIZ = quiz([
    ("C", "O poder constituinte originário é inicial, autônomo, incondicionado e, para a corrente positivista adotada no Brasil, juridicamente ilimitado.",
     "São as características clássicas do poder originário."),
    ("E", "A Constituição Federal poderá ser emendada mediante proposta de um terço, no mínimo, dos membros do Congresso Nacional, reunidos em sessão conjunta.",
     "A proposta é de um terço, no mínimo, dos membros da Câmara dos Deputados ou do Senado Federal (art. 60, I), e não do Congresso em sessão conjunta."),
    ("C", "A proposta de emenda será discutida e votada em cada Casa do Congresso Nacional, em dois turnos, considerando-se aprovada se obtiver, em ambos, três quintos dos votos dos respectivos membros.",
     "Art. 60, § 2º."),
    ("E", "A emenda à Constituição será promulgada pelo presidente da República, após sanção.",
     "A emenda é promulgada pelas Mesas da Câmara e do Senado (art. 60, § 3º); não há sanção nem veto."),
    ("C", "A Constituição não poderá ser emendada na vigência de intervenção federal, de estado de defesa ou de estado de sítio.",
     "É o limite circunstancial do art. 60, § 1º."),
    ("E", "O voto obrigatório é cláusula pétrea, ao lado do voto direto, secreto, universal e periódico.",
     "Só o voto direto, secreto, universal e periódico é cláusula pétrea (art. 60, § 4º, II). A obrigatoriedade pode ser alterada por emenda."),
    ("C", "O poder constituinte decorrente é o que permite aos estados-membros elaborar suas próprias constituições, observados os princípios da Constituição Federal.",
     "Art. 25 da Constituição e art. 11 do ADCT."),
    ("E", "A revisão constitucional prevista no ADCT pode ser realizada a cada cinco anos, pelo voto da maioria absoluta dos membros do Congresso Nacional.",
     "A revisão foi prevista para uma única vez, após cinco anos da promulgação, e já foi realizada (1993-1994). Está exaurida."),
    ("C", "Mutação constitucional é o processo informal de alteração do sentido de uma norma constitucional sem modificação de seu texto.",
     "É a manifestação do chamado poder constituinte difuso."),
    ("E", "A lei editada antes da Constituição de 1988 e materialmente incompatível com ela é declarada inconstitucional pelo STF, em controle concentrado, por meio de ADI.",
     "O STF não admite inconstitucionalidade superveniente: a lei anterior incompatível é não recepcionada (revogada). Cabe ADPF, não ADI."),

    ("C", "Matéria constante de proposta de emenda rejeitada ou havida por prejudicada não pode ser objeto de nova proposta na mesma sessão legislativa.",
     "Art. 60, § 5º. Para projetos de lei, a regra admite exceção (maioria absoluta); para PEC, não."),
    ("E", "As assembleias legislativas podem propor emenda à Constituição Federal desde que pelo menos um terço delas se manifeste, cada uma pela maioria absoluta de seus membros.",
     "Exige-se mais da metade das assembleias, cada uma manifestando-se pela maioria relativa de seus membros (art. 60, III)."),
    ("C", "Não há direito adquirido em face de norma produzida pelo poder constituinte originário.",
     "O poder originário é inicial e ilimitado juridicamente; pode desconstituir situações consolidadas na ordem anterior."),
    ("E", "No direito brasileiro, as normas da Constituição anterior compatíveis com a nova Constituição permanecem em vigor como leis ordinárias, por força do fenômeno automático da desconstitucionalização.",
     "A desconstitucionalização não é automática no Brasil; dependeria de previsão expressa na nova Constituição."),
    ("C", "A repristinação, no ordenamento brasileiro, somente ocorre quando houver disposição expressa nesse sentido.",
     "LINDB, art. 2º, § 3º: salvo disposição em contrário, a lei revogada não se restaura por ter a lei revogadora perdido a vigência."),
    ("E", "A forma republicana de governo figura entre as cláusulas pétreas expressas da Constituição de 1988.",
     "A república não está no art. 60, § 4º. É princípio sensível (art. 34, VII, a)."),
    ("C", "O Código Tributário Nacional, editado como lei ordinária, foi recepcionado pela Constituição de 1988 com status de lei complementar, por tratar de matéria hoje reservada a essa espécie normativa.",
     "Na recepção, importa a compatibilidade material; a forma passa a ser a exigida pela nova Constituição."),
    ("E", "O poder constituinte derivado reformador, por ser permanente e ilimitado, pode abolir a separação dos Poderes mediante emenda aprovada por três quintos dos membros de cada Casa.",
     "O poder reformador é limitado; a separação dos Poderes é cláusula pétrea."),
    ("C", "O parlamentar tem legitimidade para impetrar mandado de segurança perante o STF com o objetivo de impedir a tramitação de proposta de emenda tendente a abolir cláusula pétrea.",
     "É hipótese de controle preventivo judicial: o parlamentar defende o direito ao devido processo legislativo."),
    ("E", "Segundo o entendimento do STF, a cláusula pétrea dos direitos e garantias individuais abrange apenas os direitos previstos no art. 5º da Constituição.",
     "O STF reconheceu direitos individuais fora do art. 5º, como a anterioridade tributária (ADI 939)."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 1º, 25, 34 e 60; ADCT, arts. 3º, 11 e 34; LINDB, art. 2º, § 3º; Lei 9.882/1999.",
    "Supremo Tribunal Federal: ADI 939 (anterioridade tributária), ADI 4.277 (mutação e união homoafetiva), ADI 2 (não recepção, não inconstitucionalidade superveniente).",
    "Doutrina: Sieyès, O que é o Terceiro Estado?; Pedro Lenza, Direito constitucional; Alexandre de Moraes, Direito constitucional; "
    "Gilmar Mendes e Paulo Branco, Curso de direito constitucional.",
    SRC_A,
]
