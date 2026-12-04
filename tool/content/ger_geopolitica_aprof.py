# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Geopolítica brasileira — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "GER-02"

MATERIAL = material(
    "ger-geopolitica-02", "GER", TOPIC, "aprofundado",
    "Geopolítica brasileira", "Conhecimentos Gerais e Ética · Geopolítica",
    "geopolitica_brasileira_aprofundado", "Geopolitica_Brasileira_APROFUNDADO.pdf",
    "Geopolítica  ·  Território, população, economia e ambiente",
    ["Geopolítica", "brasileira"],
    ["Território e fronteiras, organização do Estado, regiões, urbanização, população e migrações,",
     "transportes, inserção internacional, gestão ambiental e biomas, com 20 questões no estilo Cebraspe."],
    [("01", "Formação territorial e fronteiras", "tratados, faixa de fronteira e espaço marítimo"),
     ("02", "Estado e regionalização", "federação, IBGE, geoeconômicas e Amazônia Legal"),
     ("03", "Economia, indústria e campo", "divisão inter-regional do trabalho e agronegócio"),
     ("04", "Cidades, população e migrações", "Censo 2022, metrópoles e fluxos migratórios"),
     ("05", "Transportes e inserção internacional", "matriz, rodovias BR, Mercosul, BRICS e China"),
     ("06", "Ambiente e biomas", "Código Florestal, SNUC, biomas e domínios")],
    "Tópico do edital: Geopolítica brasileira — Conhecimentos Gerais e Ética",
    "Base: IBGE (Censo 2022, REGIC 2018, biomas), CF, Leis 8.617/1993, 9.985/2000 e 12.651/2012; dados conferidos em dezembro de 2026.", 120)

