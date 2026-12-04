# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Ética e moral; ética no serviço público — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "GER-01"

MATERIAL = material(
    "ger-etica-02", "GER", TOPIC, "aprofundado",
    "Ética e moral; ética no serviço público", "Conhecimentos Gerais e Ética · Ética e cidadania",
    "etica_servico_publico_aprofundado", "Etica_ServicoPublico_APROFUNDADO.pdf",
    "Ética e cidadania  ·  Decretos 1.171/1994, 6.029/2007 e 9.203/2017",
    ["Ética no", "serviço público"],
    ["Ética e moral, integridade, governança, Código de Ética do servidor, comissões de ética,",
     "acesso à informação, conflito de interesses e nepotismo, com 20 questões no estilo Cebraspe."],
    [("01", "Ética, moral e valores", "conceitos, princípios e integridade"),
     ("02", "Moralidade e governança", "CF, art. 37; Lei 8.112, art. 116, IX; Decreto 9.203/2017"),
     ("03", "Código de Ética do servidor", "Decreto 1.171/1994: regras, deveres, vedações e censura"),
     ("04", "Gestão da ética", "Decreto 6.029/2007, CEP e Código da Alta Administração"),
     ("05", "Transparência e acesso à informação", "Lei 12.527/2011 e Decreto 7.724/2012"),
     ("06", "Conflito de interesses e nepotismo", "Lei 12.813/2013, Decreto 7.203/2010 e SV 13")],
    "Tópico do edital: Ética e moral; ética no serviço público — Conhecimentos Gerais e Ética",
    "Base: CF, art. 37; Lei 8.112/1990, art. 116, IX; Decretos 1.171/1994, 6.029/2007, 7.203/2010, 7.724/2012 e 9.203/2017; "
    "Leis 12.527/2011 e 12.813/2013; Código de Conduta da Alta Administração Federal; Súmula Vinculante 13.", 110)

