# -- coding: utf-8 --
"""Legislação de Trânsito · Penalidades e medidas administrativas — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-08"

MATERIAL = material(
    "tran-penalidades-02", "TRAN", TOPIC, "aprofundado",
    "Penalidades e medidas administrativas", "Legislação de Trânsito · CTB",
    "transito_penalidades_aprofundado", "Transito_Penalidades_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 256 a 279-A",
    ["Penalidades e medidas", "administrativas"],
    ["Advertência, multa, suspensão por pontos, cassação, reciclagem, responsabilidade",
     "e as medidas administrativas, com 20 questões no estilo Cebraspe."],
    [("01", "Penalidades e responsabilidade", "arts. 256 e 257"),
     ("02", "Advertência e multa", "arts. 258, 259 e 267"),
     ("03", "Suspensão do direito de dirigir", "art. 261: 20, 30 e 40 pontos"),
     ("04", "Cassação e reciclagem", "arts. 263 a 268"),
     ("05", "Medidas administrativas", "arts. 269 a 279-A"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Penalidades e medidas administrativas — Legislação de Trânsito",
    "Base: CTB, arts. 256 a 279-A e 328 (Leis 13.281/2016, 14.071/2020 e 14.599/2023).", 110)

THEORY = [
    exam("Como estudar este material",
         "O ponto mais cobrado é a diferença entre **penalidade** (aplicada pela **autoridade**, depois de processo) e **medida administrativa** "
         "(adotada pelo **agente**, na hora, para proteger a vida). A banca adora dizer que “retenção” ou “remoção” é penalidade: **não é**. "
         "Depois, decore a escada de pontos (**20, 30, 40**), os prazos de suspensão e as hipóteses de **cassação**."),

    h2("1. Penalidades (art. 256) e responsabilidade (art. 257)"),
    tb(["Art. 256", "Penalidades"], [0.12, 0.88], [
        ("**I**", "**Advertência por escrito**"),
        ("**II**", "**Multa**"),
        ("**III**", "**Suspensão do direito de dirigir**"),
        ("**IV**", "**Revogado** (era a apreensão do veículo, extinta pela Lei 13.281/2016)"),
        ("**V e VI**", "**Cassação** da CNH e da **Permissão para Dirigir**"),
        ("**VII**", "**Frequência obrigatória em curso de reciclagem**"),
    ]),
    bl("As penalidades são impostas pela **autoridade de trânsito** com jurisdição sobre a via e **não elidem** as punições penais pelos crimes "
       "de trânsito (§ 1º).",
       "**Art. 266**: cometidas **simultaneamente** duas ou mais infrações, as penalidades são aplicadas **cumulativamente**."),
    tb(["Art. 257", "Quem responde"], [0.22, 0.78], [
        ("**Proprietário** (§ 2º)", "Regularização e formalidades do veículo, **conservação** e inalterabilidade das características, **habilitação "
         "legal e compatível** de quem conduz"),
        ("**Condutor** (§ 3º)", "Atos praticados **na direção** do veículo"),
        ("**Embarcador** (§ 4º)", "**Excesso de peso** quando for o **único remetente** e o peso declarado na nota fiscal for **inferior** ao aferido"),
        ("**Transportador e embarcador** (§§ 5º e 6º)", "**Solidários** pelo excesso de peso em certas hipóteses (carga de mais de um embarcador, PBT "
         "acima do declarado)"),
    ]),
    bl("**§ 7º (Lei 14.071/2020)**: não sendo imediata a identificação do infrator, o **principal condutor** ou o **proprietário** tem **30 dias** "
       "da notificação da autuação para **indicá-lo**; não o fazendo, responde pela infração o principal condutor ou, na falta dele, o "
       "proprietário.",
       "**§ 8º**: a **pessoa jurídica** proprietária que **não indica** o condutor paga **nova multa** (NIC), de valor igual ao da multa "
       "originária **multiplicado** pelo número de infrações iguais cometidas em 12 meses."),

    h2("2. Advertência por escrito e multa"),
    key("Art. 267 (Lei 14.071/2020)",
        "**Deverá** ser imposta a **advertência por escrito** à infração de natureza **leve ou média**, passível de multa, **caso o infrator não "
        "tenha cometido nenhuma outra infração nos últimos 12 meses**. Antes de 2021, a advertência era **faculdade** da autoridade; hoje é "
        "**obrigatória** quando preenchidos os requisitos."),
    bl("Valores (art. 258): gravíssima **R$ 293,47**; grave **R$ 195,23**; média **R$ 130,16**; leve **R$ 88,38**.",
       "Pontos (art. 259): **7, 5, 4 e 3**. Infrações punidas **especificamente com suspensão** **não somam pontos** (art. 259, § 4º, III): "
       "já levam à suspensão própria. O pagamento antecipado gera **desconto de 20%** (ou 40% no sistema eletrônico), visto no tópico de "
       "processo administrativo."),
    trap("Pegadinha: advertência",
         "Advertência **não** se aplica a infração **grave ou gravíssima**, e o requisito é não ter cometido **nenhuma outra infração** em 12 "
         "meses (não basta não ser reincidente na mesma infração)."),

    h2("3. Suspensão do direito de dirigir (art. 261)"),
    tb(["Hipótese", "Regra (Lei 14.071/2020)"], [0.32, 0.68], [
        ("**I — Por pontos em 12 meses**", "**20 pontos**, se houver **duas ou mais** gravíssimas; **30 pontos**, se houver **uma** gravíssima; "
         "**40 pontos**, se **não** houver gravíssima"),
        ("**Prazo (inciso I)**", "De **6 meses a 1 ano**; na reincidência em 12 meses, de **8 meses a 2 anos**"),
        ("**II — Infração com suspensão específica**", "Ex.: álcool, racha, velocidade acima de 50%"),
        ("**Prazo (inciso II)**", "De **2 a 8 meses**, salvo prazo próprio no artigo (ex.: álcool, **12 meses**); na reincidência, de **8 a 18 "
         "meses**"),
        ("**Condutor que exerce atividade remunerada (§ 5º)**", "Suspensão por pontos só aos **40 pontos**, **qualquer** que seja a natureza das "
         "infrações; ao atingir **30 pontos**, pode fazer **curso preventivo de reciclagem**"),
        ("**Curso preventivo (§§ 6º e 7º)**", "Concluído, os pontos são **eliminados**; nova opção só depois de **12 meses**"),
    ]),
    bl("Cumprida a suspensão **e** o curso de reciclagem, a CNH é **devolvida imediatamente** (§ 2º).",
       "Dirigir depois de **notificado da suspensão** é a infração do art. 162, II (gravíssima, 3x) e leva à **cassação** (§ 9º; art. 263, I).",
       "Quem aplica: suspensão por **pontos**, o órgão **estadual**; suspensão **específica**, o órgão autuador que tenha essa competência "
       "(ex.: **PRF**, art. 20, XII)."),

    h2("4. Cassação e curso de reciclagem"),
    tb(["Art. 263", "A cassação ocorre:"], [0.1, 0.9], [
        ("**I**", "Quando, **suspenso** o direito de dirigir, o infrator **conduzir qualquer veículo**"),
        ("**II**", "Na **reincidência, em 12 meses**, das infrações do art. 162, III (**categoria diferente**) e dos arts. **163, 164** (entregar ou "
         "permitir a direção), **165** (álcool), **173** (racha), **174** (exibição) e **175** (manobra perigosa)"),
        ("**III**", "Quando **condenado judicialmente** por delito de trânsito"),
    ]),
    bl("**§ 2º**: decorridos **2 anos** da cassação, o infrator pode requerer a **reabilitação**, submetendo-se a **todos os exames**.",
       "**Art. 278-A**: condutor que usa o veículo para **receptação, descaminho ou contrabando**, condenado com trânsito em julgado, tem a "
       "habilitação **cassada** ou fica **impedido de se habilitar por 5 anos**.",
       "**Art. 265**: suspensão e cassação exigem **decisão fundamentada**, em **processo administrativo** com amplo direito de defesa."),
    tb(["Art. 268: curso de reciclagem", "Quando"], [0.4, 0.6], [
        ("**II**", "Quando **suspenso** o direito de dirigir"),
        ("**III**", "Quando envolvido em **sinistro grave** para o qual tenha **contribuído**, **independentemente de processo judicial**"),
        ("**IV**", "Quando **condenado** judicialmente por delito de trânsito"),
        ("**V**", "A qualquer tempo, se constatado que coloca em **risco** a segurança do trânsito"),
        ("**VI**", "Em outras situações definidas pelo **CONTRAN**"),
    ]),
    nt("Nos casos dos incisos III, IV e V, exige-se também **avaliação psicológica**."),

    h2("5. Medidas administrativas (arts. 269 a 279-A)"),
    key("Art. 269, §§ 1º e 2º",
        "As medidas administrativas têm por **objetivo prioritário a proteção à vida e à incolumidade física** da pessoa. Elas **não elidem** as "
        "penalidades: têm caráter **complementar**."),
    bl("**Rol (art. 269)**: retenção do veículo; remoção do veículo; recolhimento da CNH, da Permissão, do CRV e do CLA; transbordo do excesso "
       "de carga; teste de alcoolemia ou perícia de substância entorpecente; recolhimento de **animais soltos** nas vias e na faixa de domínio; "
       "realização de exames de aptidão, legislação, primeiros socorros e direção."),
    tb(["Medida", "Regra"], [0.22, 0.78], [
        ("**Retenção** (art. 270)", "Sanada a irregularidade **no local**, o veículo é liberado. Se não puder, e houver segurança, é entregue a "
         "**condutor habilitado**, com **recolhimento do CLA** e prazo de **até 30 dias** para regularizar; sem condutor habilitado, é **removido**. "
         "A critério do agente, **não** se retém de imediato **coletivo com passageiros**, nem carga **perigosa ou perecível**, se houver "
         "segurança"),
        ("**Remoção** (art. 271)", "Para o **depósito**; restituição após pagamento de **multas, taxas e despesas** de remoção e estada (estada "
         "limitada a **6 meses**). Não reclamado em **60 dias**, o veículo vai a **leilão** (art. 328)"),
        ("**Recolhimento da CNH** (art. 272)", "Além dos casos do Código, quando houver suspeita de **inautenticidade ou adulteração**"),
        ("**Recolhimento do CRV** (art. 273)", "Suspeita de inautenticidade ou adulteração; ou veículo alienado **sem transferência em 30 dias**"),
        ("**Recolhimento do CLA** (art. 274)", "Suspeita de inautenticidade; **licenciamento vencido**; retenção não sanável no local"),
        ("**Transbordo** (art. 275)", "Condição para prosseguir viagem com **excesso de peso**, às custas do proprietário, sem prejuízo da multa"),
        ("**Evasão da pesagem** (art. 278)", "Multa do art. 209 e obrigação de **retornar** ao ponto de pesagem"),
        ("**Tacógrafo** (art. 279)", "Em sinistro com vítima, só o **perito oficial** retira o disco ou a unidade de registro"),
    ]),
    trap("Pegadinha: penalidade x medida",
         "**Penalidade** (advertência, multa, suspensão, cassação, reciclagem) pune e depende de processo. **Medida administrativa** (retenção, "
         "remoção, recolhimento, transbordo, teste) é imediata e preventiva. A **apreensão do veículo** deixou de existir como penalidade em 2016."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Penalidades**: advertência, multa, suspensão, cassação (CNH e Permissão), reciclagem. **Medidas**: retenção, remoção, recolhimento, "
       "transbordo, testes.",
       "**Advertência**: obrigatória para **leve ou média** sem outra infração em 12 meses.",
       "**Pontos**: 20 (2+ gravíssimas), 30 (1), 40 (nenhuma); **remunerado**: 40 sempre.",
       "**Suspensão**: pontos 6 meses a 1 ano (8 meses a 2 anos); específica 2 a 8 meses (8 a 18).",
       "**Cassação**: dirigir suspenso, reincidência nas infrações listadas, condenação; reabilitação após **2 anos**.",
       "**Retenção**: até **30 dias** para regularizar; **remoção**: estada até 6 meses; leilão após **60 dias**."),
]

QUIZ = quiz([
    ("C", "São penalidades previstas no CTB a advertência por escrito, a multa, a suspensão do direito de dirigir, a cassação da CNH e da "
     "Permissão para Dirigir e a frequência obrigatória em curso de reciclagem.", "Art. 256."),
    ("E", "A remoção do veículo é penalidade de trânsito aplicada pela autoridade após o devido processo administrativo.",
     "É medida administrativa (art. 269, II)."),
    ("C", "A suspensão do direito de dirigir por pontos ocorre ao atingir 30 pontos em doze meses, quando houver uma infração gravíssima na "
     "pontuação.", "Art. 261, I, b."),
    ("E", "O condutor sem nenhuma infração gravíssima na pontuação tem o direito de dirigir suspenso ao atingir 20 pontos em doze meses.",
     "Sem gravíssima, o limite é 40 pontos (art. 261, I, c)."),
    ("C", "Na suspensão por pontos, o prazo é de seis meses a um ano e, na reincidência em doze meses, de oito meses a dois anos.",
     "Art. 261, § 1º, I."),
    ("E", "A advertência por escrito pode ser aplicada a infração grave, desde que o infrator não seja reincidente.",
     "Só leve ou média, sem outra infração em 12 meses (art. 267)."),
    ("C", "Será cassada a CNH do condutor que, com o direito de dirigir suspenso, conduzir qualquer veículo.", "Art. 263, I."),
    ("E", "Após a cassação da CNH, o infrator pode requerer a reabilitação depois de um ano, bastando refazer o exame de direção.",
     "Após 2 anos, com todos os exames (art. 263, § 2º)."),
    ("C", "As medidas administrativas têm caráter complementar às penalidades e por objetivo prioritário a proteção à vida e à incolumidade "
     "física.", "Art. 269, §§ 1º e 2º."),
    ("E", "O veículo removido ao depósito e não reclamado pelo proprietário poderá ser levado a leilão após trinta dias.",
     "Após 60 dias (art. 328)."),
    ("C", "Um motorista de caminhão que exerce atividade remunerada acumula 32 pontos, com duas infrações gravíssimas, em doze meses. Ele "
     "ainda não terá o direito de dirigir suspenso por pontos.", "Para quem exerce atividade remunerada, o limite é 40 pontos (art. 261, § 5º)."),
    ("E", "Um policial rodoviário constata pneu careca em um ônibus lotado de passageiros. Pelo CTB, deve retê-lo imediatamente no local, "
     "ainda que o veículo ofereça condições de segurança para seguir viagem.",
     "A critério do agente, não se retém de imediato coletivo com passageiros que ofereça segurança (art. 270, § 5º)."),
    ("C", "Uma empresa proprietária de veículo flagrado por radar deixa de indicar o condutor no prazo. Além da multa original, ela fica "
     "sujeita a nova multa, calculada com base no número de infrações iguais cometidas em doze meses.", "Art. 257, § 8º."),
    ("E", "O embarcador nunca responde pela infração de excesso de peso, que é sempre de responsabilidade do condutor.",
     "Responde quando for o único remetente e o peso declarado for inferior ao aferido (art. 257, § 4º)."),
    ("C", "Um condutor flagrado com veículo cuja irregularidade não pode ser sanada no local pode ter o veículo entregue a outro condutor "
     "habilitado, com recolhimento do CLA e prazo de até trinta dias para a regularização.", "Art. 270, § 2º."),
    ("E", "O condutor reincidente, em doze meses, na infração de dirigir sem cinto de segurança tem sua CNH cassada.",
     "O art. 263, II, lista apenas as infrações dos arts. 162, III, 163, 164, 165, 173, 174 e 175."),
    ("C", "O condutor envolvido em sinistro grave para o qual tenha contribuído pode ser submetido a curso de reciclagem independentemente de "
     "processo judicial.", "Art. 268, III."),
    ("E", "Em sinistro com vítima envolvendo caminhão com tacógrafo, o policial que atende a ocorrência deve retirar o disco do aparelho e "
     "entregá-lo ao proprietário.", "Somente o perito oficial pode retirá-lo (art. 279)."),
    ("C", "O recolhimento do CRV ocorre, entre outros casos, quando o veículo for alienado e a propriedade não for transferida em trinta dias.",
     "Art. 273, II."),
    ("E", "O condutor que concluir o curso preventivo de reciclagem pode repeti-lo a cada seis meses para evitar a suspensão.",
     "Nova opção só depois de 12 meses (art. 261, § 7º)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 256 a 279-A e 328, com as Leis 13.281/2016, 14.071/2020 e 14.599/2023.",
    SRC_A,
]