THEORY = [
    exam("Como estudar este material",
         "O edital da PRF de 2021 trouxe dez itens de Geopolítica, da formação do território aos biomas. O Cebraspe mistura **conceitos** "
         "(região, metrópole, bioma) com **dados atuais** (Censo 2022, parceiros comerciais, acordos) e com o olhar do policial rodoviário: "
         "**fronteiras**, **rodovias federais** e **crimes ambientais**. Atualize os números e entenda as **causas** de cada processo."),

    h2("1. Formação territorial e fronteiras"),
    bl("**Tratado de Tordesilhas (1494)**: a linha deixava a Portugal só a faixa leste do atual território. A expansão para o interior veio com "
       "as **bandeiras**, a **pecuária**, as **drogas do sertão** na Amazônia e a **mineração** do século XVIII.",
       "**Tratado de Madri (1750)**: adotou o princípio do **uti possidetis** (a terra é de quem a ocupa) e desenhou, em linhas gerais, o contorno "
       "atual. **Santo Ildefonso (1777)** ajustou o Sul; o **Tratado de Petrópolis (1903)** incorporou o **Acre**, comprado da Bolívia.",
       "**Fronteiras terrestres**: cerca de **16,9 mil km** com **10 países**; na América do Sul, só **Chile e Equador** não fazem fronteira com o "
       "Brasil. O litoral tem cerca de **7,4 mil km**.",
       "**Faixa de fronteira**: **150 km** de largura ao longo das fronteiras terrestres, considerada **fundamental para a defesa** do território "
       "(CF, art. 20, § 2º). É área sensível para **contrabando, descaminho, tráfico de drogas e armas**, onde a PRF atua com outras forças.",
       "**Espaço marítimo (Lei 8.617/1993)**: **mar territorial** de **12 milhas** náuticas (soberania plena); **zona contígua** até 24 milhas; "
       "**zona econômica exclusiva (ZEE)** até **200 milhas**, com direitos sobre os recursos. A Marinha chama esse espaço de **Amazônia Azul**."),

    h2("2. Organização do Estado e regionalização"),
    bl("**República Federativa**: União, **26 estados**, o **Distrito Federal** e cerca de **5.570 municípios** (o mais recente, Boa Esperança do "
       "Norte, em Mato Grosso). Todos são **autônomos**; não há hoje territórios federais, embora a CF permita criá-los.",
       "**Regiões do IBGE**: Norte, Nordeste, Centro-Oeste, Sudeste e Sul, sempre com **limites estaduais**. O **Tocantins**, criado em 1988, "
       "passou a integrar a Região **Norte**.",
       "**Regiões geoeconômicas** (complexos regionais): **Amazônia**, **Nordeste** e **Centro-Sul**. Os limites seguem processos econômicos e "
       "**cortam estados** (o norte de Minas fica no Nordeste; o sul do Tocantins e do Mato Grosso, no Centro-Sul).",
       "**Amazônia Legal**: região de planejamento com **9 estados**: Acre, Amapá, Amazonas, Pará, Rondônia, Roraima, Tocantins, **Mato Grosso** "
       "e parte do **Maranhão**."),

    h2("3. Economia: indústria, campo e divisão inter-regional do trabalho"),
    bl("**Industrialização tardia e concentrada**: com Vargas vieram a indústria de base (CSN, 1941; Petrobras, 1953); com JK, o **Plano de "
       "Metas** e a indústria **automobilística**, que reforçou a opção **rodoviária**. O tripé Estado, capital nacional e capital estrangeiro "
       "concentrou as fábricas no **Sudeste**, sobretudo em São Paulo.",
       "**Desconcentração** desde os anos 1970: incentivos fiscais (**guerra fiscal**), **Zona Franca de Manaus** (1967), custos menores e "
       "infraestrutura levaram indústrias ao interior paulista, ao Sul, ao Nordeste e ao Centro-Oeste. A gestão e os serviços avançados seguem "
       "concentrados nas grandes metrópoles.",
       "**Modernização do campo**: a Revolução Verde, a **Embrapa** (1973) e os **complexos agroindustriais** transformaram o **Cerrado** em "
       "grande produtor de grãos. A **fronteira agrícola** avançou para o Centro-Oeste, o Norte e o **MATOPIBA** (Maranhão, Tocantins, Piauí e "
       "Bahia).",
       "**Divisão inter-regional do trabalho**: o Sudeste concentra indústria, finanças e serviços; o Centro-Oeste, o **agronegócio** de grãos e "
       "carne; o Norte, **mineração** (Carajás), energia (hidrelétricas) e a indústria da Zona Franca; o Nordeste, turismo, **fruticultura "
       "irrigada** no vale do São Francisco e **energia eólica e solar**; o Sul, agroindústria e indústria diversificada.",
       "A **modernização agrícola** expulsou mão de obra do campo (êxodo rural), concentrou terras e criou **cidades do agronegócio**, "
       "articulando campo e cidade."),

    h2("4. Cidades, população e migrações"),
    tb(["Dado (Censo 2022)", "Valor"], [0.6, 0.4], [
        ("População", "**203,1 milhões**"),
        ("População **urbana**", "**87,4%** (177,5 milhões)"),
        ("Regiões menos urbanizadas", "**Norte** (78,5%) e **Nordeste** (77,6%)"),
        ("Região mais populosa / menos populosa", "**Sudeste** (cerca de 42%) / **Centro-Oeste** (cerca de 8%)"),
        ("Moradores de favelas e comunidades urbanas", "cerca de **16,4 milhões** (8,1%)"),
    ]),
    bl("**Rede urbana (REGIC 2018, IBGE)**: **São Paulo** é a única **grande metrópole nacional**; **Rio de Janeiro** e **Brasília** são "
       "**metrópoles nacionais**; outras **12 cidades** são **metrópoles** (como Manaus, Belém, Fortaleza, Recife, "
       "Salvador, Belo Horizonte, Curitiba, Porto Alegre e Goiânia).",
       "**Processos**: **metropolização**, **conurbação** (cidades que se emendam), **megalópole** em formação no eixo **Rio–São Paulo**, e "
       "crescimento das **cidades médias**. Problemas: **macrocefalia**, moradia precária, mobilidade, violência e segregação.",
       "**Distribuição da população**: concentrada no **litoral** e no Centro-Sul; o Norte e o Centro-Oeste têm as menores densidades. O "
       "crescimento desacelerou (cerca de **0,5% ao ano** entre 2010 e 2022) e a população **envelhece**.",
       "**Migrações internas**: **êxodo rural** (1950–1980); **nordestinos para o Sudeste** (São Paulo e Rio); **candangos** na construção de "
       "Brasília; **sulistas** para a fronteira agrícola do Centro-Oeste e do Norte; **migração de retorno** ao Nordeste a partir dos anos "
       "1990; **migração pendular** (casa–trabalho nas regiões metropolitanas); **transumância** (sazonal, como na colheita).",
       "**Imigração recente**: haitianos (após 2010) e **venezuelanos**, que entram sobretudo por **Roraima** (acolhidos pela Operação Acolhida)."),

    h2("5. Transportes e inserção internacional"),
    bl("**Matriz de transporte de cargas**: o Brasil é **rodoviário**: cerca de **65%** das cargas passam por rodovias (Plano Nacional de "
       "Logística, 2025). É uma matriz **cara** para longas distâncias e grandes volumes, que pressiona as rodovias e aumenta sinistros e "
       "emissões. As ferrovias, as hidrovias e a **cabotagem** seriam mais eficientes para granéis.",
       "**Ferrovias** de destaque: Carajás (minério), Norte-Sul, FIOL. **Hidrovias**: Tietê-Paraná, Madeira, Tocantins-Araguaia. **Portos**: "
       "**Santos** (o maior), Paranaguá, Itaqui, Rio Grande, e os do **Arco Norte** (Itacoatiara, Santarém, Barcarena, Miritituba), que escoam "
       "grãos do Centro-Oeste pelos rios da Amazônia."),
    tb(["Rodovias federais (BR)", "Primeiro algarismo", "Exemplos"], [0.26, 0.4, 0.34], [
        ("**Radiais**", "**0**: partem de **Brasília**", "BR-040, BR-020, BR-050"),
        ("**Longitudinais**", "**1**: sentido **norte–sul**", "BR-116 (a mais extensa), BR-101 (litorânea)"),
        ("**Transversais**", "**2**: sentido **leste–oeste**", "BR-230 (Transamazônica), BR-262"),
        ("**Diagonais**", "**3**: sentidos noroeste–sudeste ou nordeste–sudoeste", "BR-316, BR-364"),
        ("**De ligação**", "**4**: ligam rodovias ou pontos importantes", "BR-401, BR-470"),
    ]),
    bl("**Comércio exterior**: o Brasil exporta sobretudo **commodities** (soja, minério de ferro, petróleo, carnes, açúcar, café) e importa "
       "manufaturados de maior valor. A **China** é o **maior parceiro comercial** desde 2009; os EUA vêm em seguida. O debate sobre "
       "**reprimarização** da pauta e **desindustrialização** é frequente em provas.",
       "**Mercosul** (Tratado de Assunção, **1991**): Argentina, Brasil, Paraguai e Uruguai; a **Bolívia** tornou-se membro pleno em 2024; a "
       "**Venezuela** está **suspensa**. É uma **união aduaneira imperfeita**, com Tarifa Externa Comum.",
       "**Acordo Mercosul–União Europeia**: assinado em **17 de janeiro de 2026**, após mais de 25 anos de negociação; aplica-se "
       "**provisoriamente desde 1º de maio de 2026**, criando uma das maiores áreas de livre comércio do mundo.",
       "**BRICS**: criado em 2009 (Brasil, Rússia, Índia e China), com a **África do Sul** em 2011; ampliado em 2024 e 2025 (Egito, Etiópia, Irã, "
       "Emirados Árabes Unidos e Indonésia, entre outros), soma **11 membros plenos** e países parceiros. Tem o **Novo Banco de Desenvolvimento**. "
       "O Brasil presidiu o grupo em 2025; a Índia, em 2026.",
       "O Brasil também presidiu o **G20** em 2024 (cúpula no Rio de Janeiro) e sediou a **COP30** em **Belém**, em 2025."),

    h2("6. Gestão ambiental e biomas"),
    bl("**CF, art. 225**: todos têm direito ao meio ambiente ecologicamente equilibrado, **bem de uso comum do povo**, cabendo ao Poder Público "
       "e à **coletividade** defendê-lo e preservá-lo para as presentes e futuras gerações.",
       "**Código Florestal (Lei 12.651/2012)**: **Áreas de Preservação Permanente** (APP: margens de rios, nascentes, encostas, topos de morro) e "
       "**Reserva Legal** nas propriedades rurais: na **Amazônia Legal**, **80%** em área de floresta, **35%** em cerrado e **20%** em campos "
       "gerais; nas demais regiões, **20%**. O **Cadastro Ambiental Rural (CAR)** é obrigatório.",
       "**SNUC (Lei 9.985/2000)**: unidades de **proteção integral** (estação ecológica, reserva biológica, **parque nacional**, monumento natural, "
       "refúgio de vida silvestre) e de **uso sustentável** (APA, floresta nacional, **reserva extrativista**, reserva de desenvolvimento "
       "sustentável, RPPN, entre outras).",
       "**Desmatamento**: concentrado no **arco do desmatamento** (sul e leste da Amazônia), monitorado pelo **INPE** (PRODES e DETER). Nas "
       "rodovias, a PRF combate o transporte ilegal de **madeira**, **carvão** e **animais silvestres** (Lei 9.605/1998)."),
    tb(["Bioma (IBGE)", "Área aproximada", "Característica"], [0.18, 0.18, 0.64], [
        ("**Amazônia**", "**49%**", "Maior bioma; floresta equatorial; maior bacia hidrográfica; pressão do desmatamento"),
        ("**Cerrado**", "**24%**", "Savana; “berço das águas” (nascentes de grandes bacias); grande frente do agronegócio"),
        ("**Mata Atlântica**", "**13%**", "Litoral; **o mais devastado**; abriga a maior parte da população"),
        ("**Caatinga**", "**10%**", "Semiárido; **exclusivamente brasileiro**; vegetação xerófila"),
        ("**Pampa**", "**2%**", "Campos do **Rio Grande do Sul**; pecuária"),
        ("**Pantanal**", "**2%**", "**Maior planície alagável** do mundo; o **menor** bioma; MT e MS"),
    ]),
    nt("**Domínios morfoclimáticos** (Aziz Ab'Saber) combinam relevo, clima, solo e vegetação: amazônico, dos cerrados, dos **mares de morros**, "
       "das caatingas, das **araucárias** e das **pradarias**, separados por **faixas de transição** (como a Mata dos Cocais e o Pantanal)."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Território**: Madri e uti possidetis; Acre em 1903; 10 vizinhos (não fazem fronteira Chile e Equador); faixa de fronteira de 150 km.",
       "**Regiões**: IBGE respeita limites estaduais; geoeconômicas os cortam; Amazônia Legal tem 9 estados.",
       "**Censo 2022**: 203,1 milhões; 87,4% urbana; Norte e Nordeste menos urbanizados.",
       "**Rede urbana**: São Paulo grande metrópole nacional; Rio e Brasília metrópoles nacionais.",
       "**Transporte**: matriz rodoviária (65%); BR-0 radial, 1 longitudinal, 2 transversal, 3 diagonal, 4 ligação.",
       "**Ambiente**: Reserva Legal 80/35/20; Mata Atlântica a mais devastada; Caatinga exclusiva do Brasil; Pantanal o menor bioma."),
]