THEORY = [
    exam("Como estudar este material",
         "No último concurso da PRF, Ética e Cidadania seguiu o roteiro: ética e moral, integridade, **moralidade administrativa**, **governança "
         "(Decreto 9.203/2017)**, **Código de Ética (Decreto 1.171/1994)**, **comissões de ética (Decreto 6.029/2007)**, **Código da Alta "
         "Administração**, **acesso à informação** e **conflito de interesses e nepotismo**. O Cebraspe cobra a **letra** dos decretos e "
         "situações do dia a dia do servidor. Decore os **números**: 3 membros, 3 anos, 20 + 10 dias, 25/15/5 anos, 6 meses, 3º grau."),

    h2("1. Ética, moral e valores"),
    tb(["", "Ética", "Moral"], [0.16, 0.42, 0.42], [
        ("**Origem**", "Grego **ethos** (caráter, modo de ser)", "Latim **mos/mores** (costumes)"),
        ("**Natureza**", "**Reflexão teórica**, filosófica, sobre o comportamento moral; investiga **por que** agir de certo modo",
         "**Conjunto de normas e costumes** vividos por um grupo; diz **o que** fazer"),
        ("**Alcance**", "Pretensão de **universalidade**", "**Particular**, varia no tempo e entre culturas"),
    ]),
    bl("**Valores** são aquilo que uma pessoa ou sociedade considera desejável (honestidade, justiça, respeito). **Princípios** são orientações "
       "gerais que derivam dos valores e guiam a conduta (legalidade, impessoalidade, moralidade).",
       "**Correntes**: a ética **das virtudes** (Aristóteles: o hábito e o meio-termo); a ética **do dever** ou deontológica (Kant: agir por dever, "
       "segundo uma regra que possa valer para todos); a ética **utilitarista** ou consequencialista (avaliar a ação pelas consequências, o "
       "maior bem para o maior número).",
       "**Integridade pública**: alinhamento consistente da conduta a **valores, princípios e normas** éticos comuns, para **priorizar o "
       "interesse público** sobre o privado.",
       "**Ética e cidadania**: a democracia depende de cidadãos que participam e **controlam** o Estado; a **transparência** é o instrumento "
       "desse controle social."),

    h2("2. Moralidade administrativa e governança"),
    bl("**CF, art. 37**: a moralidade é princípio expresso da Administração (LIMPE). O § 4º prevê, para os atos de **improbidade**, a suspensão dos "
       "direitos políticos, a perda da função pública, a indisponibilidade dos bens e o ressarcimento ao erário.",
       "**Lei 8.112/1990, art. 116, IX**: é **dever** do servidor **manter conduta compatível com a moralidade administrativa**.",
       "**Decreto 9.203/2017**: a **governança pública** é o conjunto de mecanismos de **liderança, estratégia e controle** postos em prática "
       "para **avaliar, direcionar e monitorar** a gestão, com vistas à condução de políticas públicas e à prestação de serviços de interesse "
       "da sociedade."),
    tb(["Princípios da governança (Decreto 9.203/2017, art. 3º)"], [1.0], [
        ("**Capacidade de resposta** · **integridade** · **confiabilidade** · **melhoria regulatória** · **prestação de contas e "
         "responsabilidade** · **transparência**",),
    ]),
    nt("Os programas de integridade dos órgãos federais hoje se organizam no **Sistema de Integridade, Transparência e Acesso à Informação "
       "(Sitai)**, criado pelo Decreto 11.529/2023 e coordenado pela **CGU**."),

    h2("3. Código de Ética do servidor (Decreto 1.171/1994)"),
    p("O Código tem três partes: **regras deontológicas** (incisos I a XIII), **deveres** (XIV) e **vedações** (XV), além das **comissões de ética** "
      "(XVI a XXV)."),
    tb(["Regra deontológica", "Conteúdo"], [0.16, 0.84], [
        ("**II**", "O servidor deve decidir entre o legal e o ilegal, o justo e o injusto, o conveniente e o inconveniente, o oportuno e o "
         "inoportuno, mas **principalmente entre o honesto e o desonesto**"),
        ("**III**", "A moralidade não se limita à distinção entre o bem e o mal: o **fim é sempre o bem comum**"),
        ("**IV**", "A remuneração do servidor é custeada pelos **tributos**, inclusive pagos por ele mesmo"),
        ("**VI**", "A função pública **integra-se à vida particular**: a conduta na vida privada pode **acrescer ou diminuir** o seu conceito funcional"),
        ("**VII**", "A **publicidade** é requisito de eficácia e moralidade, salvo segurança nacional, **investigações policiais** ou interesse "
         "superior do Estado, em processo previamente declarado sigiloso"),
        ("**VIII**", "Toda pessoa tem **direito à verdade**; o servidor não pode omiti-la ou falseá-la, **ainda que contrária** aos interesses "
         "da própria pessoa ou da Administração"),
        ("**IX e X**", "Tratar mal quem paga tributos causa **dano moral**; deixar pessoas à espera e formar **longas filas** é **grave dano "
         "moral** aos usuários"),
        ("**XII**", "Toda **ausência injustificada** é fator de **desmoralização** do serviço público"),
    ]),
    bl("**Deveres (XIV)**, entre outros: desempenhar **a tempo** as atribuições; ser **probo, reto, leal e justo**; ter **respeito à hierarquia, "
       "porém sem nenhum temor de representar** contra comprometimento indevido; **resistir a pressões** de superiores e interessados que visem "
       "vantagens indevidas e **denunciá-las**; **comunicar imediatamente** aos superiores ato contrário ao interesse público; manter-se "
       "**atualizado**; exercer com **estrita moderação** as prerrogativas; **abster-se** de usar a função com finalidade estranha ao interesse "
       "público, **mesmo observando as formalidades legais**.",
       "**Vedações (XV)**, entre outras: usar o cargo, **amizades**, tempo, posição e influências para obter **favorecimento** para si ou para "
       "outrem; ser **conivente** com erro por espírito de solidariedade; usar **artifícios para procrastinar**; deixar de usar os **avanços "
       "técnicos e científicos** ao seu alcance; receber **qualquer tipo de ajuda financeira, gratificação, prêmio, comissão ou doação**; "
       "**alterar** documentos; **desviar servidor** para interesse particular; usar **informação privilegiada**; apresentar-se "
       "**embriagado** no serviço ou, **fora dele, habitualmente**.",
       "**Comissão de Ética (XVI)**: em todo órgão e entidade da Administração federal direta, indireta autárquica e fundacional, para "
       "**orientar e aconselhar** sobre a ética profissional e conhecer de imputação passível de censura.",
       "**Pena (XXII)**: a única pena aplicável pela Comissão de Ética é a **censura**, fundamentada em parecer assinado por **todos os "
       "integrantes**, com ciência do faltoso.",
       "**Servidor público (XXIV)**, para o Código: **todo aquele** que, por lei, **contrato** ou qualquer ato jurídico, presta serviço de natureza "
       "permanente, **temporária ou excepcional**, **ainda que sem retribuição financeira**, ligado direta ou indiretamente a órgão do poder "
       "estatal (inclui terceirizados e estagiários)."),
    trap("Pegadinha: censura x penalidade disciplinar",
         "A Comissão de Ética **não** aplica advertência, suspensão ou demissão: essas são penalidades **disciplinares** da Lei 8.112, aplicadas "
         "pela autoridade competente após sindicância ou PAD. A comissão aplica **censura** e, se perceber possível ilícito, **encaminha** os autos "
         "às autoridades."),

    h2("4. Sistema de Gestão da Ética e Alta Administração"),
    bl("**Decreto 6.029/2007**: o **Sistema de Gestão da Ética do Poder Executivo Federal** é integrado pela **Comissão de Ética Pública (CEP)**, "
       "pelas **comissões de ética** do Decreto 1.171/1994 e pelas demais comissões de ética e equivalentes.",
       "**CEP**: **7 brasileiros** de idoneidade moral, reputação ilibada e notória experiência em administração pública, **designados pelo "
       "Presidente da República**, com mandatos de **3 anos**, **não coincidentes**, permitida **uma única recondução**; a atuação **não é "
       "remunerada** e é considerada prestação de **relevante serviço público**. A CEP é instância **consultiva** do Presidente e dos Ministros, "
       "administra o Código da Alta Administração e coordena o sistema.",
       "**Comissões de ética dos órgãos**: **3 membros titulares e 3 suplentes**, servidores do **quadro permanente**, designados pelo dirigente "
       "máximo, com mandatos **não coincidentes de 3 anos**.",
       "**Princípios dos trabalhos**: proteção à **honra e à imagem** do investigado; proteção à **identidade do denunciante**, mantida sob "
       "reserva **se ele desejar**; **independência e imparcialidade** dos membros.",
       "**Quem provoca**: **qualquer cidadão**, agente público, pessoa jurídica de direito privado, associação ou entidade de classe.",
       "O procedimento fica **reservado** até a conclusão; o investigado tem direito de saber o que lhe é imputado e de **ter vista dos autos**, "
       "mesmo antes de notificado, inclusive com cópia. Constatado possível **ilícito penal, civil, de improbidade ou disciplinar**, a comissão "
       "encaminha cópia dos autos às autoridades competentes."),
    tb(["Código de Conduta da Alta Administração Federal (EM 37/2000)", "Regra"], [0.44, 0.56], [
        ("**A quem se aplica**", "Ministros e Secretários de Estado, cargos de natureza especial, secretários-executivos e equivalentes, e "
         "**presidentes e diretores** de agências, autarquias, fundações, empresas públicas e sociedades de economia mista"),
        ("**Informações patrimoniais**", "Enviadas à CEP em até **10 dias** da posse"),
        ("**Presentes**", "**Vedados**, salvo de autoridades estrangeiras em casos **protocolares** com reciprocidade (e brindes nos limites do "
         "regulamento)"),
        ("**Sanções (aplicadas pela CEP)**", "**Advertência** (autoridade **no cargo**) e **censura ética** (autoridade que **já deixou** o "
         "cargo); a CEP pode sugerir a **exoneração**"),
    ]),

    h2("5. Transparência e acesso à informação (Lei 12.527/2011 e Decreto 7.724/2012)"),
    bl("**Regra**: a **publicidade** é a regra e o **sigilo**, a exceção.",
       "**Transparência ativa**: o órgão divulga, **independentemente de pedido**, em local de fácil acesso e na internet: competências e "
       "estrutura, repasses, despesas, licitações e contratos, programas e obras, perguntas frequentes. No Executivo federal, inclui a "
       "**remuneração individualizada** dos servidores (o STF admite a divulgação com nome e valores). Municípios com até **10.000 habitantes** "
       "estão dispensados da divulgação obrigatória **na internet** (mantida a das informações orçamentárias em tempo real).",
       "**Transparência passiva (pedido)**: qualquer interessado, por **qualquer meio legítimo**, com **identificação** e especificação da "
       "informação; são **vedadas exigências quanto aos motivos** do pedido.",
       "**Prazo**: acesso **imediato**; não sendo possível, até **20 dias**, prorrogáveis por **10 dias** com justificativa expressa. O serviço é "
       "**gratuito**, salvo o custo de reprodução (dispensado para quem declarar não poder pagar).",
       "**Não são atendidos** (Decreto 7.724/2012) pedidos **genéricos**, **desproporcionais ou desarrazoados**, ou que exijam **trabalho adicional** "
       "de análise, interpretação ou consolidação de dados.",
       "**Recursos no Executivo federal**: **10 dias** à autoridade **hierarquicamente superior** (decide em **5 dias**); depois à autoridade "
       "**máxima** do órgão; depois à **CGU**; por fim, à **Comissão Mista de Reavaliação de Informações (CMRI)**."),
    tb(["Classificação (art. 24)", "Prazo máximo de restrição"], [0.5, 0.5], [
        ("**Ultrassecreta**", "**25 anos** (prorrogável uma única vez)"),
        ("**Secreta**", "**15 anos**"),
        ("**Reservada**", "**5 anos**"),
        ("**Informações pessoais** (art. 31)", "Acesso restrito por até **100 anos**"),
    ]),
    nt("Não pode ser negado acesso a informação necessária à **tutela de direitos fundamentais**, e as informações sobre **violação de direitos "
       "humanos** praticada por agentes públicos **não podem** ser objeto de restrição."),

    h2("6. Conflito de interesses e nepotismo"),
    key("Conflito de interesses (Lei 12.813/2013)",
        "É a situação gerada pelo **confronto entre interesses públicos e privados** que possa comprometer o interesse coletivo ou influenciar, "
        "de maneira imprópria, o desempenho da função. Ele **independe** de lesão ao patrimônio público e do **recebimento de vantagem**."),
    bl("**No exercício** (art. 5º), configura conflito, entre outros: divulgar ou usar **informação privilegiada**; prestar serviço ou manter "
       "negócio com quem tem **interesse em decisão** do agente; atuar como **procurador ou consultor** de interesses privados junto a órgãos "
       "públicos; praticar ato em benefício de pessoa jurídica de que participe o agente, o **cônjuge, companheiro ou parentes até o 3º grau**; "
       "receber **presente** de quem tenha interesse em sua decisão, fora dos limites do regulamento.",
       "**Após deixar o cargo** (art. 6º): **a qualquer tempo**, é vedado usar informação privilegiada; por **6 meses** (quarentena), salvo "
       "autorização, é vedado prestar serviço a quem teve relacionamento relevante com o cargo, assumir cargo em empresa da área, celebrar "
       "contratos de consultoria com o órgão e intervir em favor de interesse privado perante ele.",
       "**Dúvida**: o agente **consulta** a **CEP** (Alta Administração) ou a **CGU** (demais agentes).",
       "**Consequências**: improbidade administrativa (art. 11 da Lei 8.429/1992) e pena disciplinar de **demissão**."),
    tb(["Nepotismo", "Regra"], [0.28, 0.72], [
        ("**Súmula Vinculante 13**", "Viola a Constituição nomear **cônjuge, companheiro ou parente** em linha reta, colateral ou por afinidade, "
         "**até o 3º grau, inclusive**, da autoridade nomeante ou de servidor com cargo de direção, chefia ou assessoramento, para **cargo em "
         "comissão, de confiança ou função gratificada**, inclusive por **designações recíprocas** (nepotismo cruzado), em **todos os Poderes "
         "e entes**"),
        ("**Decreto 7.203/2010**", "No Executivo federal, mesma ideia; **familiar** = cônjuge, companheiro ou parente até o **3º grau**. Veda também "
         "a contratação direta, **sem licitação**, de empresa com sócio ou administrador familiar de quem atua na área da contratação"),
        ("**Não é nepotismo**", "Nomeação de **servidor efetivo** compatível com o cargo (sem subordinação direta ao parente); vínculo familiar "
         "**posterior** à nomeação; contratados por **processo seletivo** (temporários, estagiários); e, em regra, nomeação para cargos "
         "**políticos** (Ministro, Secretário), salvo fraude"),
        ("**Graus de parentesco**", "Pais e filhos: **1º**; avós, netos e **irmãos**: **2º**; tios, sobrinhos, bisavós e bisnetos: **3º**; "
         "**primos: 4º**. Afinidade: sogros (1º), **cunhados (2º)**"),
    ]),
    trap("Pegadinha: o primo",
         "**Primo** é parente de **4º grau**: fica **fora** da vedação. Por isso, satisfeitos os requisitos legais, a contratação de empresa em que "
         "o primo da autoridade é sócio **não** é barrada pelo Decreto 7.203/2010."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Ética** reflete e pretende ser universal; **moral** é prática, cultural e histórica.",
       "**Governança**: liderança, estratégia e controle; seis princípios do Decreto 9.203/2017.",
       "**Decreto 1.171**: honesto x desonesto; bem comum; vida privada conta; direito à verdade; pena única: **censura**.",
       "**Decreto 6.029**: CEP com **7** membros e **3 anos**; comissões com **3 + 3** e **3 anos**; denunciante protegido se quiser.",
       "**LAI**: sem motivo; **20 + 10** dias; recurso em **10**, decisão em **5**; **25/15/5** anos; pessoais **100** anos.",
       "**Conflito**: independe de dano ou vantagem; quarentena de **6 meses**. **Nepotismo**: até o **3º grau**; primo fica fora."),
]

