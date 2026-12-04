# -- coding: utf-8 --
"""Legislação de Trânsito · Sistema Nacional de Trânsito e disposições preliminares — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-01"

MATERIAL = material(
    "tran-snt-02", "TRAN", TOPIC, "aprofundado",
    "Sistema Nacional de Trânsito e disposições preliminares", "Legislação de Trânsito · CTB",
    "transito_snt_aprofundado", "Transito_SNT_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 1º a 25",
    ["Sistema Nacional", "de Trânsito"],
    ["Âmbito do CTB, conceitos, composição do SNT, CONTRAN, CETRAN, JARI",
     "e as competências da PRF, com 20 questões no estilo Cebraspe."],
    [("01", "Disposições preliminares", "arts. 1º a 4º: trânsito, vias e conceitos do Anexo I"),
     ("02", "Composição do SNT", "art. 7º: os sete grupos de órgãos e entidades"),
     ("03", "Órgãos normativos", "CONTRAN, CETRAN, CONTRANDIFE e JARI"),
     ("04", "Polícia Rodoviária Federal", "art. 20 e CF, art. 144, § 2º"),
     ("05", "Demais competências", "órgãos rodoviários, estaduais, municipais e PM"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sistema Nacional de Trânsito e disposições preliminares — Legislação de Trânsito",
    "Base: CTB, arts. 1º a 25 e Anexo I (Leis 14.071/2020 e 14.599/2023); CF, art. 144, § 2º.", 100)

THEORY = [
    exam("Como estudar este material",
         "Na PRF, este tópico rende itens fáceis de ganhar: **quem compõe o SNT**, **quem faz o quê** (CONTRAN normatiza, CETRAN julga "
         "recurso contra a JARI, PRF fiscaliza nas rodovias federais) e as **competências da PRF** do art. 20. O Cebraspe troca um órgão "
         "por outro vizinho e cobra a letra do art. 1º. Leia o art. 20 inteiro pelo menos duas vezes."),

    h2("1. Disposições preliminares (arts. 1º a 4º)"),
    key("Art. 1º",
        "O trânsito de **qualquer natureza** nas **vias terrestres** do território nacional, **abertas à circulação**, rege-se pelo CTB. "
        "**Trânsito** é a utilização das vias por **pessoas, veículos e animais**, isolados ou em grupos, conduzidos ou não, para fins de "
        "**circulação, parada, estacionamento e operação de carga ou descarga** (§ 1º)."),
    bl("**§ 2º**: o trânsito, em condições seguras, é **direito de todos** e **dever** dos órgãos e entidades do SNT.",
       "**§ 3º**: os órgãos do SNT respondem **objetivamente** (sem precisar provar culpa) por danos causados aos cidadãos em virtude de "
       "**ação, omissão ou erro** na execução e manutenção de programas, projetos e serviços que garantam o trânsito seguro.",
       "**§ 5º**: os órgãos do SNT darão **prioridade** em suas ações à **defesa da vida**, nela incluída a preservação da **saúde** e do "
       "**meio ambiente**."),
    tb(["Art. 2º", "Conteúdo"], [0.22, 0.78], [
        ("**Vias terrestres urbanas e rurais**", "Ruas, avenidas, logradouros, caminhos, passagens, estradas e rodovias, cujo uso é regulamentado pelo "
         "órgão ou entidade com **circunscrição** sobre elas"),
        ("**Equiparadas (parágrafo único)**", "**Praias** abertas à circulação pública, **vias internas de condomínios** constituídos por unidades "
         "autônomas e **vias e áreas de estacionamento** de estabelecimentos **privados de uso coletivo** (shopping, supermercado)"),
    ]),
    bl("**Art. 3º**: as disposições do CTB aplicam-se a **qualquer veículo**, bem como aos **proprietários, condutores nacionais e estrangeiros** "
       "e às pessoas nele mencionadas.",
       "**Art. 4º**: os **conceitos e definições** do Código estão no **Anexo I**."),
    tb(["Conceito do Anexo I", "Definição (resumida)"], [0.28, 0.72], [
        ("**Rodovia** x **estrada**", "Ambas são **vias rurais**: rodovia é **pavimentada**; estrada é **não pavimentada**"),
        ("**Automóvel**", "Veículo automotor de **passageiros** com capacidade para **até 8 pessoas, exclusive o condutor**"),
        ("**Caminhonete** x **camioneta**", "Caminhonete: **carga**, PBT de até 3.500 kg. Camioneta: **misto** (passageiros e carga no mesmo "
         "compartimento)"),
        ("**Ciclomotor**", "Duas ou três rodas, motor a combustão de até **50 cm³** e velocidade máxima de fabricação de até **50 km/h**"),
        ("**Sinistro de trânsito**", "Termo adotado pela **Lei 14.599/2023**, que substituiu “acidente” em todo o CTB"),
        ("**Agente da autoridade de trânsito**", "Pessoa, civil ou policial militar, **credenciada** pela autoridade para fiscalizar, operar "
         "e policiar o trânsito"),
    ]),
    trap("Pegadinha: âmbito de aplicação",
         "O CTB alcança vias **abertas à circulação**. Área de estacionamento de **supermercado** é equiparada a via (estabelecimento privado de "
         "**uso coletivo**); a garagem de uma **casa** não é. Também não vale dizer que o CTB só se aplica a condutores **brasileiros**: alcança os "
         "**estrangeiros**."),

    h2("2. Sistema Nacional de Trânsito (arts. 5º a 7º-A)"),
    p("O SNT é o **conjunto de órgãos e entidades** da União, dos Estados, do DF e dos Municípios que tem por finalidade o exercício das atividades "
      "de **planejamento, administração, normatização, pesquisa, registro e licenciamento de veículos, formação, habilitação e reciclagem de "
      "condutores, educação, engenharia, operação do sistema viário, policiamento, fiscalização, julgamento de infrações e de recursos e "
      "aplicação de penalidades** (art. 5º)."),
    bl("**Objetivos (art. 6º)**: estabelecer diretrizes da **Política Nacional de Trânsito** (segurança, fluidez, conforto, defesa ambiental e "
       "educação); **padronizar** critérios técnicos, financeiros e administrativos; e manter **fluxo permanente de informações** entre os órgãos."),
    tb(["Art. 7º", "Integram o SNT"], [0.1, 0.9], [
        ("**I**", "**CONTRAN**: coordenador do sistema e **órgão máximo normativo e consultivo**"),
        ("**II**", "**CETRAN** (Estados) e **CONTRANDIFE** (DF): normativos, consultivos e coordenadores"),
        ("**III**", "Órgãos e entidades **executivos de trânsito** da União, Estados, DF e Municípios (ex.: Senatran, DETRAN, órgão municipal)"),
        ("**IV**", "Órgãos e entidades **executivos rodoviários** da União, Estados, DF e Municípios (ex.: **DNIT**, DER)"),
        ("**V**", "**Polícia Rodoviária Federal**"),
        ("**VI**", "**Polícias Militares** dos Estados e do DF"),
        ("**VII**", "**JARI**: Juntas Administrativas de Recursos de Infrações"),
    ]),
    nt("Não integram o SNT: Polícia Federal, Polícia Civil, Guarda Municipal como tal, Ministério Público, Poder Judiciário, DPVAT/SPVAT. "
       "O agente municipal só atua porque o **órgão executivo municipal** integra o SNT."),
    bl("**Art. 7º-A**: a autoridade portuária ou a concessionária de porto organizado pode celebrar **convênio** com os órgãos do art. 7º para "
       "facilitar a autuação por infrações de trânsito dentro do porto."),

    h2("3. Órgãos normativos e recursais"),
    h3("CONTRAN (arts. 9º a 12)"),
    bl("O **Presidente da República** designa o **ministério** coordenador máximo do SNT, ao qual fica **vinculado** o CONTRAN e **subordinado** "
       "o órgão máximo executivo de trânsito da União (art. 9º). Hoje: **Ministério dos Transportes** e **Senatran**.",
       "**Composição (art. 10)**: **Ministros de Estado** de diversas áreas (transportes, justiça e segurança pública, saúde, educação, defesa, "
       "meio ambiente, entre outras), com sede no **Distrito Federal**.",
       "**Presidência (§ 3º-A)**: o Ministro ao qual estiver subordinado o órgão máximo executivo de trânsito da União. O dirigente desse órgão "
       "é o **Secretário-Executivo** (§ 5º). Deliberações por **maioria absoluta** (§ 6º).",
       "**Consulta pública (§ 1º do art. 12)**: normas regulamentares passam por consulta pública de, no mínimo, **30 dias**.",
       "**Urgência (§§ 3º e 4º)**: o Presidente do CONTRAN pode editar deliberação **ad referendum** do Plenário; perde eficácia se não aprovada "
       "em **120 dias**, mantidos os efeitos produzidos, e **não pode ser reeditada**.",
       "**Conflitos**: o CONTRAN **dirime conflitos** de circunscrição e competência entre **União, Estados e DF** (art. 12). Ele **não julga** "
       "recursos de multa."),
    h3("CETRAN e CONTRANDIFE (arts. 14 e 15)"),
    bl("Julgam recursos contra decisões **das JARI** (2ª instância das penalidades estaduais e municipais) e contra decisões dos órgãos "
       "estaduais em caso de **inaptidão permanente** nos exames de aptidão física, mental ou psicológica. **Dessas decisões não cabe recurso "
       "administrativo.**",
       "Dirimem conflitos de circunscrição e competência **no âmbito dos Municípios**.",
       "Presidente e membros **nomeados pelo Governador**, com **reconhecida experiência** em trânsito; mandato de **2 anos**, admitida a "
       "**recondução**."),
    h3("JARI (arts. 16 e 17)"),
    bl("Funcionam **junto a cada órgão executivo de trânsito ou rodoviário** e julgam os recursos contra as penalidades **por eles impostas** "
       "(1ª instância recursal).",
       "Competências: **julgar recursos**; **solicitar informações complementares** aos órgãos; **encaminhar** informações sobre problemas "
       "observados nas autuações e apontados em recursos que se repitam sistematicamente."),

    h2("4. Polícia Rodoviária Federal (art. 20)"),
    key("CF, art. 144, § 2º",
        "A PRF, órgão **permanente**, organizado e mantido pela **União** e estruturado em carreira, destina-se, na forma da lei, ao "
        "**patrulhamento ostensivo das rodovias federais**."),
    tb(["Art. 20", "Compete à PRF, no âmbito das rodovias e estradas federais:"], [0.1, 0.9], [
        ("**I**", "Cumprir e fazer cumprir a legislação e as normas de trânsito, no âmbito de suas atribuições"),
        ("**II**", "Realizar o **patrulhamento ostensivo**, executando operações relacionadas com a **segurança pública**, para preservar a ordem, "
         "a incolumidade das pessoas e o patrimônio da União e de terceiros"),
        ("**III**", "**Fiscalizar, autuar**, aplicar as penalidades de **advertência por escrito e multa** e as **medidas administrativas**, "
         "notificar os infratores e **arrecadar** multas e valores de estada, remoção e **escolta** de cargas superdimensionadas ou perigosas"),
        ("**IV**", "Efetuar **levantamento dos locais de sinistros** e dos serviços de atendimento, socorro e salvamento de vítimas"),
        ("**V**", "**Credenciar** os serviços de **escolta**, fiscalizar e adotar medidas de segurança no **transporte de carga indivisível**"),
        ("**VI**", "Assegurar a **livre circulação**, solicitar ao órgão rodoviário medidas emergenciais e **promover a interdição** de construções "
         "e instalações não autorizadas"),
        ("**VII**", "Coletar **dados estatísticos** e elaborar estudos sobre sinistros e suas causas"),
        ("**VIII e IX**", "Implementar a Política Nacional de Segurança e Educação de Trânsito e promover projetos de **educação** e segurança"),
        ("**X**", "Integrar-se a outros órgãos para **arrecadação e compensação de multas** e **unificação do licenciamento**"),
        ("**XI**", "Fiscalizar o nível de **emissão de poluentes e ruído**"),
        ("**XII**", "Aplicar a **suspensão do direito de dirigir** quando prevista **de forma específica** para a infração cometida, comunicando ao "
         "órgão máximo executivo de trânsito da União"),
        ("**XIII**", "Realizar **perícia administrativa** nos locais de sinistros (Lei 14.599/2023)"),
    ]),
    trap("Pegadinha: suspensão pela PRF",
         "A PRF aplica a suspensão **só** quando a própria infração a prevê (ex.: art. 165, álcool). A suspensão por **soma de pontos** (art. 261, I) "
         "é do órgão **estadual de registro da habilitação** (art. 22, § 1º). Também é errado dizer que a PRF **cassa** a CNH."),

    h2("5. Demais competências (arts. 19 a 25)"),
    tb(["Órgão", "Principais competências"], [0.26, 0.74], [
        ("**Órgão máximo executivo da União** (Senatran, art. 19)", "Normas de habilitação e de documentos, por delegação aos Estados; mantém "
         "**RENACH, RENAVAM, RENAINF, RNPC e RENAEST**; expede a **Permissão Internacional para Dirigir**; pode **assumir** as atividades de órgão "
         "estadual com deficiência técnica ou improbidade, com aprovação do CONTRAN (§ 1º)"),
        ("**Órgãos rodoviários** (DNIT, DER; art. 21)", "Engenharia, sinalização e operação das rodovias; autuar e aplicar penalidades, inclusive "
         "**excesso de peso, dimensões e lotação**; **autorização especial de trânsito**"),
        ("**Estaduais / DETRAN** (art. 22)", "**Habilitação** (expedir, suspender e cassar a CNH), **registro e licenciamento** de veículos, "
         "vistoria; suspensão por **pontos**; privativamente, as infrações dos arts. **165-D, 233, 240 a 243** e do § 5º do art. 330"),
        ("**Polícia Militar** (art. 23)", "Executar a fiscalização de trânsito **quando e conforme convênio**, como agente do órgão executivo de "
         "trânsito ou rodoviário"),
        ("**Municipais** (art. 24)", "Trânsito urbano, sinalização, **estacionamento rotativo**; privativamente, infrações dos arts. **95, 181 a 183, "
         "218 (velocidade), 219**, incisos V e X do 231, **245, 246 e 279-A**. Para exercê-las, o Município precisa **integrar o SNT** (§ 2º)"),
    ]),
    bl("**Art. 24-A**: Estados, DF e Municípios exercem **concorrentemente** a fiscalização das demais infrações, respeitadas as competências "
       "**privativas**, que podem ser delegadas por **convênio**.",
       "**Art. 25**: os órgãos do SNT podem celebrar **convênios** delegando atividades; o Município sem órgão de trânsito pode conveniar "
       "**diretamente pela prefeitura**, inclusive em consórcio (§ 2º)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Letra do art. 1º**: conceito de trânsito (pessoas, veículos e **animais**; circulação, parada, estacionamento e **carga ou descarga**).",
       "**Responsabilidade objetiva** dos órgãos do SNT (art. 1º, § 3º).",
       "**Vias equiparadas**: praias, condomínios e estacionamentos de uso coletivo.",
       "**Quem integra o SNT**: sete grupos; PF e Polícia Civil **não** estão no art. 7º.",
       "**CONTRAN** normatiza e dirime conflitos entre entes; **CETRAN** julga recurso contra a JARI; **JARI** julga a 1ª instância.",
       "**PRF**: aplica advertência por escrito e multa, medidas administrativas e suspensão **específica**; não aplica suspensão por pontos."),
]

QUIZ = quiz([
    ("C", "Para o CTB, trânsito é a utilização das vias por pessoas, veículos e animais, isolados ou em grupos, conduzidos ou não, para fins de "
     "circulação, parada, estacionamento e operação de carga ou descarga.", "Art. 1º, § 1º."),
    ("E", "Os órgãos do Sistema Nacional de Trânsito respondem pelos danos causados aos cidadãos por falhas na execução de seus serviços somente "
     "quando comprovada a culpa do agente público.", "A responsabilidade é **objetiva** (art. 1º, § 3º)."),
    ("C", "As vias internas de condomínios constituídos por unidades autônomas são consideradas vias terrestres para os efeitos do CTB.",
     "Art. 2º, parágrafo único."),
    ("E", "Segundo o Anexo I do CTB, estrada é a via rural pavimentada, e rodovia, a via rural não pavimentada.",
     "É o contrário: rodovia é pavimentada; estrada não."),
    ("C", "O CONTRAN é o coordenador do Sistema Nacional de Trânsito e seu órgão máximo normativo e consultivo.", "Art. 7º, I."),
    ("E", "A Polícia Federal integra o Sistema Nacional de Trânsito, ao lado da Polícia Rodoviária Federal.",
     "O art. 7º lista a PRF e as Polícias Militares, não a PF."),
    ("C", "Compete aos CETRAN julgar os recursos interpostos contra decisões das JARI dos órgãos estaduais e municipais.",
     "Art. 14, V, a; dessas decisões não cabe recurso administrativo."),
    ("E", "As JARI funcionam junto ao CONTRAN e julgam, em instância única, os recursos contra penalidades aplicadas em todo o país.",
     "Funcionam junto a cada órgão executivo de trânsito ou rodoviário e julgam as penalidades por eles impostas."),
    ("C", "Os presidentes e membros dos CETRAN são nomeados pelos Governadores, para mandato de dois anos, admitida a recondução.",
     "Art. 15."),
    ("E", "Compete ao CONTRAN julgar, em segunda instância, os recursos contra multas aplicadas pela Polícia Rodoviária Federal.",
     "Penalidade da União: colegiado especial da JARI (art. 289, I). O CONTRAN não julga recurso de multa."),
    ("C", "Um policial rodoviário federal que flagra, em rodovia federal, condutor dirigindo sob influência de álcool pode, além de autuá-lo, "
     "adotar as medidas administrativas cabíveis e aplicar a suspensão do direito de dirigir prevista para essa infração.",
     "Art. 20, III e XII: suspensão prevista de forma específica para a infração."),
    ("E", "Ao constatar que um condutor atingiu quarenta pontos em doze meses, a PRF instaura o processo e aplica a suspensão do direito de dirigir.",
     "A suspensão por pontos é do órgão estadual de registro da habilitação (art. 22, § 1º)."),
    ("C", "Compete à PRF credenciar os serviços de escolta e adotar medidas de segurança relativas ao transporte de carga indivisível nas "
     "rodovias federais.", "Art. 20, V."),
    ("E", "A fiscalização do excesso de velocidade em via urbana municipal é competência concorrente de Estados e Municípios.",
     "O art. 218 está entre as competências **privativas** dos Municípios (art. 24, § 4º)."),
    ("C", "A Polícia Militar pode fiscalizar o trânsito como agente do órgão executivo de trânsito ou rodoviário, quando e conforme convênio "
     "firmado.", "Art. 23, III."),
    ("E", "Um supermercado é estabelecimento privado, de modo que as infrações cometidas em seu estacionamento aberto ao público não podem ser "
     "objeto de autuação com base no CTB.", "Estacionamentos de estabelecimentos privados de uso coletivo são equiparados a vias (art. 2º)."),
    ("C", "Deliberação editada pelo Presidente do CONTRAN em caso de urgência perde a eficácia se não for aprovada pelo Plenário em 120 dias, "
     "mantidos os efeitos produzidos, e não pode ser reeditada.", "Art. 12, §§ 3º e 4º."),
    ("E", "Por se tratar de órgão consultivo, o CONTRAN não tem competência para dirimir conflitos de circunscrição entre a União, os Estados e "
     "o DF.", "Dirime (art. 12)."),
    ("C", "Mediante sindicância que comprove deficiência técnica ou administrativa de órgão estadual de trânsito, o órgão máximo executivo de "
     "trânsito da União pode, com aprovação do CONTRAN, assumir total ou parcialmente as atividades daquele órgão.", "Art. 19, § 1º."),
    ("E", "Para exercer as competências de trânsito previstas no CTB, basta que o Município seja instalado legalmente, sendo dispensável sua "
     "integração ao Sistema Nacional de Trânsito.", "O Município precisa integrar o SNT (art. 24, § 2º)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro (Lei 9.503/1997), arts. 1º a 25 e Anexo I, com as Leis 14.071/2020 e 14.599/2023.",
    "Constituição Federal, art. 144, § 2º.",
    SRC_A,
]
