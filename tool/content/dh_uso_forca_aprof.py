# -- coding: utf-8 --
"""Direitos Humanos · Uso da força: Lei 13.060/2014, Decreto 12.341/2024 e princípios da ONU — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-08"

MATERIAL = material(
    "dh-uso-forca-02", "DH", TOPIC, "aprofundado",
    "Uso da força: Lei 13.060/2014 e princípios da ONU", "Direitos Humanos · Atividade policial",
    "direitos_humanos_uso_forca_aprofundado", "Direitos_Humanos_Uso_da_Forca_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Uso da força",
    ["Uso da força", "na atividade policial"],
    ["Código de Conduta da ONU (1979), Princípios Básicos de Havana (1990), Lei 13.060/2014",
     "e Decreto 12.341/2024, com 20 questões no estilo Cebraspe."],
    [("01", "Código de Conduta (1979)", "os oito artigos para encarregados da aplicação da lei"),
     ("02", "Princípios Básicos (1990)", "uso diferenciado da força e quando usar arma de fogo"),
     ("03", "Lei 13.060/2014", "princípios, vedações, instrumentos de menor potencial e socorro"),
     ("04", "Decreto 12.341/2024", "sete princípios, gradação, relatórios e comitê de monitoramento"),
     ("05", "Ordens e responsabilidade", "ordem ilegal, superiores e reuniões"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Uso da força: Lei 13.060/14 e princípios da ONU — Direitos Humanos",
    "Base: Código de Conduta para os Encarregados da Aplicação da Lei (ONU, 1979); Princípios Básicos sobre o Uso da Força e Armas de Fogo (1990); "
    "Lei 13.060/2014; Decreto 12.341/2024.", 90)

THEORY = [
    exam("Como estudar este material",
         "Tema de **prática policial**. A banca cobra: os **princípios** (legalidade, necessidade, proporcionalidade, razoabilidade; o Decreto de 2024 "
         "acrescenta **precaução, responsabilização e não discriminação**), as duas **vedações** ao uso de arma de fogo da Lei 13.060 (**fuga "
         "desarmada** e **furar bloqueio**), o dever de **socorro** e as hipóteses do **Princípio 9** da ONU para uso de arma de fogo."),

    h2("1. Código de Conduta para os Encarregados da Aplicação da Lei (ONU, 1979)"),
    bl("Adotado pela **Assembleia Geral da ONU** pela **Resolução 34/169**, de **1979**; tem **8 artigos** e natureza de **recomendação** (soft law).",
       "**Encarregados da aplicação da lei** são todos os agentes, nomeados ou eleitos, que exercem **poderes policiais**, especialmente de **prisão "
       "ou detenção**, incluindo militares quando exercem tais poderes."),
    tb(["Artigo", "Dever"], [0.12, 0.88], [
        ("**1º**", "Cumprir sempre o **dever** imposto por lei, servindo a comunidade e protegendo todas as pessoas contra atos ilegais"),
        ("**2º**", "**Respeitar e proteger a dignidade humana** e os direitos humanos de todas as pessoas"),
        ("**3º**", "Empregar a força **somente quando estritamente necessária** e **na medida exigida** para o cumprimento do dever"),
        ("**4º**", "Manter **sigilo** sobre assuntos confidenciais, salvo se o cumprimento do dever ou a justiça exigirem o contrário"),
        ("**5º**", "Não infligir, instigar ou tolerar **tortura**; **nem ordem superior nem circunstância excepcional** (guerra, emergência) a "
         "justificam"),
        ("**6º**", "Assegurar a **proteção da saúde** das pessoas sob sua guarda e prestar **cuidados médicos** imediatos quando necessário"),
        ("**7º**", "Não cometer **atos de corrupção** e opor-se rigorosamente a eles"),
        ("**8º**", "Respeitar a lei e o Código, prevenir e **opor-se a violações** e comunicá-las aos superiores ou a autoridades de controle"),
    ]),

    h2("2. Princípios Básicos sobre o Uso da Força e Armas de Fogo (ONU, 1990)"),
    bl("Adotados no **8º Congresso das Nações Unidas sobre Prevenção do Crime**, em **Havana**, em **1990**; são **26 princípios** (**PBUFAF**).",
       "Os governos devem dotar os agentes de **variados tipos de armas e munições**, inclusive **armas incapacitantes não letais**, e de "
       "**equipamentos de proteção** (escudos, capacetes, coletes), para permitir o **uso diferenciado da força** (Princípio 2).",
       "Os agentes devem, na medida do possível, recorrer a **meios não violentos** antes de usar a força e armas de fogo (Princípio 4).",
       "Quando o uso for inevitável, devem agir com **moderação** e em **proporção à gravidade** do delito, **minimizar danos**, assegurar **assistência "
       "médica** aos feridos o mais rápido possível e **comunicar a família** (Princípio 5)."),
    key("Quando usar arma de fogo (Princípio 9)",
        "Os agentes **não usarão armas de fogo contra pessoas**, exceto: em **legítima defesa** própria ou de outrem contra **ameaça iminente de "
        "morte ou ferimento grave**; para **impedir crime particularmente grave** que envolva séria ameaça à vida; para **prender** pessoa que "
        "represente esse perigo e **resista** à autoridade; ou para **impedir sua fuga**; e **somente quando medidas menos extremas forem "
        "insuficientes**. O uso **letal intencional** só é admitido quando **estritamente inevitável para proteger a vida**."),
    bl("Antes de atirar, o agente deve **identificar-se** como tal e dar **aviso claro** da intenção de usar a arma, com **tempo suficiente** para o "
       "aviso ser atendido, salvo se isso o colocar em risco, criar risco de morte a terceiros ou for **claramente inadequado** (Princípio 10).",
       "Em **reuniões ilegais mas não violentas**, evitar a força ou, se impossível, usá-la no **mínimo necessário**; em reuniões **violentas**, "
       "armas de fogo só nas condições do Princípio 9 (Princípios 13 e 14).",
       "**Seleção** por qualidades morais, psicológicas e físicas; **treinamento** contínuo, com ênfase em ética, direitos humanos, negociação e "
       "mediação; **apoio psicológico** aos agentes envolvidos em uso de força (Princípios 18 a 21).",
       "Lesão ou morte devem gerar **relatório** imediato às autoridades e **revisão** administrativa ou judicial (Princípio 22)."),

    h2("3. Lei 13.060/2014"),
    bl("Disciplina o uso dos **instrumentos de menor potencial ofensivo** pelos **agentes de segurança pública** em todo o território nacional.",
       "Os órgãos de segurança pública devem **priorizar** o uso desses instrumentos, **desde que** seu uso **não coloque em risco** a integridade "
       "física ou psíquica dos policiais (art. 2º)."),
    key("Princípios e vedações (art. 2º)",
        "O uso dos instrumentos obedece aos princípios da **legalidade, necessidade, razoabilidade e proporcionalidade**. **Não é legítimo** o uso de "
        "**arma de fogo**: **I** – contra **pessoa em fuga** que esteja **desarmada** ou que **não represente risco imediato** de morte ou de lesão "
        "aos agentes de segurança pública ou a terceiros; **II** – contra **veículo** que desrespeite **bloqueio policial** em via pública, **exceto** "
        "quando o ato represente **risco de morte ou lesão** aos agentes ou a terceiros."),
    tb(["Regra", "Lei 13.060/2014"], [0.3, 0.7], [
        ("Formação (art. 3º)", "Os cursos de formação e capacitação incluirão conteúdo que habilite ao uso dos instrumentos de menor potencial ofensivo"),
        ("Conceito (art. 4º)", "Instrumentos de menor potencial ofensivo são os **projetados especificamente** para, com **baixa probabilidade de causar "
         "mortes ou lesões permanentes**, **conter, debilitar ou incapacitar temporariamente** pessoas"),
        ("Fornecimento (art. 5º)", "O poder público deve fornecer a **todo agente** pelo menos **2 instrumentos** de menor potencial ofensivo e os "
         "**equipamentos de proteção** necessários"),
        ("Socorro (art. 6º)", "Sempre que do uso da força resultar **lesão ou morte**, devem ser assegurados a **imediata assistência e socorro médico** "
         "aos feridos e a **comunicação** do ocorrido à **família** ou à pessoa por ele indicada"),
    ]),
    trap("Pegadinha: menor potencial não é não letal",
         "A lei fala em **menor potencial ofensivo** (baixa probabilidade de morte ou lesão permanente), e **não** em instrumento “não letal”. "
         "Exemplos: **espargidor de agente químico**, **arma de condução elétrica** e munição de **impacto controlado**."),

    h2("4. Decreto 12.341/2024"),
    bl("Regulamenta a Lei 13.060/2014 para disciplinar o uso da força e dos instrumentos de menor potencial ofensivo pelos **profissionais de "
       "segurança pública**; foi complementado pela **Portaria MJSP 855/2025**."),
    tb(["Princípios gerais do uso da força (art. 2º)", ""], [0.5, 0.5], [
        ("**Legalidade**: objetivo legal e meios legais", "**Razoabilidade**"),
        ("**Precaução**: planejar para evitar ou minimizar a força", "**Responsabilização** pelo uso indevido, com devido processo"),
        ("**Necessidade**: meio menos gravoso, quando suficiente", "**Não discriminação**"),
        ("**Proporcionalidade**: nível de força compatível com a ameaça", "—"),
    ]),
    bl("A força deve ser aplicada de forma **diferenciada e gradual**, conforme a ameaça real ou potencial; **comunicação, negociação e técnicas de "
       "desescalada** têm prioridade, e a **arma de fogo** é **medida de último recurso** (art. 3º).",
       "Repete as duas vedações da Lei 13.060 (**fuga desarmada** sem risco imediato e **veículo** que fura bloqueio sem risco) e exige **relatório "
       "detalhado** sempre que o uso da força causar **lesão ou morte**.",
       "Armas de fogo e instrumentos de menor potencial só podem ser usados por profissionais **devidamente habilitados**; a **capacitação** sobre uso "
       "da força é **anual** e obrigatória, durante a jornada.",
       "Os órgãos devem fornecer a cada profissional em serviço **equipamentos de proteção** e pelo menos **2 instrumentos** de menor potencial "
       "ofensivo, e oferecer **apoio à saúde mental** após ocorrências de alto risco.",
       "Cria o **Comitê Nacional de Monitoramento do Uso da Força**, com participação da sociedade civil; os repasses do **Fundo Nacional de "
       "Segurança Pública** e do **Fundo Penitenciário** para ações de uso da força ficam **condicionados** ao cumprimento da Lei e do Decreto."),

    h2("5. Ordens superiores e responsabilidade"),
    bl("Os superiores hierárquicos respondem se sabiam, ou deviam saber, que seus subordinados recorreram ao **uso ilícito** da força e não adotaram "
       "as medidas ao seu alcance para impedir ou reprimir (Princípio 24).",
       "Não se pune o agente que, em respeito ao Código de Conduta e aos Princípios, **se recusa a cumprir ordem ilegal** de usar força ou arma de "
       "fogo, ou que **denuncia** esse uso (Princípio 25).",
       "A **obediência a ordens superiores** **não** serve de defesa se o agente sabia que a ordem de usar força que resultou em morte ou lesão grave "
       "era **manifestamente ilegal** e teve oportunidade razoável de **recusar-se** (Princípio 26).",
       "A **Lei 14.751/2023** (Lei Orgânica das PMs e CBMs) adota como diretriz o **uso racional da força** e o **uso progressivo dos meios**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Código de Conduta (1979)**: força só quando **estritamente necessária** e na medida exigida (art. 3º).",
       "**PBUFAF (1990, Havana)**: arma de fogo só contra **ameaça iminente** de morte ou ferimento grave, e quando meios menos extremos forem "
       "**insuficientes**; **identificar-se e advertir**.",
       "**Lei 13.060**: legalidade, necessidade, razoabilidade e proporcionalidade; vedada arma de fogo contra **fuga desarmada** e contra veículo que "
       "**fura bloqueio**, salvo risco; **2 instrumentos** por agente; **socorro** e aviso à **família**.",
       "**Decreto 12.341**: + **precaução, responsabilização e não discriminação**; arma de fogo como **último recurso**.",
       "**Ordem manifestamente ilegal** não exime o agente."),
]

QUIZ = quiz([
    ("C", "Pelo Código de Conduta da ONU para os Encarregados da Aplicação da Lei, a força só deve ser empregada quando estritamente necessária e na medida exigida para o cumprimento do dever.",
     "Art. 3º."),
    ("E", "O Código de Conduta admite a tortura quando houver ordem superior expressa em situação de guerra.",
     "Nem ordem superior nem circunstância excepcional justificam a tortura (art. 5º)."),
    ("C", "Segundo o Código de Conduta, os encarregados da aplicação da lei devem assegurar a proteção da saúde das pessoas sob sua guarda.",
     "Art. 6º."),
    ("E", "Os Princípios Básicos sobre o Uso da Força e Armas de Fogo foram adotados em Genebra, em 1979.",
     "Foram adotados em Havana, em 1990; o Código de Conduta é de 1979."),
    ("C", "Os Princípios Básicos recomendam que os governos forneçam aos agentes armas incapacitantes não letais e equipamentos de proteção, para permitir o uso diferenciado da força.",
     "Princípio 2."),
    ("E", "Segundo os Princípios Básicos, o agente pode usar arma de fogo para prender qualquer suspeito que resista à prisão.",
     "Só se a pessoa representar ameaça iminente de morte ou ferimento grave e meios menos extremos forem insuficientes (Princípio 9)."),
    ("C", "O uso letal intencional de armas de fogo só é admitido quando estritamente inevitável para proteger a vida.",
     "Princípio 9."),
    ("E", "O agente não precisa identificar-se nem advertir antes de usar arma de fogo, em nenhuma hipótese.",
     "Deve identificar-se e advertir, salvo se isso o colocar em risco ou for claramente inadequado (Princípio 10)."),
    ("C", "A Lei 13.060/2014 estabelece que os órgãos de segurança pública devem priorizar a utilização dos instrumentos de menor potencial ofensivo, desde que não coloquem em risco a integridade dos policiais.",
     "Art. 2º."),
    ("E", "Entre os princípios expressos no art. 2º da Lei 13.060/2014 está o da eficiência.",
     "São legalidade, necessidade, razoabilidade e proporcionalidade."),
    ("C", "Não é legítimo o uso de arma de fogo contra pessoa em fuga que esteja desarmada ou que não represente risco imediato de morte ou lesão.",
     "Art. 2º, parágrafo único, I."),
    ("E", "O uso de arma de fogo contra veículo que desrespeite bloqueio policial é sempre ilegítimo.",
     "É legítimo quando o ato representar risco de morte ou lesão aos agentes ou a terceiros (art. 2º, parágrafo único, II)."),
    ("C", "Instrumentos de menor potencial ofensivo são os projetados para, com baixa probabilidade de causar mortes ou lesões permanentes, conter, debilitar ou incapacitar temporariamente pessoas.",
     "Art. 4º."),
    ("E", "O poder público deve fornecer a cada agente de segurança pública ao menos um instrumento de menor potencial ofensivo.",
     "Pelo menos dois (art. 5º)."),
    ("C", "Sempre que do uso da força resultar lesão ou morte, deve ser assegurada a imediata prestação de socorro médico e a comunicação do ocorrido à família ou à pessoa indicada.",
     "Art. 6º."),
    ("E", "O Decreto 12.341/2024 revogou a Lei 13.060/2014.",
     "O Decreto regulamenta a Lei 13.060/2014."),
    ("C", "A precaução e a não discriminação estão entre os princípios gerais do uso da força no Decreto 12.341/2024.",
     "Art. 2º, ao lado de legalidade, necessidade, proporcionalidade, razoabilidade e responsabilização."),
    ("E", "Pelo Decreto 12.341/2024, a arma de fogo é o primeiro recurso diante de qualquer resistência.",
     "É medida de último recurso; priorizam-se comunicação, negociação e desescalada (art. 3º)."),
    ("C", "Os superiores hierárquicos podem ser responsabilizados se sabiam que seus subordinados usavam ilicitamente a força e nada fizeram para impedir.",
     "Princípio 24."),
    ("E", "A obediência a ordem superior sempre exclui a responsabilidade do agente que usou força letal.",
     "Não exclui se a ordem era manifestamente ilegal e houve oportunidade de recusar (Princípio 26)."),
], 20)

SOURCES = [
    "Código de Conduta para os Encarregados da Aplicação da Lei, Resolução 34/169 da AGNU (1979).",
    "Princípios Básicos sobre o Uso da Força e Armas de Fogo (8º Congresso da ONU, Havana, 1990).",
    "Lei 13.060/2014; Decreto 12.341/2024; Portaria MJSP 855/2025; Lei 14.751/2023.",
    SRC_A,
]