QUIZ = quiz([
    ("C", "O Tratado de Madri, de 1750, adotou o princípio do uti possidetis, pelo qual a posse efetiva da terra fundamenta o domínio sobre ela.",
     "Base do contorno atual do território."),
    ("E", "O Brasil faz fronteira terrestre com todos os países da América do Sul.", "Chile e Equador não fazem fronteira com o Brasil."),
    ("C", "A faixa de até 150 km de largura ao longo das fronteiras terrestres é considerada fundamental para a defesa do território nacional.",
     "CF, art. 20, § 2º."),
    ("E", "Na divisão regional oficial do IBGE, os limites das regiões cortam o território de alguns estados.",
     "As regiões do IBGE seguem limites estaduais; quem os corta são as regiões geoeconômicas."),
    ("C", "A Amazônia Legal abrange, além dos estados da Região Norte, o Mato Grosso e parte do Maranhão.", "São 9 estados."),
    ("E", "Segundo o Censo 2022, cerca de dois terços da população brasileira vivem em áreas urbanas.", "São 87,4%."),
    ("C", "Na hierarquia urbana do IBGE, São Paulo é a única grande metrópole nacional, e Rio de Janeiro e Brasília são metrópoles nacionais.",
     "REGIC 2018."),
    ("E", "A Mata Atlântica é o bioma que ocupa a maior área do território brasileiro.", "É a Amazônia (cerca de 49%)."),
    ("C", "A Caatinga é um bioma exclusivamente brasileiro.", "Ocorre só no Brasil."),
    ("E", "No Mercosul, a Venezuela é membro pleno em atividade, ao lado da Bolívia, que permanece apenas como Estado associado.",
     "A Venezuela está suspensa; a Bolívia é membro pleno desde 2024."),
    ("C", "Uma rodovia federal cuja numeração começa pelo algarismo 1, como a BR-116, segue, em linhas gerais, o sentido norte–sul.",
     "Rodovias longitudinais."),
    ("E", "A BR-230, conhecida como Transamazônica, é uma rodovia radial, porque parte de Brasília.",
     "Começa com 2: é transversal (leste–oeste)."),
    ("C", "A predominância do modal rodoviário na matriz de cargas eleva custos logísticos no transporte de grandes volumes por longas "
     "distâncias, para o qual ferrovias e hidrovias seriam mais eficientes.", "Cerca de 65% das cargas vão por rodovias."),
    ("E", "O fluxo de imigrantes venezuelanos para o Brasil entra principalmente pela fronteira do Mato Grosso do Sul.",
     "Entra sobretudo por Roraima."),
    ("C", "A migração de retorno de nordestinos que haviam se deslocado para o Sudeste intensificou-se a partir dos anos 1990.",
     "Fluxo de retorno ao Nordeste."),
    ("E", "Os Estados Unidos são, desde 2009, o maior parceiro comercial do Brasil.", "É a China."),
    ("C", "O acordo entre o Mercosul e a União Europeia, assinado em janeiro de 2026, passou a ser aplicado provisoriamente em maio de 2026.",
     "Aplicação provisória desde 1º/5/2026."),
    ("E", "Pelo Código Florestal, a Reserva Legal de imóvel rural situado em área de floresta na Amazônia Legal é de 20% da propriedade.",
     "É de 80%."),
    ("C", "Os parques nacionais são unidades de conservação de proteção integral.", "Lei 9.985/2000."),
    ("E", "O avanço da fronteira agrícola sobre o Cerrado, impulsionado pela modernização do campo, reduziu a concentração fundiária e o "
     "êxodo rural no país.", "A modernização tendeu a concentrar terras e expulsar mão de obra do campo."),
], 20)

SOURCES = [
    "IBGE: Censo Demográfico 2022 (população, áreas urbanas, favelas), REGIC 2018, Biomas e Divisão Territorial Brasileira.",
    "Constituição Federal, arts. 20 e 225; Leis 8.617/1993, 9.605/1998, 9.985/2000 e 12.651/2012.",
    "Plano Nacional de Logística 2025; Agência Brasil e Senado Notícias (acordo Mercosul–UE, 2026); BRICS Brasil.",
    SRC_A,
]
