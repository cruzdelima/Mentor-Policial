# -- coding: utf-8 --
"""Legislação de Trânsito · Normas gerais de circulação e conduta — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-02"

MATERIAL = material(
    "tran-circulacao-02", "TRAN", TOPIC, "aprofundado",
    "Normas gerais de circulação e conduta", "Legislação de Trânsito · CTB",
    "transito_circulacao_aprofundado", "Transito_Circulacao_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 26 a 67-E",
    ["Normas gerais de", "circulação e conduta"],
    ["Preferências, ultrapassagem, conversões, luzes, velocidades, cinto, crianças",
     "e tempo de direção, com 20 questões no estilo Cebraspe."],
    [("01", "Deveres gerais e preferência", "arts. 26 a 29 e veículos de emergência"),
     ("02", "Ultrapassagem e manobras", "arts. 29 a 39"),
     ("03", "Luzes, buzina, parada e estacionamento", "arts. 40 a 51"),
     ("04", "Motos, ciclomotores e animais", "arts. 52 a 57"),
     ("05", "Vias e velocidades", "arts. 60 a 62"),
     ("06", "Segurança e motorista profissional", "arts. 64, 65 e 67-A a 67-E")],
    "Tópico do edital: Normas gerais de circulação e conduta — Legislação de Trânsito",
    "Base: CTB, arts. 26 a 67-E (Leis 13.103/2015, 14.071/2020 e 14.599/2023).", 120)

THEORY = [
    exam("Como estudar este material",
         "É o capítulo **mais longo** e um dos mais cobrados. O Cebraspe monta situações (“um condutor, ao chegar a um cruzamento sem "
         "sinalização...”) e cobra **números**: velocidades do art. 61, metade da máxima, 10 anos e 1,45 m, 5h30 de direção. Decore as "
         "**três regras de preferência** e a **ordem de responsabilidade** do § 2º do art. 29."),

    h2("1. Deveres gerais e preferência (arts. 26 a 29)"),
    bl("**Art. 26**: os usuários devem abster-se de todo ato que constitua **perigo ou obstáculo** ao trânsito, ou que possa causar danos a "
       "pessoas, bens públicos ou privados; e de obstruir o trânsito atirando, depositando ou abandonando objetos ou substâncias na via.",
       "**Art. 27**: antes de pôr o veículo em circulação, o condutor verifica a existência e as **boas condições dos equipamentos** "
       "obrigatórios e a existência de **combustível** suficiente para chegar ao destino.",
       "**Art. 28**: o condutor deverá, a todo momento, ter **domínio de seu veículo**, dirigindo com atenção e os cuidados indispensáveis."),
    tb(["Art. 29", "Regra"], [0.14, 0.86], [
        ("**I**", "Circulação pelo **lado direito** da via, admitidas as exceções sinalizadas"),
        ("**II**", "Guardar **distância de segurança lateral e frontal**, considerando velocidade, condições do local, da circulação, do veículo e "
         "climáticas"),
        ("**III**", "Cruzamento **sem sinalização**: tem preferência **a)** quem circula por **rodovia**; **b)** em **rotatória**, quem estiver "
         "circulando por ela; **c)** nos demais casos, quem vier **pela direita** do condutor"),
        ("**IV**", "Várias faixas no mesmo sentido: as da **direita** para veículos **mais lentos e de maior porte**; as da **esquerda** para "
         "**ultrapassagem** e veículos de maior velocidade"),
        ("**V**", "Trânsito sobre **passeios, calçadas e acostamentos** só para **entrar ou sair** de imóveis ou áreas de estacionamento"),
        ("**VI**", "Veículos precedidos de **batedores** têm **prioridade** de passagem, respeitadas as demais normas"),
        ("**VII**", "Socorro de incêndio e salvamento, **polícia**, fiscalização e operação de trânsito e **ambulâncias**: prioridade, **livre "
         "circulação, estacionamento e parada**, quando em serviço de urgência e identificados por **alarme sonoro e luz vermelha "
         "intermitente**"),
        ("**VIII**", "Prestadores de **serviço de utilidade pública**: luz **amarelo-âmbar** intermitente; livre **parada e estacionamento** no "
         "local do serviço"),
    ]),
    bl("Com o alarme e a luz acionados, os demais condutores deixam livre a **faixa da esquerda**, indo para a **direita** e parando, se "
       "necessário; os pedestres aguardam no passeio.",
       "O alarme sonoro e a luz vermelha intermitente **só** podem ser usados na **efetiva prestação de serviço de urgência**; a prioridade se "
       "exerce com **velocidade reduzida** e os devidos cuidados."),
    key("Art. 29, § 2º: quem responde por quem",
        "Respeitadas as normas de circulação, os veículos de **maior porte** são sempre responsáveis pela segurança dos **menores**; os "
        "**motorizados**, pelos **não motorizados**; e, **juntos**, pela incolumidade dos **pedestres**."),
    trap("Pegadinha: preferência no cruzamento",
         "Sem sinalização, a regra “**quem vem pela direita**” é **residual**: antes dela vêm a **rodovia** e a **rotatória**. O item que diz "
         "que, na rotatória, a preferência é de quem vai **entrar** nela está **errado**."),

    h2("2. Ultrapassagem e manobras (arts. 29 a 39)"),
    bl("A ultrapassagem é feita **pela esquerda**, obedecida a sinalização, **exceto** quando o veículo da frente indicar que vai **entrar à "
       "esquerda** (art. 29, IX).",
       "Antes de ultrapassar, o condutor certifica-se de que **ninguém o está ultrapassando**, de que quem está à frente **não indicou** "
       "manobra para ultrapassar e de que a **faixa está livre** numa extensão suficiente (art. 29, X).",
       "Ao ultrapassar, **indica com antecedência**, afasta-se do usuário ultrapassado de forma a deixar **livre distância lateral** e retoma a "
       "faixa de origem **após sinalizar**, sem perigo (art. 29, XI).",
       "**Art. 30**: quem vai ser ultrapassado, se estiver na faixa **da esquerda**, desloca-se para a da direita **sem acelerar**; nas demais "
       "faixas, **não acelera**.",
       "**Art. 31**: ao ultrapassar **transporte coletivo parado** para embarque ou desembarque, **reduz a velocidade** e dá preferência aos "
       "pedestres.",
       "**Art. 32**: nas vias de **duplo sentido de direção e pista única**, **não** se ultrapassa nos **trechos em curva e em aclive sem "
       "visibilidade** suficiente, nas **passagens de nível**, nas **pontes e viadutos** e nas **travessias de pedestres**, **exceto** quando "
       "houver sinalização permitindo.",
       "**Art. 33**: nas **interseções** e suas proximidades, o condutor **não** poderá efetuar ultrapassagem."),
    tb(["Manobra", "Regra"], [0.26, 0.74], [
        ("**Deslocamento lateral (art. 35)**", "Indicar com antecedência, por **luz indicadora de direção** ou **gesto convencional de braço**"),
        ("**Sair de lote lindeiro (art. 36)**", "Dar **preferência** aos veículos e pedestres que já transitam pela via"),
        ("**Conversão à esquerda e retorno em via com acostamento (art. 37)**", "Aguardar **no acostamento, à direita**, para cruzar a pista com "
         "segurança"),
        ("**Conversão à direita (art. 38, I)**", "Aproximar-se o máximo possível do **bordo direito** e fazer a manobra no menor espaço"),
        ("**Conversão à esquerda (art. 38, II)**", "Aproximar-se do **eixo ou linha divisória** (mão dupla) ou do **bordo esquerdo** (mão única)"),
        ("**Durante a conversão (parágrafo único)**", "Ceder passagem aos **pedestres e ciclistas** e aos veículos que transitem em sentido "
         "contrário pela pista de onde vai sair"),
        ("**Retorno em via urbana (art. 39)**", "Somente nos locais **permitidos** pela sinalização"),
    ]),

    h2("3. Luzes, buzina, parada e estacionamento (arts. 40 a 51)"),
    tb(["Art. 40", "Uso das luzes (redação da Lei 14.071/2020)"], [0.14, 0.86], [
        ("**I**", "**Luz baixa** acesa **à noite** e, **de dia**, nos **túneis** e sob **chuva, neblina ou cerração**"),
        ("**II**", "Troca **intermitente** entre baixa e alta, por curto período: indicar intenção de **ultrapassar** ou a existência de **risco**"),
        ("**III**", "**Luz alta** em vias **não iluminadas**, exceto ao **cruzar** com outro veículo ou ao **segui-lo**"),
        ("**IV**", "**Luzes de posição** acesas, à noite, quando parado para **embarque, desembarque, carga ou descarga**"),
        ("**V**", "**Pisca-alerta**: em **imobilizações** ou situações de **emergência**, ou quando a regulamentação da via determinar"),
        ("**§ 2º**", "Veículo **sem luz de rodagem diurna (DRL)**: faróis acesos **também de dia** nas **rodovias de pista simples** situadas "
         "**fora do perímetro urbano**"),
        ("**Parágrafo único**", "**Ciclomotores e motocicletas** e veículos de transporte coletivo em faixa própria: farol de **luz baixa de dia e "
         "à noite**"),
    ]),
    bl("**Buzina (art. 41)**: só em **toque breve**, para fazer **advertências** necessárias a evitar sinistros e, **fora das áreas urbanas**, "
       "para avisar outro condutor de que vai ultrapassá-lo. Buzinar entre **22h e 6h** é infração (art. 227).",
       "**Art. 42**: nenhum condutor deverá **frear bruscamente**, salvo por razões de segurança.",
       "**Art. 44**: ao aproximar-se de cruzamento, o condutor demonstra **prudência especial**, transitando em velocidade moderada para "
       "**deter-se** diante de pedestre ou de veículo com preferência.",
       "**Art. 45**: mesmo com o sinal verde, **não** entra na interseção se houver possibilidade de ficar **parado** sobre ela, obstruindo o "
       "trânsito transversal.",
       "**Art. 46**: na **imobilização temporária** de emergência, providenciar a **sinalização de advertência** (triângulo e pisca-alerta).",
       "**Art. 47**: a **parada** só pelo tempo indispensável para **embarque ou desembarque**, sem interromper o fluxo nem prejudicar a "
       "circulação.",
       "**Art. 48**: parada e estacionamento **paralelamente ao bordo** da pista, junto à guia da calçada; nas vias **com acostamento**, a "
       "operação é feita **no acostamento**.",
       "**Art. 49**: o condutor e os passageiros só abrem a porta, a deixam aberta ou descem **após certificar-se** de que não há perigo; o "
       "**embarque e o desembarque** ocorrem sempre **do lado da calçada**, exceto para o condutor."),
    trap("Pegadinha: luz baixa de dia",
         "Desde a **Lei 14.071/2020**, a regra de farol aceso de dia **não** vale para **todas** as rodovias: vale para **pista simples**, **fora "
         "do perímetro urbano**, e só para veículos **sem DRL**. Motocicletas e ciclomotores mantêm a luz baixa acesa **sempre**."),

    h2("4. Motos, ciclomotores, tração animal e animais (arts. 52 a 57)"),
    bl("**Art. 52**: veículos de **tração animal** são conduzidos **pela direita** da pista, junto à guia ou ao acostamento, quando não houver "
       "faixa especial.",
       "**Art. 53**: animais isolados ou em grupos só circulam **conduzidos por um guia**; os **rebanhos** são divididos em grupos de tamanho "
       "moderado e separados uns dos outros.",
       "**Art. 54**: o **condutor** de motocicleta, motoneta e ciclomotor usa **capacete** com viseira ou óculos protetores, segura o guidom "
       "**com as duas mãos** e usa vestuário de proteção conforme o CONTRAN.",
       "**Art. 55**: o **passageiro** usa capacete, viaja em **carro lateral** ou **assento suplementar atrás** do condutor e usa vestuário de "
       "proteção.",
       "**Art. 57**: os **ciclomotores** circulam pela **faixa da direita** ou no bordo direito; são **proibidos** nas **vias de trânsito rápido** "
       "e sobre as **calçadas**. Se a faixa da direita for exclusiva de outro tipo de veículo, usam a **adjacente**."),
    nt("O art. 56, que permitia a moto trafegar **entre veículos** (o “corredor”), foi **vetado**; não há proibição expressa no CTB."),

    h2("5. Classificação das vias e velocidades (arts. 60 a 62)"),
    tb(["Via (art. 60)", "Característica", "Máxima sem placa (art. 61)"], [0.2, 0.52, 0.28], [
        ("**Trânsito rápido**", "Acessos especiais, trânsito livre, **sem interseções em nível**, sem acesso direto aos lotes e sem travessia em "
         "nível", "**80 km/h**"),
        ("**Arterial**", "Interseções em nível, em geral **com semáforo**, com acesso aos lotes e às vias secundárias", "**60 km/h**"),
        ("**Coletora**", "**Coleta e distribui** o trânsito que entra ou sai das vias rápidas ou arteriais", "**40 km/h**"),
        ("**Local**", "Interseções **sem semáforo**, só para acesso **local** ou a áreas restritas", "**30 km/h**"),
        ("**Rodovia de pista dupla**", "Via rural pavimentada", "**110 km/h** automóveis, camionetas, caminhonetes e motos; **90 km/h** demais"),
        ("**Rodovia de pista simples**", "Via rural pavimentada", "**100 km/h** automóveis, camionetas, caminhonetes e motos; **90 km/h** demais"),
        ("**Estrada**", "Via rural **não** pavimentada", "**60 km/h**"),
    ]),
    bl("O órgão com circunscrição sobre a via pode **regulamentar**, por sinalização, velocidades **superiores ou inferiores** às do art. 61 "
       "(§ 2º).",
       "**Art. 62**: a velocidade **mínima** não pode ser inferior à **metade** da máxima estabelecida, respeitadas as condições operacionais "
       "do trânsito e da via."),

    h2("6. Cinto, crianças e motorista profissional"),
    bl("**Art. 65**: é obrigatório o uso do **cinto de segurança** para **condutor e passageiros** em **todas as vias** do território nacional, "
       "salvo situações regulamentadas pelo CONTRAN.",
       "**Art. 64** (Lei 14.071/2020): as crianças com **idade inferior a 10 anos** que **não tenham atingido 1,45 m** de altura devem ser "
       "transportadas nos **bancos traseiros**, em **dispositivo de retenção** adequado a idade, peso e altura, salvo exceções do CONTRAN."),
    tb(["Motorista profissional (arts. 67-C e 67-E)", "Regra"], [0.4, 0.6], [
        ("Direção ininterrupta", "**Vedado** dirigir por mais de **5h30** ininterruptas (carga e passageiros)"),
        ("Pausa no transporte de **carga**", "**30 minutos** dentro de cada **6 horas** de direção, podendo ser fracionados, sem ultrapassar 5h30 "
         "contínuas"),
        ("Pausa no transporte de **passageiros**", "**30 minutos** a cada **4 horas** de direção, podendo ser fracionados"),
        ("Descanso diário", "**11 horas** em cada 24 h, fracionáveis, com no mínimo **8 horas ininterruptas** no primeiro período"),
        ("Início da viagem", "Só depois de cumprido **integralmente** o descanso"),
        ("Controle", "O motorista é **responsável** por controlar e registrar o tempo (diário de bordo, papeleta ou meio eletrônico)"),
    ]),
    nt("Lei 14.599/2023: o CONTRAN define as situações **excepcionais** em que o descumprimento do tempo de direção é justificado, como a falta "
       "de pontos de parada ou de vagas para descanso (art. 67-C, § 8º)."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Preferência** sem sinalização: rodovia > rotatória (quem está nela) > quem vem pela direita.",
       "**Responsabilidade**: maior pelo menor, motorizado pelo não motorizado, todos pelo pedestre.",
       "**Ultrapassagem** pela esquerda; proibida em curva, aclive sem visibilidade, ponte, viaduto, passagem de nível, faixa de pedestres e "
       "interseções.",
       "**Luzes**: farol de dia só em rodovia de pista simples fora do perímetro urbano (sem DRL); moto sempre com luz baixa.",
       "**Velocidades**: 80/60/40/30; 110/90; 100/90; 60. **Mínima**: metade.",
       "**Crianças**: menos de 10 anos **e** menos de 1,45 m, no banco traseiro."),
]

QUIZ = quiz([
    ("C", "Em um cruzamento não sinalizado entre uma rodovia e uma estrada, tem preferência de passagem o veículo que circula pela rodovia.",
     "Art. 29, III, a."),
    ("E", "Em uma rotatória sem sinalização, tem preferência o veículo que pretende ingressar nela, por vir pela direita dos que já a percorrem.",
     "A preferência é de quem já circula pela rotatória (art. 29, III, b)."),
    ("C", "Os veículos de maior porte são sempre responsáveis pela segurança dos menores, os motorizados pelos não motorizados e, juntos, pela "
     "incolumidade dos pedestres.", "Art. 29, § 2º."),
    ("E", "A ultrapassagem deve ser feita sempre pela esquerda, sem exceções.",
     "Exceção: quando o veículo da frente indicar que vai entrar à esquerda (art. 29, IX)."),
    ("C", "O condutor que for ultrapassado, estando na faixa da esquerda, deve deslocar-se para a faixa da direita sem acelerar a marcha.",
     "Art. 30, I."),
    ("E", "A velocidade máxima permitida em via arterial urbana sem sinalização regulamentadora é de 80 km/h.",
     "Arterial: 60 km/h; 80 km/h é a via de trânsito rápido."),
    ("C", "A velocidade mínima de uma via não pode ser inferior à metade da velocidade máxima nela estabelecida.", "Art. 62."),
    ("E", "As crianças com menos de dez anos devem ser transportadas no banco traseiro, qualquer que seja sua altura.",
     "A regra vale para menores de 10 anos que não tenham atingido 1,45 m (art. 64)."),
    ("C", "O condutor de motocicleta deve circular com o farol aceso, utilizando luz baixa, durante o dia e a noite.", "Art. 40, parágrafo único."),
    ("E", "O motorista profissional no transporte de cargas pode dirigir por até seis horas ininterruptas, desde que descanse trinta minutos "
     "ao final.", "É vedado dirigir mais de 5h30 ininterruptas (art. 67-C)."),
    ("C", "Um condutor que circula durante o dia em rodovia de pista simples, fora do perímetro urbano, com automóvel não equipado com luz de "
     "rodagem diurna, deve manter os faróis acesos.", "Art. 40, § 2º (Lei 14.071/2020)."),
    ("E", "Um automóvel trafega às 15h, com tempo bom, em rodovia de pista dupla; por estar em rodovia, o condutor deve obrigatoriamente "
     "manter os faróis acesos.", "Depois da Lei 14.071/2020, a regra diurna vale para rodovias de pista simples."),
    ("C", "Em rodovia de pista simples sem sinalização regulamentadora, um ônibus pode trafegar a, no máximo, 90 km/h, e um automóvel, a "
     "100 km/h.", "Art. 61, § 1º, II, b."),
    ("E", "Em rodovia de pista dupla sem sinalização regulamentadora, um caminhão pode trafegar a 110 km/h, por se tratar da velocidade "
     "máxima da via.", "Para os demais veículos, o limite é 90 km/h."),
    ("C", "Em via provida de acostamento, o condutor que pretende fazer conversão à esquerda ou retorno deve aguardar no acostamento, à "
     "direita, para cruzar a pista com segurança.", "Art. 37."),
    ("E", "Uma ambulância que retorna ao hospital sem paciente, sem situação de urgência, pode trafegar com a sirene e a luz vermelha "
     "intermitente acionadas para usufruir da prioridade de passagem.", "Só na efetiva prestação de serviço de urgência (art. 29, VII, c)."),
    ("C", "O veículo prestador de serviço de utilidade pública, quando em atendimento na via, goza de livre parada e estacionamento no local, "
     "devendo usar luz intermitente amarelo-âmbar.", "Art. 29, VIII."),
    ("E", "É permitida a ultrapassagem em pontes e viadutos de via de mão dupla, desde que o condutor sinalize a manobra com antecedência.",
     "É proibida, salvo sinalização permitindo (art. 32)."),
    ("C", "Mesmo com o sinal verde, o condutor não deve entrar em uma interseção se houver a possibilidade de ficar nela imobilizado, "
     "obstruindo o trânsito transversal.", "Art. 45."),
    ("E", "No transporte rodoviário de passageiros, o motorista profissional deve observar intervalo de trinta minutos a cada seis horas de "
     "direção.", "Passageiros: 30 minutos a cada 4 horas; carga: a cada 6 horas."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 26 a 67-E, com as Leis 13.103/2015, 14.071/2020 e 14.599/2023.",
    SRC_A,
]