QUIZ = quiz([
    ("C", "A ética é a reflexão teórica sobre o comportamento moral, ao passo que a moral corresponde ao conjunto de normas e costumes vividos "
     "por um grupo em determinado tempo.", "Ética: teoria e reflexão; moral: prática e costumes."),
    ("E", "Por ser universal e imutável, a moral não varia entre culturas nem ao longo do tempo.", "A moral é histórica e cultural."),
    ("C", "Manter conduta compatível com a moralidade administrativa é dever do servidor público federal previsto na Lei 8.112/1990.",
     "Art. 116, IX."),
    ("E", "Pelo Decreto 9.203/2017, a governança pública compreende os mecanismos de legalidade, publicidade e eficiência.",
     "Os mecanismos são liderança, estratégia e controle."),
    ("C", "Integridade, transparência e capacidade de resposta estão entre os princípios da governança pública do Decreto 9.203/2017.",
     "Art. 3º."),
    ("E", "Pelo Código de Ética do servidor, a conduta do servidor em sua vida privada é irrelevante para o seu conceito funcional.",
     "Pode acrescer ou diminuir o seu bom conceito (inciso VI)."),
    ("C", "Segundo o Código de Ética, toda pessoa tem direito à verdade, que o servidor não pode omitir ou falsear, ainda que seja contrária aos "
     "interesses da própria Administração.", "Inciso VIII."),
    ("E", "A Comissão de Ética pode aplicar ao servidor as penas de advertência e suspensão.", "A única pena aplicável pela comissão é a censura."),
    ("C", "Para fins do Código de Ética, considera-se servidor público inclusive quem presta serviço temporário à Administração, ainda que sem "
     "retribuição financeira.", "Inciso XXIV."),
    ("E", "A Comissão de Ética Pública é composta por cinco membros, designados pelo Presidente da República para mandatos de dois anos.",
     "São 7 membros, com mandatos de 3 anos."),
    ("C", "Um servidor da PRF, por espírito de solidariedade, deixa de relatar que um colega adulterou um documento. Sua conduta é vedada pelo "
     "Código de Ética.", "Vedação de ser conivente com erro ou infração (XV, c)."),
    ("E", "Um policial recebe, de um empresário cujo processo está em sua unidade, uma cesta de presentes como agradecimento pelo bom "
     "atendimento. Como o serviço já foi prestado regularmente, não há violação ética.",
     "É vedado receber qualquer tipo de presente ou vantagem (XV, g) e configura conflito de interesses (Lei 12.813, art. 5º)."),
    ("C", "Cidadão que denuncia infração ética de servidor à Comissão de Ética pode ter sua identidade mantida sob reserva, se assim desejar.",
     "Decreto 6.029/2007, art. 10."),
    ("E", "O servidor investigado pela Comissão de Ética só pode ter vista dos autos depois de concluída a apuração.",
     "Tem direito de vista e cópia, mesmo antes de notificado."),
    ("C", "Um cidadão pede à PRF informações sobre contratos de manutenção de viaturas, sem dizer para que as quer. O órgão não pode exigir a "
     "motivação do pedido.", "LAI, art. 10, § 3º."),
    ("E", "Não sendo possível o acesso imediato, o órgão tem trinta dias, prorrogáveis por mais trinta, para responder ao pedido de informação.",
     "São 20 dias, prorrogáveis por 10 (LAI, art. 11)."),
    ("C", "A informação classificada como reservada tem prazo máximo de restrição de acesso de cinco anos.", "LAI, art. 24."),
    ("E", "O conflito de interesses só se configura quando houver lesão ao patrimônio público ou recebimento de vantagem pelo agente.",
     "Independe de ambos (Lei 12.813, art. 4º, § 2º)."),
    ("C", "Satisfeitos os requisitos legais, a contratação direta, por órgão federal, de empresa na qual o primo da autoridade seja sócio não é "
     "vedada pela regra antinepotismo.", "Primo é parente de 4º grau; a vedação vai até o 3º."),
    ("E", "A nomeação do cunhado de um chefe de setor para cargo em comissão subordinado a ele não configura nepotismo, por se tratar de "
     "parentesco por afinidade.", "Cunhado é parente por afinidade de 2º grau, alcançado pela SV 13 e pelo Decreto 7.203/2010."),
], 20)

SOURCES = [
    "Constituição Federal, art. 37; Lei 8.112/1990, art. 116, IX.",
    "Decreto 1.171/1994 (Código de Ética Profissional do Servidor Público Civil do Poder Executivo Federal); Decreto 6.029/2007; "
    "Código de Conduta da Alta Administração Federal (Exposição de Motivos 37/2000).",
    "Decreto 9.203/2017; Decreto 11.529/2023; Lei 12.527/2011 e Decreto 7.724/2012; Lei 12.813/2013; Decreto 7.203/2010; Súmula Vinculante 13.",
    SRC_A,
]
