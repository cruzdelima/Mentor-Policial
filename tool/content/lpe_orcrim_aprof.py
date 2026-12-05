# -- coding: utf-8 --
"""Legislação Penal Especial · Organizações criminosas (Lei 12.850/2013) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-06"

MATERIAL = material(
    "lpe-orcrim-02", "LPE", TOPIC, "aprofundado",
    "Organizações criminosas (Lei 12.850/2013)", "Legislação Penal Especial · Crime organizado",
    "lpe_organizacoes_criminosas_aprofundado", "LPE_Organizacoes_Criminosas_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 12.850/2013",
    ["Organizações", "criminosas"],
    ["Conceito e crime do art. 2º, obstrução (Lei 15.245/2025), facções da Lei Antifacção (15.358/2026), colaboração premiada,",
     "ação controlada, infiltração e demais meios de prova, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito", "4 pessoas, estrutura, divisão de tarefas, penas acima de 4 anos"),
     ("02", "Crime e aumentos", "art. 2º, comando, armas, funcionário público"),
     ("03", "Leis de 2025 e 2026", "obstrução, conspiração, facções e milícias"),
     ("04", "Colaboração premiada", "requisitos, benefícios, homologação e limites"),
     ("05", "Ação controlada e infiltração", "comunicação, autorização, prazos e responsabilidade"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 12.850/2013 (Organizações criminosas) — Legislação Penal Especial",
    "Base: Lei 12.850/2013 (com as Leis 13.964/2019 e 15.245/2025); Lei 15.358/2026; CP, arts. 288 e 288-A; STF, ADI 5508.", 130)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra os **números** (4 pessoas na orcrim, 3 na associação criminosa e na facção ultraviolenta; pena máxima **superior a 4 anos**), os "
         "**benefícios** da colaboração e quem pode **celebrá-la**, e as diferenças entre **ação controlada** (comunicação ao juiz) e **infiltração** "
         "(autorização judicial). Some as leis novas: **obstrução** de ações contra o crime organizado (2025) e a **Lei Antifacção** (2026)."),

    h2("1. Conceito (art. 1º, § 1º)"),
    key("Organização criminosa",
        "Associação de **4 ou mais pessoas**, **estruturalmente ordenada** e caracterizada pela **divisão de tarefas**, ainda que informalmente, com o "
        "objetivo de obter, direta ou indiretamente, **vantagem de qualquer natureza**, mediante a prática de infrações penais cujas **penas máximas "
        "sejam superiores a 4 anos**, ou que sejam de caráter **transnacional**."),
    tb(["Figura", "Requisitos", "Pena"], [0.3, 0.46, 0.24], [
        ("**Associação criminosa** (CP, art. 288)", "**3 ou mais** pessoas, para o fim específico de cometer **crimes**", "Reclusão 1 a 3 (aumenta até a "
         "metade se armada ou com criança)"),
        ("**Milícia privada** (CP, art. 288-A)", "Constituir, organizar, integrar, manter ou custear milícia, grupo ou esquadrão para praticar crimes do CP", "Reclusão 4 a 8"),
        ("**Organização criminosa** (Lei 12.850, art. 2º)", "**4 ou mais**, estrutura, divisão de tarefas, infrações com pena máxima **acima de 4 anos** ou "
         "transnacionais", "Reclusão **3 a 8** e multa"),
        ("**Facção / organização ultraviolenta** (Lei 15.358/2026)", "**3 ou mais** pessoas que empregam **violência, grave ameaça ou coação** para impor "
         "**controle territorial ou social**, intimidar ou atacar serviços essenciais", "Domínio social estruturado: **20 a 40**"),
    ]),
    p("A lei também se aplica às infrações previstas em **tratado** quando transnacionais e às **organizações terroristas** (§ 2º)."),

    h2("2. Crime e causas de aumento (art. 2º)"),
    bl("**Promover, constituir, financiar ou integrar**, pessoalmente ou por interposta pessoa, organização criminosa: **reclusão de 3 a 8 anos** e multa, "
       "**sem prejuízo** das penas correspondentes às demais infrações praticadas (concurso material).",
       "**§ 1º**: nas mesmas penas incorre quem **impede ou embaraça** a investigação de infração penal que envolva organização criminosa, salvo se o fato "
       "constituir crime mais grave (redação da Lei 15.245/2025).",
       "**§ 2º**: as penas **aumentam até a metade** se houver **emprego de arma de fogo** na atuação da organização.",
       "**§ 3º**: a pena é **agravada** para quem exerce o **comando**, individual ou coletivo, ainda que não pratique pessoalmente atos de execução.",
       "**§ 4º**: aumento de **1/6 a 2/3**: participação de **criança ou adolescente**; **concurso de funcionário público** que se valha do cargo; produto "
       "destinado ao **exterior**; conexão com **outras organizações** independentes; **transnacionalidade**.",
       "**§ 5º e § 6º**: o **funcionário público** pode ser **afastado cautelarmente**; a condenação com trânsito em julgado acarreta a **perda do cargo** e a "
       "**interdição** para função ou cargo público pelo prazo de **8 anos** subsequentes ao cumprimento da pena.",
       "**§ 7º**: havendo indícios de participação de **policial**, a **Corregedoria de Polícia** instaura inquérito e comunica ao MP.",
       "**§ 8º e § 9º**: líderes de organizações **armadas** iniciam a pena em **segurança máxima**; o condenado por integrar orcrim **não progride** nem "
       "obtém livramento se houver elementos de que **mantém o vínculo** associativo."),

    h2("3. Leis de 2025 e 2026"),
    bl("**Obstrução de ações contra o crime organizado** (art. 21-A, Lei 15.245/2025): **solicitar ou ordenar** a prática de **violência ou grave ameaça** "
       "contra agente público, advogado, colaborador, testemunha ou seus familiares, para obstruir atos de investigação ou processo contra organização "
       "criminosa: **reclusão de 4 a 12 anos** e multa, com início da pena em **presídio federal de segurança máxima**.",
       "**Conspiração para obstrução** (art. 21-B): **ajustarem-se duas ou mais pessoas** para o mesmo fim: mesmas penas.",
       "A Lei 15.245/2025 também incluiu no art. 288 do CP o § 2º (**solicitar ou contratar** integrante de associação criminosa para cometer crime) e "
       "ampliou a **proteção pessoal** a policiais, juízes e membros do MP e a seus familiares em situação de risco (Lei 12.694/2012).",
       "**Lei Antifacção** (Lei 15.358/2026): cria os crimes de **domínio social estruturado** e de **favorecimento** (hediondos), prevê inquérito de "
       "**90 e 270 dias**, preventiva para integrantes desses grupos (CPP, art. 313, V), pena **em dobro** no tráfico (Lei de Drogas, art. 40-A) e "
       "progressão de **75%** para o comando. Aplicam-se, nas investigações, os meios de prova da Lei 12.850/2013."),

    h2("4. Colaboração premiada (arts. 3º-A a 7º)"),
    bl("É **negócio jurídico processual** e **meio de obtenção de prova** (art. 3º-A), que pressupõe **utilidade e interesse públicos**.",
       "**Benefícios** (art. 4º): **perdão judicial**, **redução em até 2/3** da pena privativa de liberdade ou **substituição** por restritiva de direitos, "
       "desde que a colaboração seja **efetiva e voluntária** e resulte em: identificação dos coautores e partícipes; revelação da estrutura hierárquica; "
       "prevenção de infrações; **recuperação** do produto ou proveito; **localização da vítima** com integridade física preservada.",
       "**Não oferecimento da denúncia** (§ 4º): o MP pode deixar de denunciar se o colaborador **não for o líder** e for o **primeiro** a prestar efetiva "
       "colaboração, referente a infração de que não tinha conhecimento prévio.",
       "**Após a sentença**: redução até a **metade** ou progressão de regime ainda que ausentes os requisitos objetivos (§ 5º).",
       "O **juiz não participa** das negociações (§ 6º). Cabe a ele **homologar**, verificando **regularidade, legalidade, adequação** dos benefícios e "
       "**voluntariedade** (§ 7º).",
       "Podem celebrar: o **MP** e o **delegado de polícia** (este no inquérito, com manifestação do MP), segundo o STF (ADI 5508).",
       "O colaborador **renuncia**, na presença do defensor, ao **direito ao silêncio** e presta compromisso de dizer a verdade (§ 14).",
       "**Nenhuma** das seguintes medidas será decretada ou proferida **com fundamento apenas nas declarações do colaborador**: medidas cautelares reais ou "
       "pessoais; **recebimento** da denúncia ou queixa; **sentença condenatória** (§ 16).",
       "Direitos do colaborador (art. 5º): medidas de proteção, nome e imagem preservados, ser conduzido separadamente, cumprir pena em estabelecimento "
       "diverso dos demais corréus."),

    h2("5. Ação controlada, infiltração e outros meios"),
    tb(["Meio", "Regras"], [0.24, 0.76], [
        ("**Ação controlada** (art. 8º)", "**Retardar** a intervenção policial ou administrativa para que se concretize no momento mais eficaz à prova. Exige "
         "**prévia comunicação** ao juiz, que estabelece os limites e comunica o MP; acesso restrito aos autos até o fim da diligência. Se envolver outro "
         "país, só com cooperação das autoridades"),
        ("**Infiltração de agentes** (arts. 10 a 14)", "**Representação** do delegado (ouvido o MP) ou **requerimento** do MP, com **autorização judicial** "
         "circunstanciada, motivada e **sigilosa**. Cabe se houver indícios da infração e a prova **não puder ser produzida por outros meios**. Prazo de até "
         "**6 meses**, renováveis. O agente responde pelos **excessos**; não é punível o crime praticado na infiltração quando inexigível conduta diversa"),
        ("**Infiltração virtual** (art. 10-A)", "Na internet, para investigar os crimes da lei e conexos: até **6 meses** renováveis, sem exceder **720 dias**"),
        ("**Outros** (art. 3º)", "Captação ambiental; acesso a registros de ligações e dados cadastrais; interceptação telefônica e telemática; afastamento de "
         "sigilos financeiro, bancário e fiscal; cooperação entre órgãos"),
    ]),
    bl("O **delegado** e o **MP** têm acesso, **independentemente de autorização judicial**, apenas aos **dados cadastrais** do investigado que informem "
       "qualificação pessoal, filiação e endereço, mantidos pela Justiça Eleitoral, empresas telefônicas, instituições financeiras e provedores (art. 15).",
       "**Prazo da instrução** com réu **preso**: **120 dias**, prorrogáveis por decisão fundamentada (art. 22, parágrafo único).",
       "Crimes da investigação (arts. 18 a 21): **revelar a identidade** do colaborador; imputar falsamente fato a pessoa inocente sob pretexto de "
       "colaborar; descumprir sigilo; recusar ou omitir dados cadastrais requisitados."),

    h2("6. Como o Cebraspe cobra"),
    bl("Orcrim: 4 pessoas, estrutura, divisão de tarefas, pena máxima acima de 4 anos ou transnacional.",
       "Associação criminosa e facção ultraviolenta: 3 pessoas.",
       "Pena 3 a 8, em concurso com os demais crimes; perda do cargo e interdição por 8 anos.",
       "Colaboração: perdão, redução até 2/3 ou substituição; juiz não negocia; delegado pode celebrar.",
       "Ação controlada: comunicação prévia; infiltração: autorização judicial, 6 meses renováveis."),
]

QUIZ = quiz([
    ("C", "Considera-se organização criminosa a associação de 4 ou mais pessoas, estruturalmente ordenada e com divisão de tarefas, para a prática de "
     "infrações com penas máximas superiores a 4 anos ou de caráter transnacional.", "Art. 1º, § 1º."),
    ("E", "A organização criminosa exige, no mínimo, 3 integrantes.", "4 (3 é a associação criminosa)."),
    ("C", "O crime de integrar organização criminosa é punido com reclusão de 3 a 8 anos e multa, sem prejuízo das penas das demais infrações.", "Art. 2º."),
    ("E", "A organização criminosa pode visar exclusivamente à prática de infrações com pena máxima de 4 anos, desde que estruturada.",
     "Exige pena máxima superior a 4 anos ou transnacionalidade."),
    ("C", "A pena é agravada para quem exerce o comando da organização, ainda que não pratique pessoalmente atos de execução.", "§ 3º."),
    ("E", "A participação de adolescente na organização criminosa não interfere na pena.", "Aumento de 1/6 a 2/3 (§ 4º, I)."),
    ("C", "A condenação do funcionário público por integrar organização criminosa acarreta a interdição para cargo público pelo prazo de 8 anos "
     "subsequentes ao cumprimento da pena.", "§ 6º."),
    ("E", "Havendo indícios de participação de policial, o inquérito é instaurado pela própria unidade em que ele trabalha.", "Pela Corregedoria (§ 7º)."),
    ("C", "A Lei 15.245/2025 tipificou a obstrução de ações contra o crime organizado, punida com reclusão de 4 a 12 anos.", "Art. 21-A."),
    ("E", "A facção criminosa definida pela Lei 15.358/2026 exige, como a organização criminosa da Lei 12.850/2013, no mínimo 4 pessoas.",
     "Bastam 3 pessoas."),
    ("C", "A colaboração premiada é negócio jurídico processual e meio de obtenção de prova.", "Art. 3º-A."),
    ("E", "O juiz deve participar das negociações do acordo de colaboração premiada, para garantir sua legalidade.", "Não participa (§ 6º)."),
    ("C", "Segundo o STF, o delegado de polícia pode celebrar acordo de colaboração premiada no curso do inquérito.", "ADI 5508."),
    ("E", "A sentença condenatória pode fundamentar-se exclusivamente nas declarações do colaborador.", "§ 16."),
    ("C", "O MP pode deixar de oferecer denúncia se o colaborador não for o líder da organização e for o primeiro a prestar efetiva colaboração.", "§ 4º."),
    ("E", "A ação controlada na Lei 12.850/2013 depende de prévia autorização judicial.", "Basta comunicação prévia ao juiz (art. 8º, § 1º)."),
    ("C", "A infiltração de agentes depende de autorização judicial circunstanciada, motivada e sigilosa.", "Art. 10."),
    ("E", "A infiltração de agentes pode durar, no máximo, 6 meses, vedada qualquer renovação.", "Renovável, comprovada a necessidade."),
    ("C", "O delegado pode requisitar, independentemente de autorização judicial, os dados cadastrais do investigado que informem qualificação, filiação "
     "e endereço.", "Art. 15."),
    ("E", "O colaborador mantém o direito ao silêncio em relação aos fatos objeto do acordo.", "Renuncia, na presença do defensor (§ 14)."),
], 20)

SOURCES = ["Lei 12.850/2013 (com as Leis 13.964/2019 e 15.245/2025); Lei 15.358/2026; CP, arts. 288 e 288-A; Lei 12.694/2012; STF, ADI 5508.", SRC_A]
