# -- coding: utf-8 --
"""Legislação de Trânsito · Infrações de trânsito — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-07"

MATERIAL = material(
    "tran-infracoes-02", "TRAN", TOPIC, "aprofundado",
    "Infrações de trânsito", "Legislação de Trânsito · CTB",
    "transito_infracoes_aprofundado", "Transito_Infracoes_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 161 a 255",
    ["Infrações", "de trânsito"],
    ["Conceito, natureza, valores e pontos, e as infrações mais cobradas:",
     "álcool, velocidade, ultrapassagem, sinistro, motos e celular, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e classificação", "arts. 161, 258 e 259"),
     ("02", "Álcool, drogas e toxicológico", "arts. 165 a 165-D, 276 e 277"),
     ("03", "Condutas perigosas e sinistros", "arts. 170 a 178, 191 e 253-A"),
     ("04", "Circulação e ultrapassagem", "arts. 186 a 213"),
     ("05", "Velocidade, luzes e direção", "arts. 218 a 252"),
     ("06", "Estacionamento, carga e documentos", "arts. 179 a 183, 231 a 239 e 244")],
    "Tópico do edital: Infrações de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 161 a 255, 258, 259, 276 e 277 (Leis 13.281/2016, 14.071/2020 e 14.599/2023); Res. CONTRAN 1.031/2026.", 130)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe raramente pede o número do artigo; pede a **natureza** (leve, média, grave, gravíssima), o **fator multiplicador** da "
         "multa, se há **suspensão** e qual é a **medida administrativa**. Comece pelas gravíssimas com multiplicador e suspensão (álcool, "
         "recusa, racha, forçar passagem, velocidade acima de 50%, bloqueio de via) e depois revise as do dia a dia da rodovia "
         "(ultrapassagem, acostamento, cinto, celular)."),

    h2("1. Conceito e classificação"),
    key("Art. 161 (Lei 14.071/2020)",
        "Constitui infração de trânsito a inobservância de **qualquer preceito do CTB ou da legislação complementar**, e o infrator sujeita-se às "
        "**penalidades e medidas administrativas previstas no Código**. Depois da ADI 2.998 (STF), as **resoluções do CONTRAN não podem criar "
        "penalidades**: elas só regulamentam."),
    tb(["Natureza (art. 258)", "Multa", "Pontos (art. 259)"], [0.34, 0.33, 0.33], [
        ("**Gravíssima**", "**R$ 293,47**", "**7**"),
        ("**Grave**", "**R$ 195,23**", "**5**"),
        ("**Média**", "**R$ 130,16**", "**4**"),
        ("**Leve**", "**R$ 88,38**", "**3**"),
    ]),
    bl("Algumas gravíssimas têm a multa **multiplicada** (fator 2, 3, 5, 10, 20 ou 60) e, muitas vezes, **suspensão** do direito de dirigir.",
       "Na **reincidência em 12 meses**, várias infrações (álcool, recusa, racha, forçar passagem, ultrapassagem proibida) têm a multa "
       "**aplicada em dobro**.",
       "O condutor identificado recebe os pontos das infrações de **sua responsabilidade**, **exceto** (art. 259, § 4º): as cometidas por "
       "**passageiros de ônibus** em viagens de longa distância; as **documentais e do proprietário** (arts. 221, 230, VII e XXI, 232, 233, "
       "233-A, 240 e 241); e as punidas **especificamente com suspensão** do direito de dirigir (ex.: álcool, racha), que **não geram pontos**."),

    h2("2. Álcool, drogas e exame toxicológico"),
    tb(["Infração", "Natureza e consequências"], [0.5, 0.5], [
        ("**Art. 165**: dirigir sob a influência de **álcool** ou de outra substância psicoativa que determine dependência",
         "**Gravíssima**, multa **10x** e **suspensão por 12 meses**; recolhimento da habilitação e retenção do veículo. Reincidência em 12 "
         "meses: multa em **dobro**"),
        ("**Art. 165-A**: **recusar-se** ao teste, exame clínico, perícia ou outro procedimento", "As **mesmas** do art. 165"),
        ("**Art. 165-B**: dirigir (C, D, E) **sem ter feito** o exame toxicológico", "**Gravíssima**, multa **5x**; reincidência: **10x** e "
         "suspensão"),
        ("**Art. 165-C**: dirigir com **resultado positivo** no toxicológico", "**Gravíssima**, multa **5x**; reincidência: **10x** e suspensão"),
        ("**Art. 165-D**: deixar de fazer o toxicológico **após 30 dias** do vencimento", "**Gravíssima**, multa **5x**; competência do órgão "
         "**estadual** de registro da CNH"),
        ("**Art. 166**: **confiar** a direção a pessoa que, mesmo habilitada, não está em condições físicas ou psíquicas de dirigir",
         "**Gravíssima**, multa"),
    ]),
    bl("**Art. 276**: **qualquer concentração** de álcool por litro de sangue ou de ar alveolar sujeita às penalidades do art. 165; o CONTRAN "
       "fixa só as **margens de tolerância** dos aparelhos.",
       "**Res. CONTRAN 1.031/2026** (substituiu a 432/2013): a infração se caracteriza com etilômetro de **0,05 mg/L ou mais**, descontado o "
       "erro máximo admissível; a partir de **0,34 mg/L**, também há **crime** (art. 306). Por sinais, exigem-se ao menos **dois sinais** de "
       "alteração da capacidade psicomotora.",
       "**Art. 277, §§ 2º e 3º**: a infração do art. 165 também pode ser provada por **imagem, vídeo, sinais** ou outras provas; a **recusa** "
       "leva às penalidades do art. 165-A."),
    trap("Pegadinha: tolerância zero",
         "Os 0,05 mg/L **não** são uma quantidade permitida: é a primeira leitura que, **depois do desconto** do erro do aparelho, ainda dá "
         "resultado positivo. E o **pré-teste** (bafômetro passivo) é só indicativo: **não** caracteriza infração."),

    h2("3. Condutas perigosas e sinistros"),
    tb(["Infração", "Natureza e consequências"], [0.55, 0.45], [
        ("**Art. 170**: dirigir **ameaçando** pedestres que atravessam a via ou os demais veículos", "**Gravíssima** + **suspensão**; retenção e "
         "recolhimento da habilitação"),
        ("**Art. 173**: **disputar corrida** (racha)", "**Gravíssima**, **10x** + suspensão; recolhimento e **remoção**; reincidência: dobro"),
        ("**Art. 174**: **promover ou participar**, sem permissão, de competição, exibição ou demonstração de perícia na via", "**Gravíssima**, "
         "**10x** + suspensão; vale para **promotores e condutores**"),
        ("**Art. 175**: **manobra perigosa**: arrancada brusca, derrapagem ou frenagem com arrastamento de pneus", "**Gravíssima**, **10x** + "
         "suspensão; remoção"),
        ("**Art. 176**: envolvido em sinistro **com vítima**, deixar de prestar **socorro**, de sinalizar, de **preservar o local**, de remover "
         "o veículo quando determinado ou de **identificar-se** ao policial", "**Gravíssima**, **5x** + suspensão; recolhimento da habilitação"),
        ("**Art. 177**: deixar de prestar socorro **quando solicitado** pela autoridade", "**Grave**"),
        ("**Art. 178**: sinistro **sem vítima**: não remover o veículo quando necessário à segurança e fluidez", "**Média**"),
        ("**Art. 191**: **forçar passagem** entre veículos que, em sentidos opostos, estão na iminência de se cruzar numa ultrapassagem",
         "**Gravíssima**, **10x** + suspensão; reincidência: dobro"),
        ("**Art. 253-A**: usar veículo para **interromper, restringir ou perturbar** deliberadamente a circulação, sem autorização",
         "**Gravíssima**, **20x** + suspensão por **12 meses**; **organizadores: 60x**; remoção"),
        ("**Art. 210**: transpor, sem autorização, **bloqueio viário policial**", "**Gravíssima** + suspensão; remoção e recolhimento"),
    ]),

    h2("4. Circulação e ultrapassagem"),
    tb(["Infração", "Natureza"], [0.72, 0.28], [
        ("Contramão em via de **duplo sentido** (fora da ultrapassagem) (art. 186, I)", "**Grave**"),
        ("Contramão em via de **sentido único** sinalizado (art. 186, II)", "**Gravíssima**"),
        ("Não dar passagem a **veículo de emergência** em serviço de urgência (art. 189)", "**Gravíssima**"),
        ("**Seguir** veículo de emergência em serviço de urgência (art. 190)", "**Grave**"),
        ("Não guardar **distância de segurança** lateral e frontal (art. 192)", "**Grave**"),
        ("Transitar em **calçada, ciclovia, acostamento**, canteiro, gramado (art. 193)", "**Gravíssima**, **3x**"),
        ("Desobedecer às **ordens do agente** (art. 195)", "**Grave**"),
        ("Não **sinalizar** manobra com seta ou gesto (art. 196)", "**Grave**"),
        ("Ultrapassar **pela direita** (art. 199)", "**Média**"),
        ("Ultrapassar pela direita **coletivo ou escolar parado** no embarque (art. 200)", "**Gravíssima**"),
        ("Ultrapassar **pelo acostamento** ou em **interseções e passagens de nível** (art. 202)", "**Gravíssima**, **5x**"),
        ("Ultrapassar **pela contramão** em curva ou aclive sem visibilidade, faixa de pedestres, **ponte, viaduto, túnel**, fila parada ou "
         "sobre **linha amarela contínua** (art. 203)", "**Gravíssima**, **5x**; reincidência: dobro"),
        ("**Retorno** em local proibido, curva, ponte, sobre calçada ou canteiro (art. 206)", "**Gravíssima**"),
        ("Avançar **sinal vermelho** ou **parada obrigatória** (art. 208)", "**Gravíssima**"),
        ("Transpor **bloqueio viário** comum, fugir da **pesagem** ou do **pedágio** (art. 209)", "**Grave**"),
        ("Ultrapassar **veículos em fila** parados por sinal, cancela ou bloqueio (art. 211)", "**Grave**"),
        ("Não parar antes de transpor **linha férrea** (art. 212)", "**Gravíssima**"),
        ("Não parar diante de **passeata** (art. 213, I) / de **cortejo** de veículos (art. 213, II)", "**Gravíssima** / **Grave**"),
    ]),

    h2("5. Velocidade, luzes e direção"),
    tb(["Infração", "Natureza"], [0.66, 0.34], [
        ("Velocidade **até 20%** acima da máxima (art. 218, I)", "**Média**"),
        ("Velocidade **mais de 20% até 50%** acima (art. 218, II)", "**Grave**"),
        ("Velocidade **mais de 50%** acima (art. 218, III)", "**Gravíssima**, **3x** + **suspensão**"),
        ("Velocidade **inferior à metade** da máxima, obstruindo, fora da faixa da direita (art. 219)", "**Média**"),
        ("Não reduzir perto de **escolas, hospitais**, embarque ou intensa movimentação de pedestres (art. 220, XIV)", "**Gravíssima**"),
        ("**Luz alta** em via com iluminação pública (art. 224)", "**Leve**"),
        ("**Buzina** fora do toque breve, prolongada ou **entre 22h e 6h** (art. 227)", "**Leve**"),
        ("**Som** em volume ou frequência não autorizados (art. 228)", "**Grave**"),
        ("Não manter **luz baixa** acesa quando obrigatória (art. 250, I)", "**Média**"),
        ("Dirigir com **uma das mãos**, com **fones** ou usando **celular** (art. 252, V e VI)", "**Média**"),
        ("Dirigir **segurando ou manuseando celular** (art. 252, parágrafo único)", "**Gravíssima**"),
        ("Deixar de usar o **cinto** (condutor ou passageiro) (art. 167)", "**Grave**; retenção até a colocação"),
        ("Transportar **criança** sem as normas de segurança (art. 168)", "**Gravíssima**; retenção"),
        ("Dirigir **sem atenção** ou sem os cuidados indispensáveis (art. 169)", "**Leve**"),
    ]),
    trap("Pegadinha: velocidade",
         "A **suspensão** por velocidade só existe acima de **50%**. E os percentuais se calculam sobre a **máxima da via**: numa via de "
         "80 km/h, flagrar a **100 km/h** é exatamente **25%** acima, infração **grave**."),

    h2("6. Estacionamento, carga, documentos e motocicletas"),
    tb(["Infração", "Natureza"], [0.66, 0.34], [
        ("**Estacionar** na pista de rolamento de **rodovias**, estradas, vias de trânsito rápido e vias com acostamento (art. 181, V)",
         "**Gravíssima**; remoção"),
        ("Estacionar **no acostamento**, salvo força maior (art. 181, VII)", "**Leve**; remoção"),
        ("Estacionar em **vaga de idoso ou pessoa com deficiência** sem credencial (art. 181, XX)", "**Gravíssima**; remoção"),
        ("**Parar** na pista de rolamento de rodovias e vias com acostamento (art. 182, V)", "**Grave**"),
        ("Parar sobre a **faixa de pedestres** na mudança do sinal (art. 183)", "**Média**"),
        ("Fazer **reparo** na pista de **rodovia** ou via de trânsito rápido, salvo impedimento absoluto (art. 179, I)", "**Grave**; remoção"),
        ("Veículo **imobilizado por falta de combustível** (art. 180)", "**Média**; remoção"),
        ("**Derramar, lançar ou arrastar** carga, combustível ou objeto na via (art. 231, II)", "**Gravíssima**; retenção"),
        ("Transitar com **excesso de peso** (art. 231, V)", "**Média**, multa acrescida por faixa de excesso; retenção para **transbordo**"),
        ("Conduzir **pessoas, animais ou carga** nas partes externas, sem autorização (art. 235)", "**Grave**; retenção para transbordo"),
        ("**Recusar-se a entregar** documentos ao agente, mediante recibo (art. 238)", "**Gravíssima**; remoção"),
        ("**Retirar** do local veículo **retido**, sem permissão (art. 239)", "**Gravíssima**; remoção"),
        ("Moto **sem capacete** (condutor ou passageiro), fazendo **malabarismo** ou com **criança menor de 10 anos** (art. 244)",
         "**Gravíssima** + **suspensão**"),
        ("**Bloquear** a via com o veículo (art. 253)", "**Gravíssima**; remoção"),
    ]),

    h2("7. Como o Cebraspe cobra"),
    bl("**Álcool e recusa**: gravíssima 10x + suspensão de 12 meses; dobro na reincidência.",
       "**Racha, exibição, manobra perigosa, forçar passagem**: 10x + suspensão.",
       "**Ultrapassagem proibida pela contramão** e pelo **acostamento**: 5x. **Calçada e acostamento** (transitar): 3x.",
       "**Velocidade**: 20% média, 50% grave, acima gravíssima 3x + suspensão.",
       "**Celular na mão**: gravíssima; **fone** ou **uma mão**: média.",
       "**Bloqueio deliberado da via**: 20x; organizador 60x."),
]

QUIZ = quiz([
    ("C", "Dirigir sob a influência de álcool é infração gravíssima, com multa multiplicada por dez e suspensão do direito de dirigir por doze "
     "meses.", "Art. 165."),
    ("E", "A recusa ao teste do etilômetro, por não comprovar a ingestão de álcool, é punida apenas com multa de natureza grave.",
     "Tem as mesmas penalidades do art. 165 (art. 165-A)."),
    ("C", "Disputar corrida na via é infração gravíssima, com multa multiplicada por dez e suspensão do direito de dirigir.", "Art. 173."),
    ("E", "Transitar a velocidade superior à máxima permitida em mais de 20% até 50% é infração gravíssima, com suspensão do direito de dirigir.",
     "É grave; a suspensão é só acima de 50% (art. 218)."),
    ("C", "Dirigir segurando ou manuseando telefone celular é infração gravíssima.", "Art. 252, parágrafo único."),
    ("E", "Dirigir utilizando fones nos ouvidos conectados a aparelhagem sonora é infração gravíssima.", "É média (art. 252, VI)."),
    ("C", "Deixar de dar passagem a ambulância em serviço de urgência, devidamente identificada, é infração gravíssima.", "Art. 189."),
    ("E", "Avançar o sinal vermelho do semáforo é infração grave.", "É gravíssima (art. 208)."),
    ("C", "A multa da infração gravíssima é de R$ 293,47 e gera sete pontos no prontuário do condutor.", "Arts. 258 e 259."),
    ("E", "As resoluções do CONTRAN podem criar novas penalidades para condutas não previstas no CTB.",
     "Penalidades só as previstas no Código (art. 161; ADI 2.998)."),
    ("C", "Um condutor ultrapassa um caminhão pelo acostamento de uma rodovia federal. Ele comete infração gravíssima, com multa "
     "multiplicada por cinco.", "Art. 202, I."),
    ("E", "Em rodovia cuja velocidade máxima é 80 km/h, um veículo é flagrado a 125 km/h. A infração é grave, pois o excesso não chega a 60%.",
     "125 km/h é 56,25% acima: gravíssima, 3x + suspensão (art. 218, III)."),
    ("C", "Um condutor, envolvido em sinistro com vítima, deixa o local sem prestar socorro, podendo fazê-lo. Ele comete infração gravíssima, "
     "com multa multiplicada por cinco e suspensão do direito de dirigir.", "Art. 176, I."),
    ("E", "O pré-teste realizado com etilômetro passivo, se indicar presença de álcool, já caracteriza a infração do art. 165.",
     "O pré-teste é apenas indicativo (Res. CONTRAN 1.031/2026)."),
    ("C", "Caminhoneiros que estacionam seus veículos atravessados na rodovia para bloquear deliberadamente a circulação, sem autorização, "
     "sujeitam-se a multa multiplicada por vinte e suspensão por doze meses; os organizadores, a multa multiplicada por sessenta.",
     "Art. 253-A."),
    ("E", "O condutor que estaciona no acostamento de rodovia, sem motivo de força maior, comete infração gravíssima.",
     "Estacionar no acostamento é leve (art. 181, VII); gravíssima é estacionar na pista de rolamento (art. 181, V)."),
    ("C", "Ultrapassar pela contramão veículo parado em fila junto a uma cancela é infração gravíssima, com multa multiplicada por cinco.",
     "Art. 203, IV."),
    ("E", "O motorista de ônibus de linha interestadual recebe os pontos da infração cometida por passageiro que viaja sem cinto de segurança.",
     "Exceção do art. 259, § 4º."),
    ("C", "Retirar do local, sem permissão, veículo legalmente retido para regularização é infração gravíssima, com remoção do veículo.",
     "Art. 239."),
    ("E", "Conduzir motocicleta transportando passageiro sem capacete é infração média, sem suspensão do direito de dirigir.",
     "Gravíssima com suspensão (art. 244, II)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 161 a 255, 258, 259, 276 e 277, com as Leis 13.281/2016, 14.071/2020 e 14.599/2023.",
    "Resolução CONTRAN 1.031/2026 (fiscalização de álcool e substâncias psicoativas); STF, ADI 2.998.",
    SRC_A,
]
