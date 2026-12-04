# -- coding: utf-8 --
"""Legislação de Trânsito · Resoluções do CONTRAN (principais) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-11"

MATERIAL = material(
    "tran-resolucoes-02", "TRAN", TOPIC, "aprofundado",
    "Resoluções do CONTRAN (principais)", "Legislação de Trânsito · Resoluções do CONTRAN",
    "transito_resolucoes_aprofundado", "Transito_Resolucoes_CONTRAN_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  Resoluções do CONTRAN",
    ["Resoluções", "do CONTRAN"],
    ["Álcool e drogas (Res. 1.031/2026), velocidade, sinalização de emergência,",
     "licenciamento, vidros, capacete, pesos e danos, com 20 questões no estilo Cebraspe."],
    [("01", "O que mudou desde 2021", "a consolidação das resoluções e as substitutas"),
     ("02", "Álcool e drogas", "Res. 1.031/2026, que substituiu a 432/2013"),
     ("03", "Velocidade", "Res. 798/2020: medidores e tolerância"),
     ("04", "Rodovia na prática", "Res. 36/1998, 110/2000, 508/2014 e 525/2015"),
     ("05", "Veículo e condutor", "vidros, capacete, pesos, danos e documentos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Resoluções do CONTRAN (principais) — Legislação de Trânsito",
    "Base: Res. CONTRAN 36/1998, 110/2000, 508/2014, 525/2015, 798/2020, 810/2020, 882/2021, 940/2022, 960/2022, 985/2022, "
    "1.020/2025, 1.027/2026 e 1.031/2026.", 110)

THEORY = [
    exam("Como estudar este material",
         "O edital da PRF de 2021 listava **39 resoluções**; até novembro de 2026, **31 foram revogadas** e substituídas na consolidação feita "
         "pelo CONTRAN a partir de 2021 (e pelas Resoluções 1.020/2025 e 1.031/2026). Estude pelas normas **em vigor** e confira a lista do "
         "próximo edital. O Cebraspe cobra **números** das resoluções: 0,05 e 0,34 mg/L, 7 km/h ou 7%, 30 metros do triângulo, calendário do "
         "licenciamento."),

    h2("1. O que mudou desde o edital de 2021"),
    tb(["Tema", "Antes (edital 2021)", "Hoje"], [0.3, 0.3, 0.4], [
        ("Álcool e drogas", "432/2013", "**1.031/2026** (agosto de 2026)"),
        ("Habilitação e formação", "789/2020 e 360/2010", "**1.020/2025** (autoescola opcional)"),
        ("CRV, CLA e transferência digital", "809/2020", "**1.027/2026**"),
        ("Pesos e dimensões", "210/2006, 290/2008, 520/2015, 803/2020", "**882/2021**"),
        ("Processo de multas / videomonitoramento", "619/2016 / 471/2013", "**918/2022** / **909/2022**"),
        ("Manual de Fiscalização (MBFT)", "561/2015", "**985/2022**"),
        ("Sinalização (Anexo II do CTB)", "160/2004", "**973/2022**"),
        ("Vidros e películas / capacete", "254/2007 / 453/2013", "**960/2022** / **940/2022**"),
        ("Sem revogação registrada", "36/1998, 110/2000, 508/2014, 525/2015, 723/2018, 798/2020, 810/2020", "Continuam (algumas alteradas)"),
    ]),

    h2("2. Álcool e outras drogas: Res. CONTRAN 1.031/2026"),
    bl("Todo condutor fiscalizado **pode** ser submetido aos procedimentos, **ainda que não apresente sinais** de alteração; em **sinistros**, com "
       "ou sem vítimas, os condutores devem ser submetidos a eles **sempre que possível**.",
       "**Álcool**: constatação por **etilômetro** ou por **verificação de sinais** de alteração da capacidade psicomotora. O etilômetro serve "
       "**exclusivamente** para álcool.",
       "**Outras substâncias**: aparelhos e **testes de campo certificados** ou verificação de sinais.",
       "**Pré-teste** (etilômetro passivo): é só **indicativo**; **não** caracteriza infração.",
       "**Sinais**: exige-se a constatação de **ao menos dois sinais** de alteração psicomotora, registrados em termo próprio.",
       "**Recusa** a qualquer dos procedimentos: infração do **art. 165-A** (gravíssima, 10x, suspensão por 12 meses). A recusa **não impede** "
       "que o crime seja provado por outros meios (sinais, vídeo, testemunhas)."),
    tb(["Resultado do etilômetro (medição realizada)", "Consequência"], [0.55, 0.45], [
        ("**0,05 mg/L ou mais**, descontado o erro máximo admissível", "**Infração** do art. 165"),
        ("**0,34 mg/L ou mais**, descontado o erro máximo admissível", "**Infração** e **crime** do art. 306"),
    ]),
    tb(["Erro máximo admissível (Anexo I)", "Desconto"], [0.6, 0.4], [
        ("Medição **inferior a 0,40 mg/L**", "**0,032 mg/L**"),
        ("Medição **de 0,40 a 2,00 mg/L**", "**8%**"),
        ("Medição **acima de 2,00 mg/L**", "**30%**"),
    ]),
    trap("Pegadinha: 0,05 não é tolerância",
         "A lei não tolera álcool (art. 276: **qualquer concentração**). Os 0,05 mg/L são a primeira leitura que, **depois do desconto** de "
         "0,032 mg/L, ainda dá valor positivo (o resultado é lido com **duas casas decimais, sem arredondamento**). Do mesmo modo, 0,34 mg/L menos 0,032 dá **0,30 mg/L**, o limite do crime fixado no art. 306."),

    h2("3. Fiscalização de velocidade: Res. CONTRAN 798/2020"),
    tb(["Medidor", "Característica"], [0.2, 0.8], [
        ("**Fixo**", "Instalado em local definido, em **caráter permanente**"),
        ("**Estático**", "Instalado em **veículo parado** ou em suporte apropriado"),
        ("**Móvel**", "Instalado em **veículo em movimento**"),
        ("**Portátil**", "**Direcionado manualmente** ao veículo alvo (ex.: radar de mão)"),
    ]),
    key("Velocidade considerada",
        "Para medições **até 107 km/h**, desconta-se **7 km/h**; acima de **107 km/h**, desconta-se **7%** da medição. A infração e sua "
        "natureza (art. 218) são definidas pela **velocidade considerada**, comparada com a **máxima da via**."),
    bl("Exemplo: via de **80 km/h**, medição de **87 km/h** → considerada **80 km/h**: **não há** infração. Medição de **88 km/h** → "
       "considerada **81 km/h**: infração **média** (até 20%).",
       "Exemplo: rodovia de **100 km/h**, medição de **130 km/h** → considerada **120,9 km/h** (130 x 0,93): **20,9%** acima, infração "
       "**grave**."),

    h2("4. Na rodovia: emergência, licenciamento, passageiros e tempo de direção"),
    bl("**Res. 36/1998 (sinalização de emergência)**: com o veículo imobilizado na via, o condutor aciona **de imediato o pisca-alerta** e "
       "coloca o **triângulo** de sinalização à distância **mínima de 30 metros** da **parte traseira** do veículo, em posição de boa "
       "visibilidade.",
       "**Res. 508/2014**: regulamenta o transporte de passageiros em **veículo de carga ou misto** (art. 108 do CTB), só onde **não houver "
       "linha regular**, **a título precário**, com requisitos de segurança na carroceria.",
       "**Res. 525/2015**: disciplina a **fiscalização do tempo de direção** do motorista profissional (arts. 67-A a 67-E), pelo **tacógrafo**, "
       "pelo **diário de bordo** ou papeleta ou por meio eletrônico."),
    tb(["Res. 110/2000: final da placa", "Licenciamento até"], [0.5, 0.5], [
        ("**1 e 2**", "**Setembro**"),
        ("**3, 4 e 5**", "**Outubro**"),
        ("**6, 7 e 8**", "**Novembro**"),
        ("**9 e 0**", "**Dezembro**"),
    ]),
    nt("Os Estados fixam o próprio calendário, mas respeitando esses **limites**; a fiscalização do licenciamento toma por referência os prazos "
       "da tabela."),

    h2("5. Veículo e condutor"),
    tb(["Norma", "Ponto cobrado"], [0.26, 0.74], [
        ("**Vidros (960/2022)**", "Transmitância luminosa mínima: **75%** no **para-brisa** incolor (**70%** no colorido); **70%** nos **vidros "
         "laterais dianteiros**; **28%** nos **demais** vidros (que não interferem na visão do condutor)"),
        ("**Capacete (940/2022)**", "Certificado pelo **INMETRO**, com **elementos retrorrefletivos**, **viseira** ou óculos de proteção e "
         "**afivelado** pela cinta jugular"),
        ("**Pesos e dimensões (882/2021)**", "Largura máxima **2,60 m**; altura máxima **4,40 m**; comprimento de veículo simples **14 m**; acima "
         "dos limites, só com **AET**"),
        ("**Danos em sinistros (810/2020)**", "Classificação do dano em **pequena, média ou grande monta**; a **grande monta** leva à "
         "**baixa** (irrecuperável); a **média** exige reparo e inspeção antes de voltar a circular"),
        ("**Suspensão e cassação (723/2018)**", "Uniformiza o **processo** de suspensão do direito de dirigir e de cassação, com defesa e "
         "curso de reciclagem"),
        ("**Habilitação (1.020/2025)**", "Autoescola opcional; prova de **30 questões** (20 acertos); **2 horas** de aula prática"),
        ("**Documentos (1.027/2026)**", "CRV e CLA em meio **digital** e transferência eletrônica (Lei 15.153/2025)"),
        ("**MBFT (985/2022)** e **videomonitoramento (909/2022)**", "Padronizam a fiscalização; o agente pode autuar a partir de imagens de "
         "**videomonitoramento**"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Etilômetro**: 0,05 mg/L (infração) e 0,34 mg/L (crime), com desconto de 0,032 abaixo de 0,40.",
       "**Pré-teste** não autua; **sinais**: ao menos dois; etilômetro só para **álcool**.",
       "**Radar**: 7 km/h até 107; **7%** acima.",
       "**Triângulo**: no mínimo **30 m** atrás.",
       "**Licenciamento**: 1-2 setembro; 3-5 outubro; 6-8 novembro; 9-0 dezembro.",
       "**Vidros**: 75/70/28%."),
]

QUIZ = quiz([
    ("C", "Pela Resolução CONTRAN 1.031/2026, o resultado do pré-teste com etilômetro passivo é apenas indicativo e não caracteriza infração.",
     "Res. 1.031/2026."),
    ("E", "A Resolução CONTRAN 432/2013 continua sendo a norma que disciplina a fiscalização do consumo de álcool pelos condutores.",
     "Foi revogada pela Resolução 1.031/2026."),
    ("C", "O etilômetro destina-se exclusivamente à verificação da influência de álcool, não servindo para constatar outras substâncias "
     "psicoativas.", "Res. 1.031/2026."),
    ("E", "Para medições do etilômetro inferiores a 0,40 mg/L, o erro máximo admissível a ser descontado é de 8%.",
     "Abaixo de 0,40 mg/L, desconta-se 0,032 mg/L; 8% vale de 0,40 a 2,00 mg/L."),
    ("C", "O condutor pode ser submetido aos procedimentos de fiscalização de álcool mesmo que não apresente sinais de alteração da "
     "capacidade psicomotora.", "Res. 1.031/2026."),
    ("E", "O medidor de velocidade portátil é o instalado em veículo em movimento.", "Esse é o móvel; o portátil é direcionado manualmente."),
    ("C", "Na fiscalização eletrônica de velocidade, para medições acima de 107 km/h, desconta-se 7% do valor medido.", "Res. 798/2020."),
    ("E", "Com o veículo imobilizado na via, o triângulo de sinalização deve ser colocado a, no mínimo, 15 metros da traseira do veículo.",
     "Mínimo de 30 metros (Res. 36/1998)."),
    ("C", "Pelo calendário da Resolução 110/2000, os veículos com placa de final 9 ou 0 devem ser licenciados até dezembro.", "Res. 110/2000."),
    ("E", "A transmitância luminosa mínima dos vidros laterais dianteiros é de 28%.", "É de 70%; 28% vale para os demais vidros."),
    ("C", "Um condutor sopra o etilômetro e a medição realizada é de 0,36 mg/L. Descontado o erro máximo admissível, está caracterizado, além "
     "da infração, o crime de embriaguez ao volante.", "0,36 - 0,032 = 0,328, acima de 0,30 mg/L."),
    ("E", "Um condutor sopra o etilômetro e a medição realizada é de 0,04 mg/L. Como o CTB prevê tolerância zero, deve ser autuado pelo art. "
     "165.", "0,04 - 0,032 = 0,008, que, com duas casas decimais e sem arredondamento, dá 0,00 mg/L; a infração só se caracteriza a partir da medição de 0,05 mg/L."),
    ("C", "Um radar estático registra 88 km/h em trecho cuja velocidade máxima é 80 km/h. A velocidade considerada é 81 km/h, e há infração "
     "média.", "88 - 7 = 81 km/h: até 20% acima (art. 218, I)."),
    ("E", "Um radar registra 87 km/h em trecho de 80 km/h. Como a medição supera a máxima da via, o condutor deve ser autuado por infração média.",
     "Velocidade considerada: 80 km/h; não há infração."),
    ("C", "Um condutor se recusa a soprar o etilômetro, mas apresenta odor etílico, fala arrastada e olhos vermelhos, registrados pelo "
     "policial em termo próprio. Além da infração do art. 165-A, o crime de embriaguez pode ser demonstrado pelos sinais.",
     "Arts. 165-A e 306, § 1º, II; Res. 1.031/2026."),
    ("E", "Após um sinistro sem vítimas, os condutores envolvidos estão dispensados dos procedimentos de fiscalização de álcool.",
     "Em sinistros, com ou sem vítimas, devem ser submetidos sempre que possível."),
    ("C", "O transporte de passageiros em carroceria de veículo de carga, autorizado nos termos do art. 108 do CTB, é disciplinado pelo "
     "CONTRAN e só cabe onde não houver linha regular de ônibus.", "Res. 508/2014."),
    ("E", "A altura máxima permitida para veículos, sem autorização especial de trânsito, é de 4,80 m.", "É de 4,40 m (Res. 882/2021)."),
    ("C", "O capacete do motociclista deve ser certificado pelo INMETRO, ter elementos retrorrefletivos e estar afivelado pela cinta jugular.",
     "Res. 940/2022."),
    ("E", "O veículo com dano de grande monta, após reparo e inspeção, pode voltar a circular normalmente.",
     "Grande monta: irrecuperável, com baixa do registro (Res. 810/2020)."),
], 20)

SOURCES = [
    "Resoluções CONTRAN 36/1998, 110/2000, 508/2014, 525/2015, 723/2018, 798/2020, 810/2020, 882/2021, 909/2022, 940/2022, 960/2022, "
    "973/2022, 985/2022, 1.020/2025, 1.027/2026 e 1.031/2026; situação das normas conferida em novembro de 2026.",
    "Código de Trânsito Brasileiro, arts. 108, 165-A, 218, 276 e 306.",
    SRC_A,
]
