# -- coding: utf-8 --
"""Legislação de Trânsito · Veículos: classificação, registro e licenciamento — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "TRAN-05"

MATERIAL = material(
    "tran-veiculos-02", "TRAN", TOPIC, "aprofundado",
    "Veículos: classificação, registro e licenciamento", "Legislação de Trânsito · CTB",
    "transito_veiculos_aprofundado", "Transito_Veiculos_APROFUNDADO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 96 a 135",
    ["Veículos: registro", "e licenciamento"],
    ["Classificação, segurança e equipamentos, identificação, CRV, CLA,",
     "transferência e responsabilidade do vendedor, com 20 questões no estilo Cebraspe."],
    [("01", "Classificação", "art. 96: tração, espécie e categoria"),
     ("02", "Segurança e equipamentos", "arts. 97 a 113"),
     ("03", "Identificação", "arts. 114 a 117: chassi e placas"),
     ("04", "Registro (CRV)", "arts. 120 a 129-B e transferência eletrônica"),
     ("05", "Licenciamento (CLA)", "arts. 130 a 135"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Veículos: classificação, registro e licenciamento — Legislação de Trânsito",
    "Base: CTB, arts. 96 a 135 (Leis 13.281/2016, 14.071/2020, 14.599/2023 e 15.153/2025); Súmula 585 do STJ.", 100)

THEORY = [
    exam("Como estudar este material",
         "Na PRF, este tópico é a base da **fiscalização de documentos e equipamentos** nas rodovias. O Cebraspe cobra os **prazos** (30 dias "
         "para o comprador transferir; 60 dias para o vendedor comunicar), as **hipóteses de novo CRV**, o **porte do CLA** (dispensado se "
         "houver consulta ao sistema) e quem precisa de **tacógrafo**. Atenção às mudanças recentes: CRV e CLA **digitais** e transferência "
         "**eletrônica** (Lei 15.153/2025)."),

    h2("1. Classificação dos veículos (art. 96)"),
    tb(["Critério", "Espécies"], [0.2, 0.8], [
        ("**Tração**", "**Automotor**, de **propulsão humana**, de **tração animal**, **reboque ou semirreboque** (a Lei 14.599/2023 revogou a "
         "alínea do veículo “elétrico” como classe à parte)"),
        ("**Espécie**", "**Passageiros** (bicicleta, ciclomotor, motoneta, motocicleta, triciclo, quadriciclo, automóvel, micro-ônibus, ônibus, "
         "bonde, charrete...); **carga** (caminhonete, caminhão, carroça, carro de mão...); **misto** (camioneta, utilitário); **competição**; "
         "**tração** (caminhão-trator, trator de rodas, de esteiras, misto); **especial**; **coleção**"),
        ("**Categoria**", "**Oficial**; de representação **diplomática**, de repartições consulares e organismos internacionais; **particular**; "
         "de **aluguel**; de **aprendizagem**"),
    ]),
    trap("Pegadinha: motocicleta de carga",
         "A mesma motocicleta pode ser de **passageiros** ou de **carga** (motofrete): o CTB lista motoneta, motocicleta, triciclo e quadriciclo "
         "nas duas espécies. **Camioneta** é **mista**; **caminhonete** é de **carga**."),

    h2("2. Segurança e equipamentos (arts. 97 a 113)"),
    bl("**Art. 98**: nenhum proprietário pode, **sem prévia autorização** da autoridade competente, fazer ou mandar fazer **modificações** das "
       "características de fábrica.",
       "**Art. 100**: nenhum veículo transita com **lotação**, **peso bruto total** ou **peso por eixo** superior ao fixado pelo fabricante, nem "
       "acima da capacidade máxima de tração da unidade tratora.",
       "**Art. 101**: veículos que **excedam os limites de peso e dimensões** só transitam com **Autorização Especial de Trânsito (AET)**, "
       "expedida pelo **órgão rodoviário** com circunscrição sobre a via, com **prazo certo**, para **cada viagem**, podendo exigir escolta.",
       "**Art. 104**: **inspeção de segurança veicular**, com periodicidade do CONTRAN; veículo **novo particular de até 7 passageiros** fica "
       "isento por **3 anos**; os demais novos, por **2 anos** (Lei 14.599/2023).",
       "**Art. 108**: onde **não houver linha regular de ônibus**, a autoridade com circunscrição sobre a via pode autorizar, **a título "
       "precário**, o transporte de passageiros em veículo de **carga ou misto**, nas condições de segurança do CONTRAN; a autorização "
       "**não pode exceder 12 meses**, prazo em que a autoridade deve implantar o serviço regular.",
       "**Art. 111**: nas áreas envidraçadas, é vedado o uso de **cortinas ou persianas fechadas** com o veículo em movimento, **salvo** se "
       "houver retrovisores **em ambos os lados**; e películas, painéis ou pinturas que comprometam a segurança, conforme o CONTRAN."),
    tb(["Art. 105", "Equipamento obrigatório"], [0.12, 0.88], [
        ("**I**", "**Cinto de segurança**, salvo nos veículos de passageiros em percursos em que se permite viajar **em pé**"),
        ("**II**", "**Registrador instantâneo inalterável de velocidade e tempo** (tacógrafo) nos veículos de **transporte e condução escolar**, "
         "nos de **passageiros com mais de 10 lugares** e nos de **carga com PBT superior a 4.536 kg**"),
        ("**III**", "**Encosto de cabeça**, nos termos do CONTRAN"),
        ("**V**", "Dispositivo de controle de **emissão de gases poluentes e de ruído**"),
        ("**VI**", "**Bicicletas**: campainha, sinalização noturna e retrovisor do lado esquerdo"),
        ("**VII**", "**Airbag** frontal para condutor e passageiro do banco dianteiro (veículos novos)"),
    ]),

    h2("3. Identificação do veículo (arts. 114 a 117)"),
    bl("**Art. 114**: identificação obrigatória por **caracteres gravados no chassi ou monobloco** (VIN), feita pelo **fabricante**; nenhum "
       "proprietário pode fazer **remarcação** sem prévia autorização.",
       "**Art. 115**: identificação externa por **placas dianteira e traseira**, no padrão do CONTRAN (hoje, **Mercosul**); veículos de **duas ou "
       "três rodas** usam só a **placa traseira**.",
       "**Art. 116**: veículos de uso em **serviço reservado de segurança pública** podem usar **placas particulares** (Lei 14.599/2023).",
       "**Tratores e aparelhos agrícolas**: registro **sem ônus**, em cadastro próprio do **Ministério da Agricultura e Pecuária** (Lei "
       "14.599/2023)."),

    h2("4. Registro e CRV (arts. 120 a 129-B)"),
    key("Art. 120",
        "Todo veículo **automotor, elétrico, articulado, reboque ou semirreboque** deve ser **registrado** perante o órgão executivo de trânsito "
        "do **Estado ou do DF**, no Município de **domicílio ou residência** do proprietário. Registrado, expede-se o **Certificado de Registro "
        "de Veículo (CRV)**, em meio **físico e/ou digital** (art. 121)."),
    tb(["Art. 123", "É obrigatória a expedição de novo CRV quando:"], [0.1, 0.9], [
        ("**I**", "For **transferida a propriedade**"),
        ("**II**", "O proprietário **mudar o Município** de domicílio ou residência"),
        ("**III**", "For **alterada qualquer característica** do veículo"),
        ("**IV**", "Houver **mudança de categoria** (ex.: particular para aluguel)"),
    ]),
    bl("**§ 1º**: na **transferência de propriedade**, o comprador tem **30 dias** para as providências do novo CRV (deixar de fazê-lo é a "
       "infração do art. 233).",
       "**§ 2º**: mudança de endereço **no mesmo Município**: comunicar em **30 dias** e aguardar o novo licenciamento para alterar o CRV.",
       "**§ 4º (Lei 15.153/2025)**: a transferência pode ser feita **integralmente por meio eletrônico**, com assinaturas eletrônicas "
       "**qualificadas ou avançadas**; o contrato digital assinado perante o órgão máximo de trânsito da União tem **validade nacional**; a "
       "**vistoria** pode ser eletrônica, a critério do órgão estadual.",
       "**Art. 126**: o veículo **irrecuperável** ou **desmontado** tem **baixa obrigatória** do registro; a obrigação passa à **seguradora** ou "
       "ao **adquirente** para desmontagem quando sucederem o proprietário.",
       "**Art. 128**: **não** se expede novo CRV enquanto houver **débitos fiscais e de multas** de trânsito e ambientais vinculados ao veículo, "
       "**independentemente da responsabilidade** pelas infrações.",
       "**Art. 129**: o registro e o licenciamento de veículos de **propulsão humana** e de **tração animal** seguem a **legislação municipal**."),
    key("Art. 134: responsabilidade do vendedor",
        "Expirado o prazo de 30 dias sem que o comprador transfira o veículo, o **antigo proprietário** deve encaminhar ao órgão estadual, em "
        "**60 dias**, cópia do comprovante de transferência assinado e datado, sob pena de responder **solidariamente** pelas **penalidades** e "
        "reincidências **até a data da comunicação**. Pela **Súmula 585 do STJ**, essa solidariedade **não abrange o IPVA** do período posterior "
        "à alienação."),

    h2("5. Licenciamento e CLA (arts. 130 a 135)"),
    bl("**Art. 130**: para transitar, todo veículo automotor, elétrico, articulado, reboque ou semirreboque deve ser **licenciado anualmente** "
       "pelo órgão estadual onde está registrado. Não se aplica a veículo de **uso bélico**. Mudando o domicílio, vale **durante o exercício** o "
       "licenciamento de origem.",
       "**Art. 131**: expede-se o **Certificado de Licenciamento Anual (CLA)**, físico e/ou digital. O **primeiro** licenciamento é feito "
       "**junto com o registro**. O veículo só é considerado licenciado com os **débitos quitados** (tributos, encargos, multas de trânsito e "
       "ambientais), independentemente da responsabilidade pelas infrações.",
       "**Art. 132**: veículos **novos** não estão sujeitos ao licenciamento no trajeto entre a **fábrica** e o Município de destino; o mesmo vale "
       "para **importados**, entre a **alfândega** e o destino.",
       "**Art. 133**: é obrigatório o **porte do CLA**, **dispensado** quando, na fiscalização, for possível **consultar o sistema "
       "informatizado**.",
       "**Art. 135**: veículos de **aluguel** de transporte de passageiros ou em serviço remunerado precisam de **autorização do poder "
       "concedente** para registro, licenciamento e placa de aluguel."),
    tb(["Infração ligada ao tema", "Natureza e medida"], [0.6, 0.4], [
        ("Conduzir veículo **não registrado e devidamente licenciado** (art. 230, V)", "**Gravíssima**; remoção do veículo"),
        ("Conduzir com **chassi, placa, lacre ou selo violado ou falsificado** (art. 230, I)", "**Gravíssima**; remoção"),
        ("Conduzir **sem qualquer das placas** (art. 230, IV)", "**Gravíssima**; remoção"),
        ("Conduzir **sem equipamento obrigatório** ou com ele ineficiente (art. 230, IX)", "**Grave**; retenção para regularização"),
        ("Conduzir com **tacógrafo** viciado ou defeituoso, quando exigido (art. 230, XIV)", "**Grave**; retenção"),
        ("Conduzir **sem os documentos de porte obrigatório** (art. 232)", "**Leve**; retenção até a apresentação"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Novo CRV**: transferência, mudança de **Município**, alteração de característica, mudança de **categoria**.",
       "**30 dias** para o comprador; **60 dias** para o vendedor comunicar; solidariedade só nas **penalidades** (não no IPVA).",
       "**Licenciamento**: anual, no Estado do registro; só com débitos quitados; CLA dispensado com consulta ao sistema.",
       "**Tacógrafo**: escolar, passageiros com **mais de 10 lugares**, carga com PBT **acima de 4.536 kg**.",
       "**AET**: excesso de peso ou dimensões, pelo órgão **rodoviário**, por viagem.",
       "**Transporte em carga**: só **sem linha regular de ônibus**, a título **precário**."),
]

QUIZ = quiz([
    ("C", "Quanto à espécie, a camioneta classifica-se como veículo misto.", "Art. 96, II, c."),
    ("E", "Os veículos de aprendizagem formam uma espécie de veículo, ao lado dos de passageiros e de carga.",
     "Aprendizagem é categoria, não espécie (art. 96, III)."),
    ("C", "É obrigatória a expedição de novo CRV quando o proprietário mudar o Município de domicílio ou residência.", "Art. 123, II."),
    ("E", "Na transferência de propriedade, o comprador tem sessenta dias para adotar as providências para a expedição do novo CRV.",
     "São 30 dias (art. 123, § 1º); 60 dias é o prazo do vendedor (art. 134)."),
    ("C", "Não será expedido novo CRV enquanto houver débitos de multas vinculados ao veículo, ainda que o atual proprietário não tenha sido "
     "o responsável pelas infrações.", "Art. 128."),
    ("E", "O licenciamento é feito a cada dois anos pelo órgão executivo de trânsito do Município onde o veículo circula.",
     "É anual, no órgão estadual ou do DF do registro (art. 130)."),
    ("C", "O primeiro licenciamento é feito simultaneamente ao registro do veículo.", "Art. 131, § 1º."),
    ("E", "O veículo novo, no trajeto entre a fábrica e o Município de destino, deve estar licenciado.",
     "Não está sujeito ao licenciamento nesse trajeto (art. 132)."),
    ("C", "Os veículos de carga com peso bruto total superior a 4.536 kg devem ter registrador instantâneo inalterável de velocidade e tempo.",
     "Art. 105, II."),
    ("E", "O registro e o licenciamento das carroças de tração animal seguem as normas do CONTRAN, a cargo do DETRAN.",
     "Seguem a legislação municipal (art. 129)."),
    ("C", "Em fiscalização na rodovia, o condutor não apresenta o CLA, mas o policial consegue verificar no sistema informatizado que o "
     "veículo está licenciado. Nesse caso, o porte do documento é dispensado.", "Art. 133, parágrafo único."),
    ("E", "Um condutor é abordado com veículo cujo licenciamento está vencido. A situação configura infração média, sanável com a simples "
     "apresentação do comprovante de pagamento do IPVA.", "Conduzir veículo não licenciado é infração gravíssima, com remoção (art. 230, V)."),
    ("C", "João vendeu seu carro e o comprador não fez a transferência em trinta dias. Se João comunicar a venda ao DETRAN dentro do prazo "
     "legal, não responderá pelas penalidades decorrentes de infrações posteriores à comunicação.", "Art. 134."),
    ("E", "O ex-proprietário que deixa de comunicar a venda ao DETRAN responde solidariamente também pelo IPVA dos exercícios posteriores à "
     "alienação.", "Súmula 585 do STJ: a solidariedade não abrange o IPVA posterior."),
    ("C", "Em região sem linha regular de ônibus, a autoridade com circunscrição sobre a via pode autorizar, a título precário, o transporte "
     "de trabalhadores na carroceria de caminhão, observadas as condições de segurança do CONTRAN.", "Art. 108."),
    ("E", "Um caminhão que excede as dimensões máximas pode circular em rodovia federal mediante autorização permanente concedida pelo "
     "DETRAN do Estado de registro.", "A AET é do órgão rodoviário com circunscrição sobre a via, com prazo certo, por viagem (art. 101)."),
    ("C", "Pela Lei 15.153/2025, a transferência de propriedade de veículo pode ser feita integralmente por meio eletrônico, com assinaturas "
     "eletrônicas qualificadas ou avançadas.", "Art. 123, § 4º."),
    ("E", "O proprietário pode trocar o motor de seu veículo por outro de maior potência sem qualquer autorização, bastando comunicar o fato no "
     "licenciamento seguinte.", "Modificação de característica exige prévia autorização (art. 98) e gera novo CRV (art. 123, III)."),
    ("C", "Os veículos utilizados em serviço reservado de segurança pública podem usar placas particulares.", "Art. 116 (Lei 14.599/2023)."),
    ("E", "Os veículos novos particulares de até sete passageiros estão isentos da inspeção de segurança veicular por dois anos.",
     "A isenção é de três anos; dois anos para os demais veículos novos (art. 104, §§ 6º e 7º)."),
], 20)

SOURCES = [
    "Código de Trânsito Brasileiro, arts. 96 a 135, 230 e 232, com as Leis 13.281/2016, 14.071/2020, 14.599/2023 e 15.153/2025.",
    "Súmula 585 do STJ.",
    SRC_A,
]
