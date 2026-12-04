# -- coding: utf-8 --
"""Legislação de Trânsito · Sinalização de trânsito — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-04"

MATERIAL = material(
    "tran-sinalizacao-02", "TRAN", TOPIC, "aprofundado",
    "Sinalização de trânsito", "Legislação de Trânsito · CTB",
    "transito_sinalizacao_aprofundado", "Transito_Sinalizacao_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 80 a 95 e Anexo II",
    ["Sinalização", "de trânsito"],
    ["Regras gerais, classificação dos sinais, ordem de prevalência, placas,",
     "marcas viárias, semáforos, gestos e apitos, com 20 questões no estilo Cebraspe."],
    [("01", "Regras gerais", "arts. 80 a 86-A: visibilidade, publicidade, faixas"),
     ("02", "Classificação e prevalência", "arts. 87 a 90"),
     ("03", "Obras, eventos e obstáculos", "arts. 88, 93, 94 e 95"),
     ("04", "Sinalização vertical", "regulamentação, advertência e indicação"),
     ("05", "Horizontal, luminosa, gestos e sons", "cores, semáforos, agente e apito"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sinalização de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 80 a 95 e Anexo II (Res. CONTRAN 973/2022, que substituiu a 160/2004).", 90)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra três coisas: a **ordem de prevalência** do art. 89 (agente > semáforo > placa > norma geral), a regra de que "
         "**sinalização insuficiente ou incorreta não gera sanção** (art. 90) e os **detalhes do Anexo II** (formas e cores das placas, cores "
         "das marcas viárias, gestos do agente e silvos de apito). Memorize as exceções de forma: **R-1** (octógono) e **R-2** (triângulo)."),

    h2("1. Regras gerais (arts. 80 a 86-A)"),
    bl("**Art. 80**: sempre que necessário, será colocada ao longo da via a sinalização prevista no CTB e na legislação complementar, "
       "**vedada a utilização de qualquer outra**. Ela deve ser **perfeitamente visível e legível de dia e de noite**, em distância compatível "
       "com a segurança (§ 1º).",
       "**§ 2º**: o CONTRAN pode autorizar, **em caráter experimental** e por período prefixado, sinalização e equipamentos não previstos.",
       "**§ 3º**: nas **vias internas de condomínios** e nos estacionamentos de estabelecimentos privados de uso coletivo, a sinalização é "
       "responsabilidade do **proprietário**.",
       "**Art. 81**: é proibido colocar nas vias e nos imóveis **luzes, publicidade, inscrições, vegetação e mobiliário** que possam gerar "
       "confusão ou interferir na visibilidade da sinalização.",
       "**Art. 82**: é proibido afixar **sobre a sinalização** ou seus suportes, ou junto a eles, publicidade, inscrições ou símbolos **não "
       "relacionados** com a mensagem.",
       "**Art. 83**: a publicidade **ao longo das vias** depende de **prévia aprovação** do órgão com circunscrição sobre a via.",
       "**Art. 84**: o órgão pode **retirar ou determinar a retirada imediata** de qualquer elemento que prejudique a visibilidade da "
       "sinalização, **com ônus para quem o colocou**.",
       "**Art. 85**: os locais de travessia de pedestres serão sinalizados com **faixas pintadas ou demarcadas** no leito da via.",
       "**Art. 86**: postos de combustível, oficinas, estacionamentos e garagens de uso coletivo devem ter **entradas e saídas identificadas**.",
       "**Art. 86-A**: as vagas reservadas (idosos, pessoas com deficiência) são sinalizadas com placas de **destinação** e de **informação "
       "sobre a infração** por estacionamento indevido."),

    h2("2. Classificação e prevalência (arts. 87 a 90)"),
    tb(["Art. 87", "Sinais de trânsito"], [0.1, 0.9], [
        ("**I**", "**Verticais** (placas)"),
        ("**II**", "**Horizontais** (marcas viárias no pavimento)"),
        ("**III**", "**Dispositivos de sinalização auxiliar** (tachas, tachões, balizadores, cones, cavaletes, gradis, barreiras)"),
        ("**IV**", "**Luminosos** (semáforos)"),
        ("**V**", "**Sonoros** (silvos de apito)"),
        ("**VI**", "**Gestos** do agente de trânsito e do condutor"),
    ]),
    key("Art. 89: ordem de prevalência",
        "**I** — as ordens do **agente de trânsito** prevalecem sobre as normas de circulação e outros sinais; **II** — as indicações do "
        "**semáforo** prevalecem sobre os **demais sinais**; **III** — as indicações dos **sinais** prevalecem sobre as **demais normas** de "
        "trânsito."),
    key("Art. 90",
        "**Não serão aplicadas as sanções** do CTB por inobservância à sinalização quando esta for **insuficiente ou incorreta**. O órgão com "
        "circunscrição sobre a via **responde** por sua falta, insuficiência ou incorreta colocação (§ 1º). O CONTRAN edita normas sobre "
        "interpretação, colocação e uso da sinalização (§ 2º)."),
    trap("Pegadinha: prevalência",
         "O agente **não** se sobrepõe a tudo de forma ilimitada no texto: ele prevalece sobre as **normas de circulação e outros sinais**. A "
         "placa prevalece sobre a **norma geral** (ex.: placa de 80 km/h numa rodovia de pista simples vale mais que os 100 km/h do art. 61)."),

    h2("3. Obras, eventos e obstáculos"),
    bl("**Art. 88**: nenhuma via pavimentada será **entregue** após a construção, ou **reaberta** após obras, enquanto não estiver devidamente "
       "**sinalizada vertical e horizontalmente**. Vias em obras recebem sinalização **específica**.",
       "**Art. 93**: projeto de edificação que possa se transformar em **polo atrativo de trânsito** só é aprovado com **prévia anuência** do órgão "
       "com circunscrição sobre a via e com **área de estacionamento** e vias de acesso.",
       "**Art. 94**: obstáculo à circulação, no leito da via ou na calçada, que não possa ser retirado, deve ser **imediatamente sinalizado**. "
       "É **proibido** usar **ondulações transversais e sonorizadores** como redutores de velocidade, **salvo** casos especiais definidos pelo "
       "órgão competente, nos padrões do CONTRAN.",
       "**Art. 95**: nenhuma **obra ou evento** que possa perturbar a circulação será iniciado **sem permissão prévia** do órgão com "
       "circunscrição sobre a via. A obrigação de **sinalizar** é do **responsável pela obra ou evento** (§ 1º).",
       "**Art. 95, § 2º**: salvo emergência, a autoridade avisa a comunidade, pelos meios de comunicação, com **48 horas de antecedência**, de "
       "qualquer **interdição** da via, indicando caminhos alternativos.",
       "**Art. 95, § 4º**: o **servidor público** responsável pela inobservância desses artigos sofre **multa diária** de **50% do dia de "
       "vencimento** enquanto durar a irregularidade."),

    h2("4. Sinalização vertical (Anexo II)"),
    tb(["Tipo", "Forma e cores", "Função"], [0.2, 0.42, 0.38], [
        ("**Regulamentação**", "**Circular**, fundo **branco**, orla **vermelha**, símbolo preto. Exceções: **R-1 Parada obrigatória** "
         "(**octógono** vermelho, letras brancas) e **R-2 Dê a preferência** (**triângulo** com vértice para baixo, orla vermelha)",
         "Informa **obrigações, limitações, proibições ou restrições**; o desrespeito é **infração**"),
        ("**Advertência**", "**Quadrada com diagonal vertical** (losango), fundo **amarelo**, orla e símbolo **pretos**. Exceções: **cruz de Santo "
         "André** (passagem de nível) e placas de **obras** (fundo laranja)", "Alerta para **condições potencialmente perigosas** e pede "
         "redução de velocidade ou atenção"),
        ("**Indicação**", "**Retangular**, cores conforme a função: identificação e orientação (verde ou azul), **serviços auxiliares** (azul), "
         "**atrativos turísticos** (marrom), educativas (branco)", "Identifica vias, destinos e locais de interesse e **orienta** os usuários"),
    ]),
    nt("R-1 e R-2 têm formas exclusivas para serem reconhecidas **mesmo de costas** ou cobertas de neve/sujeira. Placas de regulamentação podem "
       "receber **informações complementares** (horário, tipo de veículo) em placa retangular adicional."),

    h2("5. Horizontal, luminosa, gestos e sons"),
    tb(["Cor da marca viária", "Uso principal"], [0.22, 0.78], [
        ("**Amarela**", "Separa **fluxos opostos**, regulamenta **ultrapassagem**, delimita locais **proibidos** para estacionamento ou parada e "
         "marca obstáculos"),
        ("**Branca**", "Separa **fluxos de mesmo sentido**, delimita pistas e **faixas de pedestres**, linhas de retenção, setas, símbolos, "
         "legendas e **vagas** de estacionamento"),
        ("**Vermelha**", "**Ciclovias e ciclofaixas** e o símbolo (cruz) de locais de saúde"),
        ("**Azul**", "Vagas de estacionamento e de embarque e desembarque de **pessoas com deficiência**"),
        ("**Preta**", "**Contraste** em pavimentos de cor clara"),
    ]),
    bl("**Linha amarela contínua**: proíbe a ultrapassagem e o deslocamento lateral; **seccionada**: permite; **dupla** (contínua + "
       "seccionada): vale para cada sentido a linha **do seu lado**.",
       "Ultrapassar pela contramão sobre **linha dupla contínua ou simples contínua amarela** é infração **gravíssima**, multa **cinco vezes** "
       "(art. 203, V)."),
    tb(["Sinal", "Significado"], [0.34, 0.66], [
        ("Semáforo **vermelho**", "**Parar** o veículo"),
        ("Semáforo **amarelo**", "**Parar**, salvo se isso resultar em situação de **perigo** para os veículos que vêm atrás"),
        ("Semáforo **verde**", "**Prosseguir**, com cuidado"),
        ("**Amarelo intermitente**", "**Atenção**: o cruzamento funciona com as regras gerais de preferência"),
        ("Pedestre: **vermelho intermitente**", "**Não iniciar** a travessia; quem já está na faixa conclui"),
        ("Agente: **braço levantado verticalmente**, palma para frente", "**Parada** de todos os veículos (na interseção, os que já estão nela "
         "não são obrigados a parar)"),
        ("Agente: **braços estendidos horizontalmente**", "Parada dos veículos que vêm de direções que **cortam** a linha dos braços"),
        ("Agente: braço estendido com **vaivém vertical**", "**Diminuir** a velocidade"),
        ("Apito: **um silvo breve**", "**Siga**"),
        ("Apito: **dois silvos breves**", "**Pare**"),
        ("Apito: **um silvo longo**", "**Diminua a marcha**"),
        ("Condutor: braço esquerdo **estendido horizontalmente**", "Vai dobrar **à esquerda**"),
        ("Condutor: braço esquerdo com **antebraço para cima**", "Vai dobrar **à direita**"),
        ("Condutor: braço esquerdo **para baixo, em vaivém**", "Vai **diminuir a marcha ou parar**"),
    ]),
    bl("**Infrações típicas**: avançar o **sinal vermelho** ou a **parada obrigatória** (gravíssima, art. 208); **desobedecer** às ordens do "
       "agente (grave, art. 195); deixar de sinalizar **obstáculo** na via (gravíssima, art. 246); usar a via para **depósito** de materiais "
       "sem autorização (grave, art. 245)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Prevalência**: agente > semáforo > sinais > normas gerais.",
       "**Sinalização insuficiente ou incorreta**: não se aplica a sanção, e o órgão responde.",
       "**Interdição** da via: aviso com **48 horas**; sinalizar obra é dever do **responsável pela obra**.",
       "**Lombada**: em regra **proibida**, salvo casos especiais nos padrões do CONTRAN.",
       "**Placas**: regulamentação circular (exceto R-1 e R-2); advertência losango amarelo; indicação retangular.",
       "**Cores**: amarela separa sentidos opostos; branca, mesmo sentido; azul, pessoa com deficiência."),
]

QUIZ = quiz([
    ("C", "As ordens do agente de trânsito prevalecem sobre as normas de circulação e outros sinais.", "Art. 89, I."),
    ("E", "As indicações dos sinais de trânsito prevalecem sobre as do semáforo.", "O semáforo prevalece sobre os demais sinais (art. 89, II)."),
    ("C", "Não se aplicam as sanções do CTB por inobservância à sinalização quando esta for insuficiente ou incorreta.", "Art. 90."),
    ("E", "Os sinais de trânsito classificam-se apenas em verticais, horizontais e luminosos.",
     "Há também dispositivos auxiliares, sinais sonoros e gestos (art. 87)."),
    ("C", "A placa R-1, de parada obrigatória, tem forma octogonal, e a placa R-2, de dê a preferência, forma triangular.", "Anexo II."),
    ("E", "As placas de advertência têm, em regra, forma circular, fundo branco e orla vermelha.",
     "Essas são as de regulamentação; as de advertência são losangos amarelos."),
    ("C", "Na sinalização horizontal, a cor amarela é usada para separar fluxos de sentidos opostos.", "Anexo II."),
    ("E", "Dois silvos breves de apito, emitidos pelo agente de trânsito, significam ordem para seguir.", "Significam pare; um silvo breve é siga."),
    ("C", "Salvo em casos de emergência, a interdição de uma via deve ser comunicada à comunidade com 48 horas de antecedência.", "Art. 95, § 2º."),
    ("E", "As ondulações transversais podem ser livremente utilizadas pelos órgãos de trânsito como redutores de velocidade.",
     "São proibidas, salvo casos especiais nos padrões do CONTRAN (art. 94, parágrafo único)."),
    ("C", "Em uma rodovia de pista simples, sem placas, há uma linha amarela contínua no eixo. O condutor que a transpõe para ultrapassar pela "
     "contramão comete infração gravíssima.", "Art. 203, V: multa cinco vezes."),
    ("E", "Um semáforo está verde para um condutor, mas o agente de trânsito, no cruzamento, faz o gesto de braço levantado verticalmente com a "
     "palma para frente. Como o semáforo prevalece sobre os demais sinais, o condutor pode prosseguir.",
     "As ordens do agente prevalecem (art. 89, I)."),
    ("C", "Uma empresa constrói um shopping center de grande porte. O projeto só pode ser aprovado com prévia anuência do órgão de trânsito com "
     "circunscrição sobre a via e com previsão de área de estacionamento.", "Art. 93: polo atrativo de trânsito."),
    ("E", "Uma concessionária de energia executa obra emergencial na pista; a obrigação de sinalizar o local recai exclusivamente sobre o órgão "
     "de trânsito com circunscrição sobre a via.", "A obrigação de sinalizar é do responsável pela obra (art. 95, § 1º)."),
    ("C", "Um condutor estende horizontalmente o braço esquerdo para fora do veículo. Pelo Anexo II, ele indica que vai dobrar à esquerda.",
     "Gestos de condutores."),
    ("E", "A placa de regulamentação de velocidade máxima de 60 km/h, instalada em rodovia de pista dupla, não prevalece sobre o limite de "
     "110 km/h previsto no CTB para automóveis.", "Os sinais prevalecem sobre as demais normas (art. 89, III; art. 61, § 2º)."),
    ("C", "O órgão de trânsito pode determinar a retirada imediata de painel publicitário que prejudique a visibilidade da sinalização, com "
     "ônus para quem o colocou.", "Art. 84."),
    ("E", "Em um condomínio residencial, a instalação da sinalização das vias internas cabe ao órgão executivo de trânsito do Município.",
     "Cabe ao proprietário (art. 80, § 3º)."),
    ("C", "O semáforo de pedestres em vermelho intermitente indica que o pedestre não deve iniciar a travessia.", "Anexo II."),
    ("E", "A rodovia recapeada pode ser reaberta ao trânsito antes da pintura das faixas, desde que haja sinalização vertical.",
     "Só com sinalização vertical e horizontal adequadas (art. 88)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 80 a 95, 195, 203, 208, 245 e 246, e Anexo II (Res. CONTRAN 973/2022).",
    SRC_A,
]
