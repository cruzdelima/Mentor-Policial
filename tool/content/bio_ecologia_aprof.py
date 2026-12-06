# -- coding: utf-8 --
"""Biologia · Ecologia e ciências ambientais — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:ecologia-e-ciencias-ambientais"

MATERIAL = material(
    "bio-ecologia-02", "BIO", TOPIC, "aprofundado",
    "Ecologia e ciências ambientais", "Biologia · Ecologia",
    "biologia_ecologia_aprofundado", "Biologia_Ecologia_Ciencias_Ambientais_APROFUNDADO.pdf",
    "Biologia  ·  Ecologia",
    ["Ecologia e ciências", "ambientais"],
    ["Conceitos ecológicos, cadeias e teias, fluxo de energia, ciclos biogeoquímicos, relações ecológicas, populações e",
     "sucessão, biomas brasileiros, problemas ambientais, saneamento e legislação ambiental, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos", "ecossistema, habitat e nicho"),
     ("02", "Energia e matéria", "cadeias, teias, pirâmides e ciclos"),
     ("03", "Relações e populações", "interações, dinâmica e sucessão"),
     ("04", "Biomas brasileiros", "Amazônia, Cerrado, Caatinga, Mata Atlântica, Pantanal e Pampa"),
     ("05", "Problemas ambientais", "clima, desmatamento, poluição e microplásticos"),
     ("06", "Conservação e legislação", "saneamento, unidades de conservação e leis"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ecologia e ciências ambientais — Biologia",
    "Base: biologia do ensino médio; IBGE (biomas); CF, art. 225; Leis 9.605/1998, 9.985/2000, 12.305/2010, 12.651/2012 e 14.026/2020.", 110)

THEORY = [
    exam("Como estudar este material",
         "Os itens mais cobrados: **habitat** (onde vive) x **nicho** (como vive), a perda de energia em cada **nível trófico** (cerca de 10% passa adiante), o "
         "**ciclo do carbono e do nitrogênio**, as **relações ecológicas** (harmônicas e desarmônicas), as características dos **biomas** e as causas do **efeito "
         "estufa** e da **eutrofização**. Pernambuco tem **Mata Atlântica** e **Caatinga**."),

    h2("1. Conceitos"),
    bl("**População**: indivíduos da **mesma espécie** numa área. **Comunidade** (biocenose): **populações de espécies diferentes**. **Ecossistema**: comunidade "
       "+ **fatores abióticos** (luz, água, temperatura, solo). **Biosfera**: o conjunto dos ecossistemas.",
       "**Habitat**: o **lugar** onde a espécie vive (o “endereço”). **Nicho ecológico**: o **modo de vida** (o que come, quando, como se reproduz; a “profissão”).",
       "Duas espécies com o **mesmo nicho** no mesmo lugar entram em **competição** e uma tende a excluir a outra."),

    h2("2. Energia e matéria"),
    bl("**Produtores** (autótrofos: plantas, algas) → **consumidores** primários (herbívoros), secundários, terciários → **decompositores** (bactérias e fungos), "
       "que devolvem os nutrientes ao ambiente.",
       "**Cadeia alimentar**: sequência linear; **teia alimentar**: várias cadeias interligadas (mais estável).",
       "**Fluxo de energia** é **unidirecional** e **diminui** a cada nível: apenas cerca de **10%** passa ao nível seguinte (o resto é gasto na respiração e "
       "perdido como calor). Por isso as cadeias são curtas. A **matéria**, ao contrário, **circula** (ciclos).",
       "**Pirâmide de energia**: nunca invertida. Pirâmides de **números** e de **biomassa** podem ser invertidas (uma árvore com muitos insetos).",
       "**Bioacumulação** (magnificação trófica): substâncias não degradáveis (mercúrio, DDT) **acumulam-se** e atingem concentrações **maiores** nos **últimos "
       "níveis** da cadeia."),
    tb(["Ciclo", "Pontos-chave"], [0.2, 0.8], [
        ("**Carbono**", "Fotossíntese **retira** CO2 do ar; respiração, decomposição e **queima de combustíveis fósseis e de florestas** **devolvem**"),
        ("**Nitrogênio**", "O N2 do ar só é usado após **fixação** por bactérias (como as das raízes de **leguminosas**, em simbiose) → amônia → **nitrificação** "
         "(nitritos, nitratos) → absorção pelas plantas; **desnitrificação** devolve N2 ao ar"),
        ("**Água**", "Evaporação, transpiração, condensação, precipitação, infiltração e escoamento"),
    ]),

    h2("3. Relações ecológicas, populações e sucessão"),
    tb(["Relação", "Tipo", "Exemplo"], [0.22, 0.28, 0.5], [
        ("**Mutualismo**", "Harmônica, obrigatória", "Liquens (alga + fungo); bactérias fixadoras e leguminosas"),
        ("**Protocooperação**", "Harmônica, não obrigatória", "Pássaro-palito e crocodilo"),
        ("**Comensalismo**", "Harmônica (um ganha, outro indiferente)", "Rêmora e tubarão"),
        ("**Inquilinismo**", "Harmônica", "Bromélias e orquídeas (epífitas) sobre árvores"),
        ("**Predação**", "Desarmônica", "Onça e capivara"),
        ("**Parasitismo**", "Desarmônica", "Carrapato, lombriga, vírus"),
        ("**Competição**", "Desarmônica (intra ou interespecífica)", "Disputa por alimento ou território"),
        ("**Amensalismo**", "Desarmônica", "Fungo que produz antibiótico"),
    ]),
    bl("**Dinâmica de populações**: crescimento por **natalidade** e **imigração**; redução por **mortalidade** e **emigração**. A **resistência do meio** "
       "(predadores, doenças, falta de recursos) limita o crescimento à **capacidade de suporte**.",
       "**Sucessão ecológica**: ocupação gradual de uma área. **Primária**: em local **nunca habitado** (rocha nua; pioneiros como **liquens**). **Secundária**: em "
       "área antes ocupada (após incêndio ou desmatamento). Tende a uma **comunidade clímax**, com maior biodiversidade e biomassa."),

    h2("4. Biomas brasileiros"),
    tb(["Bioma", "Características"], [0.2, 0.8], [
        ("**Amazônia**", "Maior bioma do país; floresta úmida, alta biodiversidade, solos pobres; ameaçada por desmatamento e queimadas"),
        ("**Cerrado**", "Savana; árvores tortuosas de casca grossa (adaptadas ao **fogo**); “berço das águas”; muito ocupado pelo agronegócio"),
        ("**Caatinga**", "**Exclusivamente brasileira**; clima semiárido; plantas **xerófitas** (cactos, folhas reduzidas ou espinhos, perda de folhas na seca)"),
        ("**Mata Atlântica**", "Floresta úmida costeira; **mais devastada** (restam poucos remanescentes); alta biodiversidade e endemismo"),
        ("**Pantanal**", "Maior planície alagável; ciclos de cheia e seca; grande concentração de fauna"),
        ("**Pampa**", "Campos do Rio Grande do Sul; vegetação rasteira; pecuária"),
    ]),

    h2("5. Problemas ambientais"),
    bl("**Efeito estufa**: fenômeno **natural** essencial à vida; a **intensificação** por gases como **CO2** (combustíveis fósseis, desmatamento), **metano** "
       "(gado, aterros) e óxido nitroso provoca o **aquecimento global** e as **mudanças climáticas** (eventos extremos, elevação do nível do mar).",
       "**Camada de ozônio** (outro fenômeno): filtra radiação **ultravioleta**; foi destruída por **CFCs**, hoje controlados pelo Protocolo de Montreal.",
       "**Desmatamento e queimadas**: perda de biodiversidade, emissão de CO2, **erosão** e **assoreamento** de rios.",
       "**Poluição**: do ar (inversão térmica nas cidades, chuva ácida), da água (esgoto, **eutrofização**), do solo (lixões, agrotóxicos). **Microplásticos**: "
       "fragmentos de plástico menores que 5 mm, presentes em oceanos, alimentos e até no corpo humano.",
       "**Espécies exóticas invasoras** e a **caça e tráfico** de animais silvestres também ameaçam a biodiversidade."),
    trap("Pegadinha: efeito estufa x camada de ozônio",
         "**Efeito estufa** é a retenção de **calor** (infravermelho) por gases como o CO2; sua intensificação causa **aquecimento**. O **buraco na camada de "
         "ozônio** deixa passar mais **ultravioleta** (câncer de pele) e foi causado sobretudo por **CFCs**. São problemas **diferentes**."),

    h2("6. Conservação, saneamento e legislação"),
    bl("**Serviços ecossistêmicos**: benefícios que a natureza presta (polinização, regulação do clima, água limpa, controle de erosão).",
       "**Recuperação**: reflorestamento com espécies nativas, corredores ecológicos, recuperação de matas ciliares; **tecnologias ambientais**: energia solar e "
       "eólica, tratamento de efluentes, reciclagem, compostagem.",
       "**Saneamento básico**: abastecimento de água, **esgotamento sanitário**, manejo de **resíduos sólidos** e drenagem de águas pluviais. O **novo marco do "
       "saneamento** (Lei 14.026/2020) fixa a meta de universalização até **2033** (99% com água e 90% com coleta e tratamento de esgoto).",
       "**Constituição, art. 225**: todos têm direito ao **meio ambiente ecologicamente equilibrado**, bem de uso comum do povo, cabendo ao poder público e à "
       "coletividade defendê-lo para as presentes e futuras gerações.",
       "**Leis**: **9.605/1998** (crimes e infrações ambientais); **9.985/2000** (SNUC: unidades de **proteção integral**, como parques e reservas biológicas, e de "
       "**uso sustentável**, como APAs e reservas extrativistas); **12.305/2010** (Política Nacional de Resíduos Sólidos: fim dos lixões, logística reversa); "
       "**12.651/2012** (Código Florestal: **Áreas de Preservação Permanente**, como matas ciliares, e **Reserva Legal**)."),

    h2("7. Como o Cebraspe cobra"),
    bl("Habitat = **endereço**; nicho = **profissão**.",
       "Energia: **unidirecional**, cerca de **10%** passa adiante; matéria **circula**.",
       "Bioacumulação: maior no **topo** da cadeia.",
       "Fixação do N2: **bactérias** (leguminosas).",
       "Caatinga: **só no Brasil**; Mata Atlântica: **mais devastada**.",
       "Efeito estufa ≠ camada de ozônio; Código Florestal: **APP** e **Reserva Legal**."),
]

QUIZ = quiz([
    ("C", "Ecossistema é o conjunto formado pela comunidade e pelos fatores abióticos do ambiente.", "Bióticos + abióticos."),
    ("E", "Nicho ecológico corresponde ao local físico onde a espécie vive.", "Isso é habitat; nicho é o modo de vida."),
    ("C", "Os decompositores devolvem ao ambiente os nutrientes da matéria orgânica.", "Bactérias e fungos."),
    ("C", "Em uma cadeia alimentar, a quantidade de energia disponível diminui a cada nível trófico.", "≈ 10% passa adiante."),
    ("E", "A pirâmide de energia pode ser invertida.", "Nunca é invertida."),
    ("C", "Substâncias não biodegradáveis tendem a se acumular em maiores concentrações nos últimos níveis tróficos.", "Magnificação trófica."),
    ("C", "A fotossíntese retira gás carbônico da atmosfera.", "Ciclo do carbono."),
    ("E", "As plantas absorvem diretamente o nitrogênio gasoso (N2) do ar.", "Dependem da fixação por bactérias."),
    ("C", "A associação entre leguminosas e bactérias fixadoras de nitrogênio é um mutualismo.", "Benefício mútuo."),
    ("E", "O parasitismo é uma relação ecológica harmônica.", "Desarmônica."),
    ("C", "Bromélias que vivem sobre árvores, sem prejudicá-las, exemplificam o inquilinismo.", "Epífitas."),
    ("C", "A sucessão primária ocorre em locais nunca habitados, como a rocha nua.", "Liquens pioneiros."),
    ("E", "A sucessão ecológica após um incêndio florestal é classificada como primária.", "Secundária."),
    ("C", "A Caatinga é um bioma exclusivamente brasileiro.", "Semiárido."),
    ("E", "O Pantanal é o bioma brasileiro mais devastado e com menor área remanescente.", "É a Mata Atlântica."),
    ("C", "As árvores do Cerrado apresentam adaptações ao fogo, como casca grossa.", "Savana."),
    ("C", "A intensificação do efeito estufa está associada à emissão de gás carbônico e metano.", "Aquecimento global."),
    ("E", "O buraco na camada de ozônio é a principal causa do efeito estufa.", "São fenômenos diferentes."),
    ("C", "Segundo o Código Florestal, matas ciliares são Áreas de Preservação Permanente.", "Lei 12.651/2012."),
    ("E", "No SNUC, as Áreas de Proteção Ambiental (APAs) pertencem ao grupo de proteção integral.", "Uso sustentável."),
], 20)

SOURCES = ["BRASIL. CF, art. 225; Leis 9.605/1998, 9.985/2000, 12.305/2010, 12.651/2012 e 14.026/2020.", "IBGE. Biomas e sistema costeiro-marinho do Brasil.",
           "AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", SRC_A]
