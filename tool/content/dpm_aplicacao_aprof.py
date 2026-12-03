# -- coding: utf-8 --
"""Direito Penal Militar · Aplicação da lei penal militar — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-01"

MATERIAL = material(
    "dpm-aplicacao-02", "DPM", TOPIC, "aprofundado",
    "Aplicação da lei penal militar", "Direito Penal Militar · Parte Geral",
    "penal_militar_aplicacao_aprofundado", "Penal_Militar_Aplicacao_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 1º a 28",
    ["Aplicação da lei", "penal militar"],
    ["Legalidade, lei no tempo, tempo e lugar do crime, territorialidade, equiparações e",
     "conceito de superior, com 20 questões no estilo Cebraspe."],
    [("01", "Legalidade e lei no tempo", "abolitio, retroatividade benéfica e leis temporárias"),
     ("02", "Tempo e lugar do crime", "atividade e ubiquidade, com a regra dos omissivos"),
     ("03", "Territorialidade", "extraterritorialidade ampla, navios e aeronaves"),
     ("04", "Quem é militar", "militar, reserva, reformado e equiparações"),
     ("05", "Superior e tempo de guerra", "conceito de superior e aumento de pena"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Aplicação da lei penal militar — Direito Penal Militar",
    "Base: Código Penal Militar (Decreto-Lei 1.001/1969), arts. 1º a 28, com a redação da Lei 14.688/2023.", 80)

THEORY = [
    exam("Como estudar este material",
         "O CPM repete muitas regras do Código Penal comum, mas com **diferenças que a banca adora**: o **lugar do crime omissivo**, a "
         "**extraterritorialidade incondicionada** (aplica-se mesmo que o agente já tenha sido julgado no estrangeiro), a **equiparação** do "
         "militar da reserva empregado na administração militar e o **conceito de superior** reescrito pela **Lei 14.688/2023**."),

    h2("1. Legalidade e lei penal no tempo"),
    bl("**Legalidade** (art. 1º): **não há crime sem lei anterior** que o defina, **nem pena sem prévia cominação legal**.",
       "**Abolitio criminis** (art. 2º): ninguém pode ser punido por fato que lei posterior deixa de considerar crime, **cessando a execução e os "
       "efeitos penais** da sentença condenatória (redação da Lei 14.688/2023).",
       "**Retroatividade benéfica** (art. 2º, § 1º): a lei posterior que, de qualquer outro modo, favorece o agente aplica-se retroativamente, "
       "**ainda quando já tenha sobrevindo sentença condenatória irrecorrível**.",
       "**Apuração da maior benignidade** (art. 2º, § 2º): as leis anterior e posterior devem ser consideradas **separadamente**, cada qual no "
       "**conjunto de suas normas** aplicáveis ao fato. O CPM **veda a combinação** de leis (“lex tertia”).",
       "**Medidas de segurança** (art. 3º): regem-se pela lei vigente ao tempo da **sentença**, prevalecendo, se diversa, a lei vigente ao tempo "
       "da **execução**.",
       "**Lei excepcional ou temporária** (art. 4º): embora decorrido o período de duração ou cessadas as circunstâncias, aplica-se ao fato "
       "praticado durante sua vigência (**ultra-atividade**)."),

    h2("2. Tempo e lugar do crime"),
    tb(["Regra", "CPM", "Diferença em relação ao CP comum"], [0.2, 0.46, 0.34], [
        ("**Tempo** (art. 5º)", "Momento da **ação ou omissão**, ainda que outro seja o do resultado (**teoria da atividade**)", "Igual ao CP"),
        ("**Lugar** (art. 6º)", "Onde se desenvolveu a atividade criminosa, no todo ou em parte, ainda que sob forma de participação, **bem como** "
         "onde se produziu ou deveria produzir-se o resultado (**ubiquidade**)", "Igual ao CP para os crimes comissivos"),
        ("**Lugar do crime omissivo**", "O lugar em que **deveria realizar-se a ação omitida**", "O CP **não** tem essa regra específica"),
    ]),

    h2("3. Territorialidade e extraterritorialidade"),
    key("Art. 7º",
        "Aplica-se a lei penal militar, **sem prejuízo de convenções, tratados e regras de direito internacional**, ao crime cometido, **no todo "
        "ou em parte**, no território nacional **ou fora dele**, **ainda que, neste caso, o agente esteja sendo processado ou tenha sido julgado "
        "pela justiça estrangeira**. É a extraterritorialidade **incondicionada**: não há as condições do art. 7º, § 2º, do CP comum."),
    bl("Consideram-se **extensão do território nacional** as **aeronaves e os navios brasileiros**, onde quer que se encontrem, **sob comando "
       "militar ou militarmente utilizados ou ocupados por ordem legal de autoridade competente**, **ainda que de propriedade privada** "
       "(art. 7º, § 1º).",
       "Também se aplica a lei penal militar ao crime praticado a bordo de **aeronaves ou navios estrangeiros**, desde que em **lugar sujeito à "
       "administração militar**, e o crime atente contra as **instituições militares** (art. 7º, § 2º).",
       "Para o CPM, **navio** é **toda embarcação sob comando militar** (art. 7º, § 3º).",
       "**Pena cumprida no estrangeiro** (art. 8º): **atenua** a pena imposta no Brasil pelo mesmo crime, quando **diversas**, ou nela é "
       "**computada**, quando **idênticas**."),

    h2("4. Quem é militar para o CPM"),
    tb(["Situação", "Regra do CPM"], [0.3, 0.7], [
        ("**Militar** (art. 22)", "Quem, em tempo de paz ou de guerra, é **incorporado** ou **matriculado** em instituição militar para servir em posto, "
         "graduação ou sujeição à disciplina militar (redação da Lei 14.688/2023). Vale também para os **militares dos Estados** (PM e BM)"),
        ("**Reserva ou reformado empregado na administração militar** (art. 12)", "**Equipara-se ao militar da ativa**, para o efeito da aplicação da lei "
         "penal militar"),
        ("**Reserva ou reformado** em geral (art. 13)", "**Conserva as responsabilidades e prerrogativas** do posto ou graduação, para efeito da lei penal "
         "militar, quando pratica ou contra ele é praticado crime militar"),
        ("**Defeito de incorporação** (art. 14)", "**Não exclui** a aplicação da lei penal militar, **salvo** se alegado ou conhecido **antes** da prática do "
         "crime"),
        ("**Assemelhado** (antigo art. 21)", "Figura **revogada** pela Lei 14.688/2023"),
        ("**Estrangeiros**", "Os militares estrangeiros, quando em comissão ou estágio nas Forças Armadas, ficam sujeitos à lei penal militar brasileira, "
         "ressalvado o disposto em tratados (art. 11)"),
    ]),

    h2("5. Superior, crimes de guerra e outras regras"),
    key("Conceito de superior (art. 24, Lei 14.688/2023)",
        "Considera-se **superior** para fins do CPM: **I** – o militar que ocupa **nível hierárquico, posto ou graduação superiores**, conforme a "
        "**antiguidade**, nos termos do Estatuto dos Militares e das **leis que regulam as carreiras dos militares dos Estados e do DF**; **II** – o "
        "militar que, em virtude da **função**, exerce **autoridade sobre outro de igual posto ou graduação**. Quem está sujeito à autoridade nessas "
        "condições é o **inferior hierárquico**."),
    bl("**Crimes praticados em tempo de guerra** (art. 20): aos crimes praticados em tempo de guerra, **salvo disposição especial**, aplicam-se as "
       "penas cominadas para o tempo de paz, **com o aumento de um terço**.",
       "O **tempo de guerra** começa com a **declaração ou o reconhecimento** do estado de guerra, ou com o decreto de **mobilização**, se nele estiver "
       "compreendido aquele reconhecimento, e termina quando ordenada a **cessação das hostilidades** (art. 15).",
       "As regras gerais do CPM aplicam-se aos fatos incriminados por **lei penal militar especial**, se esta não dispuser de modo diverso (art. 17).",
       "Para efeitos penais, o **salário mínimo** é o **maior mensal vigente no país** ao tempo da sentença (art. 17).",
       "**Infrações disciplinares** não estão compreendidas no CPM: são reguladas nos **regulamentos disciplinares** (art. 19)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Lei no tempo**: abolitio cessa execução e efeitos penais; lei benéfica retroage **mesmo após o trânsito**; vedada a **combinação** de leis.",
       "**Omissivo**: lugar onde **deveria** realizar-se a ação omitida.",
       "**Extraterritorialidade**: aplica-se **mesmo que** o agente tenha sido **julgado no estrangeiro**; pena cumprida lá **atenua ou é computada**.",
       "**Navio**: toda embarcação sob **comando militar**, ainda que de propriedade privada.",
       "**Equiparação**: reserva ou reformado **empregado na administração militar** = militar da ativa.",
       "**Guerra**: penas do tempo de paz **aumentadas de 1/3**, salvo disposição especial."),
]

QUIZ = quiz([
    ("C", "Segundo o CPM, a lei posterior que de qualquer modo favorece o agente aplica-se retroativamente, ainda quando já tenha sobrevindo sentença condenatória irrecorrível.",
     "Art. 2º, § 1º."),
    ("E", "Para apurar a lei mais benigna, o CPM permite combinar os dispositivos mais favoráveis da lei anterior e da posterior.",
     "As leis são consideradas separadamente, cada qual no conjunto de suas normas (art. 2º, § 2º)."),
    ("C", "A lei excepcional ou temporária aplica-se ao fato praticado durante sua vigência, embora decorrido o período de sua duração.",
     "Art. 4º."),
    ("E", "As medidas de segurança regem-se sempre pela lei vigente ao tempo do fato.",
     "Pela lei da sentença, prevalecendo, se diversa, a da execução (art. 3º)."),
    ("C", "O CPM adota a teoria da atividade quanto ao tempo do crime.",
     "Art. 5º."),
    ("E", "Nos crimes omissivos, o CPM considera praticado o crime no lugar em que o agente se encontrava ao omitir-se.",
     "Considera-se o lugar em que deveria realizar-se a ação omitida (art. 6º)."),
    ("C", "A lei penal militar aplica-se ao crime cometido fora do território nacional, ainda que o agente esteja sendo processado ou já tenha sido julgado pela justiça estrangeira.",
     "Art. 7º."),
    ("E", "A extraterritorialidade da lei penal militar depende da entrada do agente no território nacional.",
     "É incondicionada; não há as condições do CP comum."),
    ("C", "Navios e aeronaves sob comando militar consideram-se extensão do território nacional, ainda que de propriedade privada.",
     "Art. 7º, § 1º."),
    ("E", "Para o CPM, navio é apenas a embarcação de propriedade das Forças Armadas.",
     "É toda embarcação sob comando militar (art. 7º, § 3º)."),
    ("C", "A pena cumprida no estrangeiro atenua a imposta no Brasil pelo mesmo crime, quando diversas, ou nela é computada, quando idênticas.",
     "Art. 8º."),
    ("E", "O militar da reserva empregado na administração militar é equiparado ao civil para a aplicação da lei penal militar.",
     "É equiparado ao militar da ativa (art. 12)."),
    ("C", "O militar reformado conserva as responsabilidades e prerrogativas do posto ou graduação quando pratica crime militar.",
     "Art. 13."),
    ("E", "O defeito do ato de incorporação sempre exclui a aplicação da lei penal militar.",
     "Só exclui se alegado ou conhecido antes da prática do crime (art. 14)."),
    ("C", "A Lei 14.688/2023 revogou a figura do assemelhado no CPM.",
     "Art. 21 revogado."),
    ("E", "Para o CPM, superior é exclusivamente o militar de posto ou graduação mais elevado.",
     "Também o que, pela função, exerce autoridade sobre outro de igual posto ou graduação (art. 24, II)."),
    ("C", "A definição de superior do CPM considera também as leis que regulam as carreiras dos militares dos Estados.",
     "Art. 24, I, com a redação da Lei 14.688/2023."),
    ("E", "Aos crimes praticados em tempo de guerra, salvo disposição especial, aplicam-se as penas do tempo de paz aumentadas da metade.",
     "O aumento é de um terço (art. 20)."),
    ("C", "As infrações disciplinares não estão compreendidas no CPM, sendo reguladas em regulamentos próprios.",
     "Art. 19."),
    ("E", "Para efeitos penais, o CPM considera salário mínimo o menor valor vigente no país ao tempo do fato.",
     "É o maior mensal vigente no país ao tempo da sentença (art. 17)."),
], 20)

SOURCES = ["Código Penal Militar (Decreto-Lei 1.001/1969), arts. 1º a 28, com a redação da Lei 14.688/2023.", SRC_A]
