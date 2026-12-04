# -- coding: utf-8 --
"""Direito Penal · Crimes contra a pessoa — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-10"

MATERIAL = material(
    "dp-pessoa-02", "DP", TOPIC, "aprofundado",
    "Crimes contra a pessoa", "Direito Penal · Parte Especial",
    "direito_penal_pessoa_aprofundado", "Direito_Penal_Crimes_Contra_Pessoa_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 121 a 154-B",
    ["Crimes contra", "a pessoa"],
    ["Homicídio, feminicídio, vicaricídio, induzimento ao suicídio, infanticídio, aborto, lesão corporal,",
     "periclitação, crimes contra a honra e contra a liberdade individual, com 20 questões no estilo Cebraspe."],
    [("01", "Crimes contra a vida", "homicídio, feminicídio, vicaricídio, 122, infanticídio, aborto"),
     ("02", "Lesão corporal", "leve, grave, gravíssima, seguida de morte, doméstica"),
     ("03", "Periclitação e rixa", "omissão de socorro, abandono, maus-tratos"),
     ("04", "Honra", "calúnia, difamação, injúria e ação penal"),
     ("05", "Liberdade individual", "ameaça, perseguição, violência psicológica, sequestro"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a pessoa — Direito Penal",
    "Base: CP, arts. 121 a 154-B, atualizado pelas Leis 14.994/2024, 15.134/2025, 15.159/2025, 15.163/2025, 15.358/2026 e 15.384/2026.", 140)

THEORY = [
    exam("Como estudar este material",
         "Assunto **muito alterado** entre 2024 e 2026: o **feminicídio** virou crime autônomo (art. 121-A, **20 a 40 anos**), surgiu o **vicaricídio** "
         "(art. 121-B), o homicídio ganhou novas qualificadoras (agentes de segurança e do sistema de justiça, **instituição de ensino**) e os **maus-tratos** "
         "e o **abandono de incapaz** passaram a ter pena de **reclusão de 2 a 5 anos**. Estude pelo texto **atual**."),

    h2("1. Crimes contra a vida"),
    h3("Homicídio (art. 121)"),
    tb(["Figura", "Pena e conteúdo"], [0.24, 0.76], [
        ("**Simples**", "Reclusão de **6 a 20 anos**"),
        ("**Privilegiado** (§ 1º)", "**Relevante valor social ou moral**, ou **violenta emoção, logo em seguida a injusta provocação** da vítima: redução de **1/6 a "
         "1/3**"),
        ("**Qualificado** (§ 2º)", "Reclusão de **12 a 30 anos**: **I** torpe (paga ou promessa); **II** fútil; **III** veneno, fogo, explosivo, asfixia, tortura, "
         "meio insidioso, cruel ou de perigo comum; **IV** traição, emboscada, dissimulação ou recurso que dificulte a defesa; **V** para assegurar outro crime; "
         "**VII** contra **agentes de segurança** e do sistema prisional, e contra membros do **Judiciário, MP, Defensoria, Advocacia Pública** e **oficiais de "
         "justiça**, em razão da função, ou seus parentes; **VIII** arma de fogo de **uso restrito ou proibido**; **IX** contra **menor de 14 anos**; **X** nas "
         "**dependências de instituição de ensino**"),
        ("**Organização ultraviolenta** (§ 2º-D)", "Homicídio doloso por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia, no contexto "
         "da Lei 15.358/2026: **20 a 40 anos**"),
        ("**Culposo** (§ 3º)", "Detenção de **1 a 3 anos**; aumento de **1/3** por inobservância de regra técnica, omissão de socorro ou fuga (§ 4º)"),
        ("**Perdão judicial** (§ 5º)", "No **culposo**, se as consequências atingirem o próprio agente de forma tão grave que a pena se torne **desnecessária**"),
        ("**Aumentos**", "Doloso: **+1/3** se vítima **menor de 14 ou maior de 60** (§ 4º); **+1/3 até metade** por **milícia** ou **grupo de extermínio** (§ 6º)"),
    ]),
    bl("**Homicídio qualificado-privilegiado**: é possível, desde que a qualificadora seja **objetiva** (meio ou modo, incisos III e IV); não se compatibiliza "
       "com as **subjetivas** (motivo). Prevalece que **não é hediondo**.",
       "São **hediondos** o homicídio **qualificado**, o praticado em atividade típica de **grupo de extermínio**, o **feminicídio** e o **vicaricídio** "
       "(Lei 8.072/1990, art. 1º)."),
    key("Feminicídio e vicaricídio: crimes autônomos",
        "**Feminicídio** (art. 121-A, Lei 14.994/2024): **matar mulher por razões da condição do sexo feminino** (violência doméstica e familiar, ou menosprezo "
        "ou discriminação à condição de mulher). Pena de **20 a 40 anos**, aumentada de **1/3 até metade** se praticado na gestação ou nos 3 meses após o "
        "parto, contra menor de 14, maior de 60 ou pessoa com deficiência, na presença de descendente ou ascendente da vítima, em **descumprimento de medida "
        "protetiva** ou com meio cruel, emboscada ou arma de uso restrito. As elementares pessoais **comunicam-se** aos coautores. **Vicaricídio** (art. "
        "121-B, Lei 15.384/2026): **matar descendente, ascendente, dependente, enteado ou pessoa sob guarda da mulher** para causar-lhe **sofrimento, punição "
        "ou controle**, no contexto de violência doméstica: **20 a 40 anos**."),
    h3("Outros crimes contra a vida"),
    tb(["Crime", "Pena e pontos-chave"], [0.27, 0.73], [
        ("**Induzimento, instigação ou auxílio ao suicídio ou à automutilação** (art. 122)", "Reclusão de **6 meses a 2 anos**; se resulta lesão grave, **1 a 3 "
         "anos**; se resulta **morte**, **2 a 6 anos**. Pena **duplicada** por motivo egoístico, torpe ou fútil ou vítima menor ou com capacidade reduzida; **até o "
         "dobro** se pela internet ou transmitido ao vivo; em **dobro** para o líder ou administrador de grupo virtual. Vítima **menor de 14** ou sem "
         "discernimento: responde por **lesão gravíssima** ou **homicídio**"),
        ("**Infanticídio** (art. 123)", "**Mãe** que mata o **próprio filho**, **sob a influência do estado puerperal**, **durante o parto ou logo após**: detenção de "
         "**2 a 6 anos**. Crime **próprio**; a elementar comunica-se ao partícipe"),
        ("**Aborto** (arts. 124 a 127)", "Provocado pela gestante ou com seu consentimento: detenção de **1 a 3 anos**; provocado **por terceiro sem consentimento**: "
         "reclusão de **3 a 10 anos**; **com** consentimento: reclusão de **1 a 4 anos** (pena do art. 125 se a gestante for menor de 14, alienada ou o "
         "consentimento for obtido por fraude, ameaça ou violência)"),
        ("**Aborto legal** (art. 128)", "Praticado **por médico**: **necessário** (não há outro meio de salvar a vida da gestante) ou **sentimental** (gravidez "
         "resultante de **estupro**, com consentimento). O STF também afasta o crime no feto **anencéfalo** (ADPF 54)"),
    ]),

    h2("2. Lesão corporal (art. 129)"),
    tb(["Espécie", "Resultado", "Pena"], [0.2, 0.52, 0.28], [
        ("**Leve**", "Ofensa à integridade corporal ou à saúde", "Detenção de **3 meses a 1 ano**"),
        ("**Grave** (§ 1º)", "Incapacidade para as ocupações habituais **por mais de 30 dias**; **perigo de vida**; **debilidade permanente** de membro, sentido ou "
         "função; **aceleração do parto**", "Reclusão de **1 a 5 anos**"),
        ("**Gravíssima** (§ 2º)", "Incapacidade **permanente** para o trabalho; **enfermidade incurável**; **perda ou inutilização** de membro, sentido ou função; "
         "**deformidade permanente**; **aborto**", "Reclusão de **2 a 8 anos**"),
        ("**Seguida de morte** (§ 3º)", "Morte **culposa** (preterdolo)", "Reclusão de **4 a 12 anos**"),
        ("**Culposa** (§ 6º)", "", "Detenção de **2 meses a 1 ano**"),
        ("**Doméstica** (§ 9º)", "Contra ascendente, descendente, irmão, cônjuge, companheiro ou quem conviva com o agente", "Reclusão de **2 a 5 anos**"),
        ("**Contra a mulher** (§ 13)", "Por razões da condição do sexo feminino", "Reclusão de **2 a 5 anos**"),
    ]),
    bl("A lesão **leve** e a **culposa** dependem de **representação** (Lei 9.099/1995, art. 88), **mas** a lesão contra a mulher em violência doméstica é de "
       "ação pública **incondicionada** (**Súmula 542 do STJ**), e a Lei 9.099 não se aplica (Lei 11.340/2006, art. 41; **Súmula 536 do STJ**).",
       "Aumento de **1/3 a 2/3** se a lesão dolosa for contra **agentes de segurança** ou do sistema de justiça, em razão da função, ou nas dependências de "
       "**instituição de ensino** (§ 12).",
       "Na hipótese de **organização ultraviolenta**, a lesão grave passa a ter pena de **20 a 40 anos** (§ 3º-A)."),

    h2("3. Periclitação da vida e da saúde e rixa"),
    tb(["Crime", "Pena e pontos-chave"], [0.27, 0.73], [
        ("**Abandono de incapaz** (art. 133)", "Reclusão de **2 a 5 anos** (Lei 15.163/2025); com lesão grave, **3 a 7**; com morte, **8 a 14**"),
        ("**Omissão de socorro** (art. 135)", "Detenção de **1 a 6 meses**, ou multa; aumentada de **metade** se resulta lesão grave e **triplicada** se resulta morte. "
         "Crime **omissivo próprio**"),
        ("**Maus-tratos** (art. 136)", "Reclusão de **2 a 5 anos** (Lei 15.163/2025); com lesão grave, **3 a 7**; com morte, **8 a 14**; **+1/3** se a vítima for "
         "**menor de 14**"),
        ("**Rixa** (art. 137)", "Detenção de **15 dias a 2 meses**, ou multa; se ocorre **morte ou lesão grave**, todos os rixosos respondem por **rixa qualificada** "
         "(**6 meses a 2 anos**), além de quem causou o resultado responder por ele"),
    ]),

    h2("4. Crimes contra a honra (arts. 138 a 145)"),
    tb(["Crime", "Conduta", "Pena"], [0.16, 0.56, 0.28], [
        ("**Calúnia**", "Imputar **falsamente fato definido como crime**. Admite **exceção da verdade** (com exceções) e é punível contra os **mortos**",
         "Detenção de **6 meses a 2 anos** e multa"),
        ("**Difamação**", "Imputar **fato ofensivo à reputação** (verdadeiro ou falso). Exceção da verdade só se o ofendido é **funcionário público** e a ofensa é relativa "
         "às funções", "Detenção de **3 meses a 1 ano** e multa"),
        ("**Injúria**", "Ofender a **dignidade ou o decoro** (atribuir **qualidade negativa**). Sem exceção da verdade. O juiz pode deixar de aplicar a pena na "
         "**provocação** ou **retorsão** imediata", "Detenção de **1 a 6 meses**, ou multa"),
        ("**Injúria qualificada** (§ 3º)", "Com elementos de **religião** ou condição de **pessoa idosa ou com deficiência**", "Reclusão de **1 a 3 anos** e multa"),
    ]),
    bl("A injúria com elementos de **raça, cor, etnia ou procedência nacional** (injúria racial) saiu do CP e virou crime da **Lei 7.716/1989** (art. 2º-A, "
       "Lei 14.532/2023), imprescritível e inafiançável.",
       "Aumentos (art. 141): **+1/3** contra o Presidente, chefe de governo estrangeiro, funcionário público em razão das funções, na presença de várias pessoas, "
       "ou contra maior de 60 ou pessoa com deficiência; **dobro** se mediante paga; **triplo** se nas **redes sociais**; **dobro** se contra a **mulher** por "
       "razões de gênero (§ 3º, Lei 14.994/2024).",
       "**Ação penal** (art. 145): em regra **privada**; **pública incondicionada** na injúria real com lesão; **requisição do Ministro da Justiça** contra o "
       "Presidente; **representação** contra funcionário público em razão das funções (ou queixa, à escolha: **Súmula 714 do STF**) e na injúria qualificada do "
       "§ 3º."),

    h2("5. Crimes contra a liberdade individual"),
    tb(["Crime", "Pena e pontos-chave"], [0.27, 0.73], [
        ("**Constrangimento ilegal** (art. 146)", "Detenção de **3 meses a 1 ano**, ou multa; penas **cumuladas e em dobro** com mais de três pessoas ou armas"),
        ("**Intimidação sistemática** (art. 146-A, *bullying*)", "**Multa**, se não constituir crime mais grave; **virtual** (*cyberbullying*): reclusão de **2 a 4 anos** e multa"),
        ("**Ameaça** (art. 147)", "Detenção de **1 a 6 meses**, ou multa; **dobro** contra a **mulher** por razões de gênero. Ação **condicionada à representação**, "
         "**salvo** na ameaça contra a mulher (incondicionada)"),
        ("**Perseguição** (art. 147-A, *stalking*)", "Reclusão de **6 meses a 2 anos** e multa; **+metade** contra criança, adolescente, idoso, **mulher**, em concurso "
         "de pessoas ou com arma. Ação **condicionada à representação**"),
        ("**Violência psicológica contra a mulher** (art. 147-B)", "Reclusão de **6 meses a 2 anos** e multa, se não constituir crime mais grave; **+metade** se usada "
         "**inteligência artificial** para alterar imagem ou voz da vítima"),
        ("**Sequestro e cárcere privado** (art. 148)", "Reclusão de **1 a 3 anos**; **2 a 5** se contra ascendente, descendente, cônjuge, maior de 60, menor de 18, "
         "por mais de **15 dias**, ou com fins libidinosos; **2 a 8** se há grave sofrimento"),
        ("**Redução a condição análoga à de escravo** (art. 149)", "Reclusão de **2 a 8 anos** e multa, além da pena da violência"),
        ("**Violação de domicílio** (art. 150)", "Detenção de **1 a 3 meses**, ou multa; crime de **mera conduta**. Não há crime ao entrar **de dia** para prisão ou "
         "diligência legal, ou **a qualquer hora** em **flagrante**"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Homicídio: simples **6 a 20**; qualificado **12 a 30**; **feminicídio** e **vicaricídio**: **20 a 40**.",
       "Qualificado-privilegiado: só com qualificadora **objetiva**; não é hediondo.",
       "Infanticídio: **mãe**, **estado puerperal**, durante ou logo após o parto.",
       "Lesão grave: **mais de 30 dias**, perigo de vida, debilidade, aceleração do parto; gravíssima: **permanente**, perda, deformidade, aborto.",
       "Calúnia: **crime**; difamação: **fato**; injúria: **qualidade**.",
       "Maus-tratos e abandono de incapaz: **2 a 5 anos** de reclusão.",
       "Ameaça contra a mulher: **dobro** e ação **incondicionada**."),
]

QUIZ = quiz([
    ("C", "O homicídio qualificado é punido com reclusão de doze a trinta anos.", "Art. 121, § 2º."),
    ("E", "Desde a Lei 14.994/2024, o feminicídio é qualificadora do homicídio, com pena de doze a trinta anos.",
     "Tornou-se crime autônomo (art. 121-A), com pena de 20 a 40 anos."),
    ("C", "Qualifica o homicídio o fato de ser praticado nas dependências de instituição de ensino.", "Art. 121, § 2º, X (Lei 15.159/2025)."),
    ("E", "O homicídio privilegiado é compatível com qualquer qualificadora, inclusive o motivo torpe.", "Só com qualificadoras objetivas."),
    ("C", "No homicídio culposo, o juiz pode deixar de aplicar a pena se as consequências da infração atingirem o próprio agente de forma tão grave que a sanção se torne desnecessária.",
     "Art. 121, § 5º."),
    ("E", "O vicaricídio consiste em matar a própria mulher na presença dos filhos.",
     "É matar descendente, ascendente, dependente, enteado ou pessoa sob guarda da mulher para causar-lhe sofrimento, punição ou controle (art. 121-B)."),
    ("C", "O infanticídio exige que a mãe mate o próprio filho sob a influência do estado puerperal, durante o parto ou logo após.", "Art. 123."),
    ("E", "O aborto praticado por médico em gravidez resultante de estupro exige autorização judicial.", "Exige consentimento da gestante (art. 128, II)."),
    ("C", "A lesão corporal que resulta incapacidade para as ocupações habituais por mais de trinta dias é grave.", "Art. 129, § 1º, I."),
    ("E", "A lesão corporal que resulta aborto é classificada como grave.", "É gravíssima (art. 129, § 2º, V)."),
    ("C", "A ação penal no crime de lesão corporal resultante de violência doméstica contra a mulher é pública incondicionada.", "Súmula 542 do STJ."),
    ("E", "Os crimes de maus-tratos e de abandono de incapaz são punidos com detenção de dois meses a um ano.",
     "Desde a Lei 15.163/2025, a pena-base é de reclusão de 2 a 5 anos."),
    ("C", "Na rixa, se ocorre morte, aplica-se a pena da rixa qualificada pelo simples fato da participação.", "Art. 137, parágrafo único."),
    ("E", "A difamação consiste em imputar falsamente a alguém fato definido como crime.", "Isso é calúnia; difamação é imputar fato ofensivo à reputação."),
    ("C", "É punível a calúnia contra os mortos.", "Art. 138, § 2º."),
    ("E", "A injúria admite a exceção da verdade.", "Não admite."),
    ("C", "Os crimes contra a honra praticados contra a mulher por razões da condição do sexo feminino têm a pena aplicada em dobro.", "Art. 141, § 3º."),
    ("E", "A ameaça praticada contra a mulher por razões da condição do sexo feminino depende de representação.",
     "Nessa hipótese, a ação é incondicionada e a pena é aplicada em dobro (art. 147, §§ 1º e 2º)."),
    ("C", "A violência psicológica contra a mulher tem a pena aumentada de metade se cometida com uso de inteligência artificial que altere imagem ou som da vítima.",
     "Art. 147-B, parágrafo único."),
    ("E", "O sequestro por mais de quinze dias é punido com a pena do caput do art. 148.", "É forma qualificada (§ 1º, III): 2 a 5 anos."),
], 20)

SOURCES = ["CP, arts. 121 a 154-B, com as Leis 14.532/2023, 14.811/2024, 14.994/2024, 15.134/2025, 15.159/2025, 15.163/2025, 15.358/2026 e 15.384/2026; "
           "Lei 8.072/1990; Lei 9.099/1995, art. 88; STF, ADPF 54; Súmula 714 do STF; Súmulas 536 e 542 do STJ.", SRC_A]
