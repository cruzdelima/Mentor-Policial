# -- coding: utf-8 --
"""Direitos Humanos · Direitos humanos na Constituição de 1988 — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-02"

MATERIAL = material(
    "dh-cf88-02", "DH", TOPIC, "aprofundado",
    "Direitos humanos na Constituição de 1988", "Direitos Humanos · Direito interno",
    "direitos_humanos_cf88_aprofundado", "Direitos_Humanos_CF88_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Constituição de 1988",
    ["Direitos humanos", "na Constituição de 1988"],
    ["Dignidade, prevalência dos direitos humanos, tratados e sua hierarquia, TPI,",
     "IDC e cláusulas pétreas, com 20 questões no estilo Cebraspe."],
    [("01", "Fundamentos", "dignidade, prevalência dos direitos humanos e cláusula de abertura"),
     ("02", "Tratados", "rito do art. 5º, § 3º, supralegalidade e tratados equivalentes a emendas"),
     ("03", "Jurisdição internacional", "TPI, tribunal internacional de direitos humanos e Corte IDH"),
     ("04", "Federalização", "incidente de deslocamento de competência (IDC)"),
     ("05", "Proteção reforçada", "cláusulas pétreas, intervenção federal e aplicabilidade imediata"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Direitos humanos na Constituição de 1988 — Direitos Humanos",
    "Base: Constituição Federal de 1988 (arts. 1º, 4º, 5º, 34, 60, 109 e ADCT, art. 7º); STF, RE 466.343 e Súmula Vinculante 25.", 90)

THEORY = [
    exam("Como estudar este material",
         "O tema une **Constitucional** e **Direitos Humanos**. A banca cobra: **dignidade da pessoa humana** como fundamento; **prevalência dos "
         "direitos humanos** nas relações internacionais; os §§ 1º a 4º do **art. 5º**; a **hierarquia dos tratados** (emenda, supralegal ou "
         "lei ordinária); e o **incidente de deslocamento de competência**. Decore **quóruns, legitimados e órgãos**."),

    h2("1. Fundamentos e abertura"),
    bl("A **dignidade da pessoa humana** é **fundamento** da República (art. 1º, III).",
       "Nas relações internacionais, o Brasil rege-se, entre outros, pela **prevalência dos direitos humanos** (art. 4º, II), pelo **repúdio ao "
       "terrorismo e ao racismo** (art. 4º, VIII) e pela **concessão de asilo político** (art. 4º, X).",
       "As normas definidoras de direitos e garantias fundamentais têm **aplicação imediata** (art. 5º, § 1º).",
       "**Cláusula de abertura** (art. 5º, § 2º): os direitos expressos na Constituição **não excluem** outros decorrentes do **regime e dos "
       "princípios** por ela adotados ou dos **tratados internacionais** em que o Brasil seja parte."),
    key("Tratados com força de emenda (art. 5º, § 3º, EC 45/2004)",
        "Os tratados e convenções internacionais **sobre direitos humanos** aprovados, **em cada Casa do Congresso**, em **dois turnos**, por "
        "**três quintos** dos votos dos respectivos membros, serão **equivalentes às emendas constitucionais**. É o mesmo rito de aprovação das "
        "emendas (art. 60, § 2º)."),

    h2("2. Hierarquia dos tratados no Brasil"),
    tb(["Tratado", "Hierarquia", "Exemplos"], [0.3, 0.26, 0.44], [
        ("De direitos humanos aprovado pelo **rito do § 3º**", "**Emenda constitucional**", "Convenção sobre os Direitos das Pessoas com Deficiência e "
         "seu Protocolo; **Tratado de Marraqueche**; **Convenção Interamericana contra o Racismo**"),
        ("De direitos humanos aprovado **sem** esse rito", "**Supralegal**: abaixo da Constituição e acima das leis", "Pacto de San José, PIDCP, "
         "Convenção contra a Tortura"),
        ("**Comum** (não trata de direitos humanos)", "**Lei ordinária**", "Tratados comerciais em geral"),
    ]),
    bl("A **supralegalidade** foi firmada pelo STF no **RE 466.343** (2008): o tratado de direitos humanos não aprovado pelo rito do § 3º "
       "**paralisa a eficácia** da legislação infraconstitucional em conflito com ele.",
       "Consequência: é **ilícita a prisão civil do depositário infiel**, qualquer que seja a modalidade do depósito (**Súmula Vinculante 25**). "
       "A única prisão civil admitida é a do **devedor de alimentos** (Pacto de San José, art. 7º, 7).",
       "Os tratados com força de emenda podem servir de **parâmetro** para o controle de constitucionalidade (**bloco de constitucionalidade**); "
       "os supralegais, para o **controle de convencionalidade** das leis."),

    h2("3. Jurisdição internacional"),
    bl("O Brasil se submete à jurisdição do **Tribunal Penal Internacional** a cuja criação tenha manifestado adesão (art. 5º, § 4º, EC 45/2004). "
       "O TPI (**Estatuto de Roma**) julga **genocídio, crimes contra a humanidade, crimes de guerra e agressão**, de forma **complementar** à "
       "jurisdição nacional.",
       "O **ADCT, art. 7º**, determina que o Brasil propugne pela formação de um **tribunal internacional dos direitos humanos**.",
       "O Brasil reconheceu a **competência contenciosa da Corte Interamericana** em **1998**, para fatos posteriores ao reconhecimento."),
    trap("Pegadinha: entrega x extradição",
         "A Constituição proíbe a **extradição de brasileiro nato** (art. 5º, LI). A **entrega** ao TPI é instituto diferente: ocorre a um tribunal "
         "internacional de que o Brasil faz parte, e não a outro Estado."),

    h2("4. Incidente de deslocamento de competência"),
    key("IDC (art. 109, V-A e § 5º)",
        "Nas hipóteses de **grave violação de direitos humanos**, o **Procurador-Geral da República**, com a finalidade de assegurar o cumprimento "
        "de obrigações decorrentes de **tratados internacionais de direitos humanos** dos quais o Brasil seja parte, pode suscitar, perante o "
        "**Superior Tribunal de Justiça**, **em qualquer fase do inquérito ou processo**, o deslocamento da competência para a **Justiça "
        "Federal**. É a chamada **federalização** dos crimes contra os direitos humanos."),
    bl("Requisitos firmados pelo STJ: **grave violação** de direitos humanos; risco de **responsabilização internacional** do Brasil pelo "
       "descumprimento de tratados; e **incapacidade** (inércia, omissão, ineficácia) das instâncias locais em dar resposta adequada.",
       "O primeiro IDC (caso **Dorothy Stang**) foi negado; o primeiro deferido foi o do caso **Manoel Mattos** (2010).",
       "Só o **PGR** pode suscitar; o julgamento é do **STJ**; o destino é a **Justiça Federal**."),

    h2("5. Proteção reforçada dos direitos"),
    bl("Não será objeto de deliberação a proposta de emenda tendente a abolir os **direitos e garantias individuais** (art. 60, § 4º, IV): são "
       "**cláusulas pétreas**.",
       "A União pode **intervir** nos Estados para assegurar a observância dos **direitos da pessoa humana**, princípio constitucional sensível "
       "(art. 34, VII, b). A intervenção depende de **representação do PGR** provida pelo **STF** (art. 36, III).",
       "Mandados de criminalização: a lei punirá a **discriminação** atentatória dos direitos fundamentais; o **racismo** é crime inafiançável e "
       "imprescritível; **tortura**, tráfico, terrorismo e crimes hediondos são inafiançáveis e insuscetíveis de graça ou anistia (art. 5º, XLI a "
       "XLIII).",
       "Remédios constitucionais: **habeas corpus, mandado de segurança, mandado de injunção, habeas data** e **ação popular**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Rito do § 3º**: tratado de **direitos humanos**, **cada Casa**, **dois turnos**, **três quintos**.",
       "**Supralegal**: tratados de DH sem o rito; **SV 25**: sem prisão do depositário infiel.",
       "**Emenda**: Convenção da Pessoa com Deficiência, **Marraqueche** e Convenção Interamericana contra o **Racismo**.",
       "**IDC**: **PGR** suscita no **STJ**, em qualquer fase, para a **Justiça Federal**.",
       "**TPI**: submissão do Brasil prevista no **§ 4º** do art. 5º."),
]

QUIZ = quiz([
    ("C", "A dignidade da pessoa humana é fundamento da República Federativa do Brasil.",
     "Art. 1º, III."),
    ("E", "A prevalência dos direitos humanos é objetivo fundamental da República, previsto no art. 3º da Constituição.",
     "É princípio das relações internacionais (art. 4º, II)."),
    ("C", "As normas definidoras dos direitos e garantias fundamentais têm aplicação imediata.",
     "Art. 5º, § 1º."),
    ("E", "Os direitos expressos na Constituição excluem outros decorrentes de tratados internacionais.",
     "Não excluem (art. 5º, § 2º)."),
    ("C", "Os tratados de direitos humanos aprovados em cada Casa do Congresso, em dois turnos, por três quintos dos votos dos respectivos membros, equivalem às emendas constitucionais.",
     "Art. 5º, § 3º."),
    ("E", "Qualquer tratado internacional aprovado por três quintos dos votos, em dois turnos, equivale a emenda constitucional.",
     "Só tratados sobre direitos humanos (art. 5º, § 3º)."),
    ("C", "Segundo o STF, os tratados de direitos humanos não aprovados pelo rito do § 3º do art. 5º têm status supralegal.",
     "RE 466.343."),
    ("E", "É lícita a prisão civil do depositário infiel, desde que se trate de depósito judicial.",
     "É ilícita qualquer que seja a modalidade do depósito (SV 25)."),
    ("C", "A Convenção sobre os Direitos das Pessoas com Deficiência foi incorporada ao ordenamento brasileiro com equivalência de emenda constitucional.",
     "Aprovada pelo rito do art. 5º, § 3º."),
    ("E", "O Pacto de San José da Costa Rica tem, no Brasil, hierarquia de emenda constitucional.",
     "Tem status supralegal, pois não foi aprovado pelo rito do § 3º."),
    ("C", "O Brasil se submete à jurisdição do Tribunal Penal Internacional a cuja criação tenha manifestado adesão.",
     "Art. 5º, § 4º."),
    ("E", "A entrega de brasileiro nato ao Tribunal Penal Internacional equivale à extradição, vedada pela Constituição.",
     "Entrega e extradição são institutos distintos."),
    ("C", "O incidente de deslocamento de competência pode ser suscitado em qualquer fase do inquérito ou do processo.",
     "Art. 109, § 5º."),
    ("E", "O incidente de deslocamento de competência é suscitado pelo Ministro da Justiça perante o STF.",
     "É suscitado pelo PGR perante o STJ."),
    ("C", "Deferido o incidente de deslocamento, a competência passa para a Justiça Federal.",
     "Art. 109, V-A e § 5º."),
    ("E", "Para o deferimento do IDC, basta a gravidade da violação de direitos humanos.",
     "O STJ exige também risco de responsabilização internacional e incapacidade das instâncias locais."),
    ("C", "Os direitos e garantias individuais são cláusulas pétreas.",
     "Art. 60, § 4º, IV."),
    ("E", "A intervenção federal para assegurar os direitos da pessoa humana independe de provimento do STF.",
     "Depende de provimento, pelo STF, de representação do PGR (art. 36, III)."),
    ("C", "O ADCT determina que o Brasil propugne pela formação de um tribunal internacional dos direitos humanos.",
     "ADCT, art. 7º."),
    ("E", "A Constituição prevê a concessão de asilo político apenas para nacionais de países do Mercosul.",
     "A concessão de asilo político é princípio das relações internacionais, sem essa restrição (art. 4º, X)."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 1º, 4º, 5º, 34, 36, 60 e 109; ADCT, art. 7º.",
    "STF, RE 466.343 (2008) e Súmula Vinculante 25; STJ, IDC 1 e IDC 2.",
    SRC_A,
]
