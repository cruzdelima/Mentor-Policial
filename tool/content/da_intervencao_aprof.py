# -- coding: utf-8 --
"""Direito Administrativo · Intervenção do Estado na propriedade — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:intervencao-do-estado-na-propriedade"

MATERIAL = material(
    "da-intervencao-02", "DA", TOPIC, "aprofundado",
    "Intervenção do Estado na propriedade", "Direito Administrativo · Intervenção na propriedade",
    "administrativo_intervencao_aprofundado", "Administrativo_Intervencao_na_Propriedade_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Intervenção na propriedade",
    ["Intervenção na", "propriedade"],
    ["Limitação administrativa, servidão, requisição, ocupação temporária, tombamento",
     "e desapropriação, com 20 questões no estilo Cebraspe."],
    [("01", "Fundamentos", "função social e supremacia do interesse público"),
     ("02", "Restritivas", "limitação, servidão, requisição, ocupação e tombamento"),
     ("03", "Desapropriação", "espécies, fases, indenização e imissão na posse"),
     ("04", "Situações especiais", "desapropriação indireta, retrocessão e confisco"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Intervenção do Estado na propriedade: modalidades, desapropriação, limitação, servidão, tombamento, requisição e ocupação — Direito Administrativo",
    "Base: Constituição Federal (arts. 5º, XXII a XXV, 182, 184 e 243), Decreto-Lei 3.365/1941, Decreto-Lei 25/1937 e jurisprudência.", 140)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **quadro das modalidades**: quem é afetado (geral × específico), se gera **direito real** e se cabe **indenização**. "
         "Na desapropriação, decore os **prazos de caducidade** (5 e 2 anos), a regra da indenização **prévia, justa e em dinheiro** e as exceções "
         "(títulos da dívida e confisco). A **requisição** interessa ao policial: é o uso de bem particular em **iminente perigo público**."),

    h2("1. Fundamentos"),
    bl("O direito de **propriedade** é garantido (art. 5º, XXII), mas a propriedade deve atender à sua **função social** (art. 5º, XXIII).",
       "A intervenção decorre da **supremacia do interesse público** e do **poder de polícia**.",
       "Compete **privativamente à União** legislar sobre **desapropriação** e **requisições civis e militares** (art. 22, II e III).",
       "Divisão clássica: intervenção **restritiva** (o dono continua dono, mas com limitações: limitação, servidão, requisição, ocupação, tombamento) × "
       "**supressiva** (o Estado transfere a propriedade para si: **desapropriação**)."),

    h2("2. Modalidades restritivas"),
    tb(["Modalidade", "Conceito", "Alcance", "Indenização"], [0.16, 0.42, 0.18, 0.24], [
        ("**Limitação administrativa**", "Imposição **geral e abstrata**, por lei ou ato normativo, que condiciona o uso da propriedade (gabarito de prédios, recuo, "
         "zoneamento)", "**Geral** (indeterminados)", "Em regra, **não**"),
        ("**Servidão administrativa**", "**Direito real público** que autoriza o Poder Público a usar imóvel **específico** para serviço público (passagem de "
         "fios, aqueduto, placas). Instituída por **acordo** ou **sentença**, com registro", "**Específico**", "Só se houver **dano efetivo**"),
        ("**Requisição administrativa**", "Uso de **bens móveis, imóveis ou serviços** particulares em caso de **iminente perigo público** (art. 5º, XXV)",
         "Específico", "**Ulterior**, se houver **dano**"),
        ("**Ocupação temporária**", "Uso transitório de **imóvel** particular (em regra, terreno não edificado vizinho a obra pública) para apoio à execução de "
         "obras e serviços (DL 3.365/1941, art. 36)", "Específico", "Pode haver, se houver dano"),
        ("**Tombamento**", "Proteção do **patrimônio histórico, artístico e cultural** (DL 25/1937; art. 216, § 1º)", "Específico (pode ser geral, de um bairro)",
         "Em regra, **não**; só se esvaziar o direito"),
    ]),
    key("Requisição (art. 5º, XXV) — interessa à atividade policial",
        "No caso de **iminente perigo público**, a autoridade competente poderá usar de propriedade particular, assegurada ao proprietário "
        "**indenização ulterior, se houver dano**. É ato **autoexecutório** (não precisa de ordem judicial), **transitório** e unilateral. "
        "Ex.: uso de veículo particular para socorrer vítimas, ocupação de imóvel em enchente."),
    bl("**Tombamento**: pode ser **voluntário** (a pedido ou com anuência do dono) ou **compulsório**; **provisório** (com a notificação, já produz "
       "efeitos) ou **definitivo** (com a inscrição no **Livro do Tombo**). Pode ser feito pela União, Estados, DF e Municípios. O bem tombado não "
       "pode ser destruído, demolido ou mutilado, nem reparado sem autorização; o dono continua proprietário e pode vendê-lo.",
       "O STF admite que um **ente menor tombe bem de ente maior** (ex.: Município tombar bem do Estado), para proteger o patrimônio cultural.",
       "**Servidão × limitação**: a servidão onera imóvel **determinado** e gera **direito real** em favor do Poder Público; a limitação é geral e não "
       "gera direito real."),

    h2("3. Desapropriação"),
    p("É a **transferência compulsória** da propriedade particular (ou pública de ente menor) para o Poder Público, por **necessidade ou utilidade "
      "pública** ou **interesse social**, mediante **justa e prévia indenização em dinheiro**, ressalvados os casos previstos na Constituição "
      "(art. 5º, XXIV). É forma **originária** de aquisição da propriedade: o bem chega ao Poder Público livre de ônus."),
    tb(["Espécie", "Fundamento", "Indenização", "Quem"], [0.24, 0.3, 0.26, 0.2], [
        ("**Comum (ordinária)**", "Necessidade ou utilidade pública (DL 3.365/1941) ou interesse social (Lei 4.132/1962)", "**Prévia, justa e em dinheiro**", "Todos os entes"),
        ("**Urbanística sancionatória** (art. 182, § 4º, III)", "Imóvel urbano **não edificado, subutilizado ou não utilizado**, após parcelamento compulsório e IPTU "
         "progressivo", "**Títulos da dívida pública**, resgate em até **10 anos**", "**Município**"),
        ("**Rural para reforma agrária** (art. 184)", "Imóvel rural que **não cumpre a função social**", "**Títulos da dívida agrária**, resgate em até **20 anos**; "
         "benfeitorias **úteis e necessárias** em **dinheiro**", "**União**"),
        ("**Confiscatória (expropriação)** (art. 243)", "Propriedades com **culturas ilegais de plantas psicotrópicas** ou exploração de **trabalho escravo**",
         "**Sem indenização**", "União"),
    ]),
    nt("São **insuscetíveis** de desapropriação para reforma agrária a **pequena e a média propriedade rural**, desde que o proprietário não possua "
       "outra, e a **propriedade produtiva** (art. 185)."),
    h3("Procedimento"),
    tb(["Fase", "Regra"], [0.24, 0.76], [
        ("**Declaratória**", "Ato do Poder Executivo (decreto) ou do Legislativo declarando o bem de utilidade pública ou de interesse social. Autoriza as autoridades "
         "a **penetrar no imóvel** e fixa o estado do bem"),
        ("**Caducidade**", "Utilidade pública: a desapropriação deve ser efetivada em **5 anos**, sob pena de caducidade (só nova declaração após **1 ano**). "
         "Interesse social: **2 anos**"),
        ("**Executória**", "**Administrativa** (acordo amigável) ou **judicial** (ação de desapropriação)"),
        ("**Imissão provisória na posse**", "Se o expropriante alegar **urgência** e **depositar** o valor, o juiz o imite na posse; requerida em até **120 dias** "
         "da alegação de urgência"),
        ("**Contestação**", "Na ação, só se discute **vício do processo** e o **preço**; qualquer outra questão vai em ação direta (art. 20 do DL 3.365/1941)"),
    ]),
    bl("Podem ser desapropriados **quaisquer bens**: móveis, imóveis, direitos. **Bens públicos**: a União pode desapropriar bens dos Estados, DF e "
       "Municípios; os Estados, bens dos Municípios — sempre precedido de **autorização legislativa** (DL 3.365/1941, art. 2º, § 2º). O inverso não é permitido.",
       "**Juros compensatórios** (pela perda antecipada da posse): **6% ao ano** (STF, ADI 2.332). **Juros moratórios**: pelo atraso no pagamento."),

    h2("4. Situações especiais"),
    bl("**Desapropriação indireta**: o Poder Público se **apossa** do bem **sem** o devido processo. O dono não pode reaver o bem (já afetado ao interesse "
       "público), mas tem direito à **indenização** por ação própria. Prescrição: **10 anos** (STJ).",
       "**Tredestinação**: dar ao bem destino diferente do declarado. É **lícita** se houver outra **finalidade pública** (ex.: escola no lugar de hospital); "
       "**ilícita** se o bem for desviado do interesse público, o que gera **retrocessão** (direito do ex-proprietário de reaver o bem ou ser indenizado).",
       "**Desapropriação por zona**: abrange área contígua necessária ao desenvolvimento da obra ou as zonas que se valorizarem extraordinariamente."),

    h2("5. Como o Cebraspe cobra"),
    bl("**Limitação** (geral, sem indenização) × **servidão** (específica, direito real, indeniza se houver dano).",
       "**Requisição**: iminente perigo público; indenização **ulterior**, se houver dano; autoexecutória.",
       "**Tombamento**: provisório e definitivo; não retira a propriedade; em regra, sem indenização.",
       "**Desapropriação**: prévia, justa e em dinheiro; exceções: art. 182 (títulos, 10 anos, Município), art. 184 (TDA, 20 anos, União), art. 243 (sem indenização).",
       "**Caducidade**: 5 anos (utilidade pública) e 2 anos (interesse social).",
       "**Contestação** limitada a vício processual e preço; **imissão** com urgência e depósito."),
]

QUIZ = quiz([
    ("C", "No caso de iminente perigo público, a autoridade competente poderá usar de propriedade particular, assegurada ao proprietário indenização ulterior, se houver dano.",
     "Art. 5º, XXV: requisição administrativa."),
    ("E", "A requisição administrativa depende de prévia autorização judicial e de indenização prévia.",
     "É autoexecutória e a indenização é ulterior, se houver dano."),
    ("C", "A limitação administrativa é imposição geral e abstrata que, em regra, não gera direito à indenização.",
     "Atinge proprietários indeterminados."),
    ("E", "A servidão administrativa tem caráter geral e não constitui direito real.",
     "A servidão incide sobre imóvel determinado e constitui direito real público."),
    ("C", "O tombamento não transfere a propriedade do bem ao Poder Público, que apenas impõe restrições ao seu uso e conservação.",
     "O proprietário continua dono e pode alienar o bem."),
    ("E", "Somente a União pode realizar tombamento de bens de valor histórico.",
     "União, Estados, DF e Municípios podem tombar."),
    ("C", "A desapropriação por necessidade ou utilidade pública, ou por interesse social, exige justa e prévia indenização em dinheiro, ressalvados os casos previstos na Constituição.",
     "Art. 5º, XXIV."),
    ("E", "A desapropriação de imóvel rural para fins de reforma agrária é de competência dos estados e indenizada em dinheiro.",
     "É de competência da União e indenizada em títulos da dívida agrária, resgatáveis em até 20 anos; benfeitorias úteis e necessárias em dinheiro."),
    ("C", "As propriedades onde forem localizadas culturas ilegais de plantas psicotrópicas serão expropriadas sem qualquer indenização ao proprietário.",
     "Art. 243."),
    ("E", "A declaração de utilidade pública caduca se a desapropriação não for efetivada no prazo de dez anos.",
     "O prazo de caducidade é de cinco anos (DL 3.365/1941, art. 10)."),

    ("C", "Na ação de desapropriação, a contestação só pode versar sobre vício do processo judicial ou impugnação do preço.",
     "DL 3.365/1941, art. 20."),
    ("E", "Os municípios podem desapropriar bens da União, desde que haja autorização legislativa.",
     "Só o ente maior desapropria bens do menor (União → Estados e Municípios; Estados → Municípios)."),
    ("C", "A desapropriação urbanística sancionatória é de competência do município e indenizada com títulos da dívida pública resgatáveis em até dez anos.",
     "Art. 182, § 4º, III."),
    ("E", "A pequena e a média propriedade rural podem ser desapropriadas para fins de reforma agrária, ainda que seu proprietário não possua outra.",
     "São insuscetíveis, desde que o proprietário não possua outra (art. 185)."),
    ("C", "Na desapropriação indireta, o proprietário não pode reaver o bem já afetado a uma finalidade pública, restando-lhe pleitear indenização.",
     "Apossamento administrativo sem o devido processo."),
    ("E", "A tredestinação é sempre ilícita, mesmo quando o bem desapropriado recebe outra destinação de interesse público.",
     "A tredestinação lícita (outra finalidade pública) é admitida; só a ilícita gera retrocessão."),
    ("C", "Alegada urgência e depositado o valor fixado, o expropriante pode ser imitido provisoriamente na posse do bem.",
     "DL 3.365/1941, art. 15."),
    ("E", "Compete aos estados legislar sobre desapropriação de imóveis situados em seu território.",
     "Compete privativamente à União (art. 22, II)."),
    ("C", "A ocupação temporária permite ao Poder Público utilizar transitoriamente imóvel particular para apoio à execução de obras e serviços públicos.",
     "Ex.: terreno vizinho usado como canteiro de obra."),
    ("E", "A declaração de interesse social para fins de desapropriação caduca em cinco anos.",
     "O prazo para interesse social é de dois anos (Lei 4.132/1962, art. 3º)."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, XXII a XXV, 22, II e III, 182, 184, 185, 216 e 243.",
    "Decreto-Lei 3.365/1941; Lei 4.132/1962; Decreto-Lei 25/1937.",
    "STF: ADI 2.332 (juros compensatórios).",
    "Doutrina: Carvalho Filho, Manual de direito administrativo; Di Pietro, Direito administrativo.",
    SRC_A,
]
