# -- coding: utf-8 --
"""Direitos Humanos · Teoria geral dos direitos humanos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-01"

MATERIAL = material(
    "dh-teoria-02", "DH", TOPIC, "aprofundado",
    "Teoria geral dos direitos humanos", "Direitos Humanos · Teoria geral",
    "direitos_humanos_teoria_geral_aprofundado", "Direitos_Humanos_Teoria_Geral_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Teoria geral",
    ["Teoria geral dos", "direitos humanos"],
    ["Conceito, fundamentos, características, dimensões, marcos históricos, incorporação dos tratados ao direito brasileiro,",
     "eficácia horizontal e controle de convencionalidade, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e fundamentos", "dignidade, terminologia e universalismo"),
     ("02", "Características", "universalidade, indivisibilidade, vedação ao retrocesso"),
     ("03", "Dimensões e status", "Vasak, Bonavides e Jellinek"),
     ("04", "Marcos históricos", "de 1215 a Viena (1993)"),
     ("05", "Direitos humanos na CF", "tratados, hierarquia, IDC e eficácia"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Teoria geral dos direitos humanos — Direitos Humanos",
    "Base: CF, arts. 1º, 4º, 5º, §§ 1º a 4º, e 109, § 5º; RE 466.343 (STF, 2008); Súmula Vinculante 25; Declaração e Programa de Ação de Viena (1993).", 90)

THEORY = [
    exam("Como estudar este material",
         "É o tópico que sustenta todo o resto de Direitos Humanos. O Cebraspe cobra as **características** (principalmente **universalidade, "
         "indivisibilidade** e **vedação ao retrocesso**), as **dimensões** (e a crítica ao termo \"gerações\"), a **hierarquia dos tratados** na CF "
         "(**emenda constitucional** pelo rito do § 3º, **supralegal** nos demais) e o **incidente de deslocamento de competência**."),

    h2("1. Conceito e fundamentos"),
    bl("**Direitos humanos** são o conjunto mínimo de direitos necessários a uma vida pautada na **dignidade**, na **liberdade** e na **igualdade**, "
       "reconhecidos a **todas as pessoas** pela simples condição humana.",
       "**Terminologia**: em geral, **direitos humanos** designa os previstos em **tratados e normas internacionais**; **direitos fundamentais**, os "
       "positivados na **Constituição** de um Estado. A distinção é doutrinária e não impede o uso das expressões como sinônimas.",
       "**Fundamento**: a **dignidade da pessoa humana**, fundamento da República (CF, art. 1º, III), da qual decorre que a pessoa é **fim em si mesma** e "
       "não pode ser tratada como objeto.",
       "**Universalismo x relativismo cultural**: o universalismo sustenta que os direitos valem para todos, independentemente da cultura; o relativismo "
       "defende que dependem do contexto cultural. Prevalece o **universalismo**, temperado pelo respeito à diversidade (Viena, 1993)."),

    h2("2. Características"),
    tb(["Característica", "Significado"], [0.26, 0.74], [
        ("**Universalidade**", "Titularidade de **todas as pessoas**, sem distinção; basta a condição humana"),
        ("**Inerência**", "Pertencem à pessoa desde o nascimento, por ser humana"),
        ("**Indivisibilidade, interdependência e inter-relação**", "Formam um **todo**: não há hierarquia entre direitos civis e sociais; a violação de "
         "um afeta os demais (Viena, 1993)"),
        ("**Historicidade**", "São fruto de **conquistas históricas** e se ampliam ao longo do tempo"),
        ("**Inalienabilidade, imprescritibilidade, irrenunciabilidade**", "Não se transferem, não se perdem pelo decurso do tempo e não se renunciam "
         "(admite-se o **não exercício** temporário)"),
        ("**Relatividade (limitabilidade)**", "**Não são absolutos**: podem sofrer restrições e ser ponderados em caso de colisão. Exceções apontadas pela "
         "doutrina: a proibição da **tortura** e da **escravidão**"),
        ("**Vedação ao retrocesso** (efeito *cliquet*)", "Uma vez reconhecidos, os direitos não podem ser suprimidos ou reduzidos sem compensação; o "
         "Estado só pode **avançar** na proteção"),
        ("**Complementaridade**", "Devem ser interpretados em conjunto; prevalece a norma **mais favorável** à pessoa (princípio *pro homine*)"),
    ]),

    h2("3. Dimensões e teoria dos status"),
    p("A classificação em **gerações** foi proposta por **Karel Vasak** (1979), inspirada no lema da Revolução Francesa. Prefere-se hoje o termo "
      "**dimensões**, porque as novas dimensões **não substituem** as anteriores: **somam-se** a elas."),
    tb(["Dimensão", "Valor", "Conteúdo"], [0.16, 0.18, 0.66], [
        ("**1ª**", "**Liberdade**", "Direitos **civis e políticos**; exigem **abstenção** do Estado (prestação negativa). Revoluções liberais do século "
         "XVIII"),
        ("**2ª**", "**Igualdade**", "Direitos **sociais, econômicos e culturais**; exigem **prestações positivas** (saúde, educação, trabalho). Constituições "
         "do **México (1917)** e de **Weimar (1919)**"),
        ("**3ª**", "**Fraternidade** (solidariedade)", "Direitos **difusos e coletivos**: **paz**, **meio ambiente** equilibrado, **desenvolvimento**, "
         "autodeterminação dos povos, patrimônio comum da humanidade"),
        ("**4ª** e **5ª**", "Doutrina (Bonavides)", "4ª: **democracia, informação e pluralismo** (para outros, biotecnologia e genética); 5ª: o **direito à "
         "paz**"),
    ]),
    bl("**Teoria dos status** (Georg **Jellinek**): **passivo** (sujeição ao Estado, deveres); **negativo** (liberdade contra o Estado); **positivo** "
       "(exigir prestações); **ativo** (participar da formação da vontade estatal, como no voto)."),

    h2("4. Marcos históricos"),
    tb(["Ano", "Documento", "Relevância"], [0.1, 0.38, 0.52], [
        ("1215", "**Magna Carta** (Inglaterra)", "Limitação do poder do rei; devido processo"),
        ("1679 e 1689", "**Habeas Corpus Act** e **Bill of Rights**", "Proteção contra a prisão arbitrária; supremacia do Parlamento"),
        ("1776", "**Declaração de Direitos da Virgínia**", "Primeira declaração com direitos inatos e universais"),
        ("1789", "**Declaração dos Direitos do Homem e do Cidadão** (França)", "Liberdade, igualdade, propriedade, separação de poderes"),
        ("1945", "**Carta da ONU** (São Francisco)", "Internacionalização dos direitos humanos no pós-guerra"),
        ("1948", "**Declaração Universal dos Direitos Humanos**", "Concepção contemporânea: universalidade e indivisibilidade"),
        ("1966", "**PIDCP** e **PIDESC**", "Juridicização da DUDH em tratados vinculantes"),
        ("1968", "**Conferência de Teerã**", "Primeira conferência mundial de direitos humanos"),
        ("1993", "**Declaração e Programa de Ação de Viena**", "Reafirma universalidade, indivisibilidade e interdependência; recomenda o **Alto "
         "Comissariado** da ONU, criado no mesmo ano"),
    ]),

    h2("5. Direitos humanos na Constituição de 1988"),
    bl("**Prevalência dos direitos humanos** é princípio das relações internacionais do Brasil (art. 4º, II).",
       "**Aplicabilidade imediata** das normas definidoras de direitos e garantias fundamentais (art. 5º, § 1º).",
       "**Cláusula de abertura** (art. 5º, § 2º): os direitos expressos não excluem outros decorrentes do regime, dos princípios e dos **tratados** de que o "
       "Brasil seja parte.",
       "**Rito do § 3º** (EC 45/2004): tratados de direitos humanos aprovados em **cada Casa** do Congresso, em **dois turnos**, por **3/5** dos votos, "
       "equivalem a **emendas constitucionais**. Exemplos: **Convenção sobre os Direitos das Pessoas com Deficiência** e seu Protocolo; **Tratado de "
       "Marraqueche**; **Convenção Interamericana contra o Racismo**.",
       "**Supralegalidade**: tratados de direitos humanos aprovados **sem** o rito do § 3º estão **acima das leis** e **abaixo da Constituição** (STF, **RE "
       "466.343**, 2008). Por isso, é ilícita a **prisão civil do depositário infiel**, qualquer que seja a modalidade do depósito (**Súmula Vinculante "
       "25**), já que o Pacto de San José só admite prisão civil do devedor de alimentos.",
       "Tratados que **não** versam sobre direitos humanos têm status de **lei ordinária**.",
       "**Tribunal Penal Internacional**: o Brasil se submete à sua jurisdição (art. 5º, § 4º).",
       "**Incidente de deslocamento de competência** (IDC, art. 109, § 5º): nas hipóteses de **grave violação** de direitos humanos, o **Procurador-Geral "
       "da República**, para assegurar o cumprimento de obrigações de tratados, pode suscitar perante o **STJ**, em qualquer fase do inquérito ou do "
       "processo, o deslocamento para a **Justiça Federal**.",
       "**Controle de convencionalidade**: verificação da compatibilidade das normas internas com os tratados de direitos humanos; deve ser feito por "
       "**todos os juízes** nacionais e pela Corte Interamericana.",
       "**Eficácia horizontal**: os direitos fundamentais vinculam também os **particulares** nas relações privadas (STF, RE 201.819: exclusão de sócio de "
       "associação exige ampla defesa)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Direitos humanos não são absolutos; admitem restrição e ponderação.",
       "Dimensões se somam; não há sucessão nem hierarquia.",
       "1ª: liberdade e abstenção; 2ª: igualdade e prestações; 3ª: solidariedade e difusos.",
       "Rito do § 3º: emenda; sem rito: supralegal; SV 25 (depositário infiel).",
       "IDC: PGR suscita, STJ decide, competência passa à Justiça Federal."),
]

QUIZ = quiz([
    ("C", "A dignidade da pessoa humana constitui fundamento da República Federativa do Brasil.", "CF, art. 1º, III."),
    ("E", "Os direitos humanos têm caráter absoluto, não admitindo qualquer forma de restrição.", "São relativos, salvo exceções doutrinárias."),
    ("C", "Segundo a característica da universalidade, a titularidade dos direitos humanos decorre exclusivamente da condição humana.", "Basta ser pessoa."),
    ("E", "Os direitos civis e políticos têm prevalência hierárquica sobre os direitos sociais.", "Indivisibilidade: não há hierarquia."),
    ("C", "Pela vedação ao retrocesso, direitos já reconhecidos não podem ser suprimidos sem medidas compensatórias.", "Efeito cliquet."),
    ("E", "A irrenunciabilidade dos direitos humanos impede que seu titular deixe de exercê-los temporariamente.", "Admite-se o não exercício."),
    ("C", "A expressão dimensões é preferida a gerações porque os novos direitos se somam aos anteriores, sem substituí-los.", "Acumulação."),
    ("E", "Os direitos de primeira dimensão exigem, essencialmente, prestações positivas do Estado.", "Exigem abstenção."),
    ("C", "Os direitos sociais, econômicos e culturais estão ligados ao valor da igualdade.", "2ª dimensão."),
    ("E", "O direito ao meio ambiente ecologicamente equilibrado é exemplo de direito de segunda dimensão.", "É de 3ª dimensão."),
    ("C", "Na teoria dos status de Jellinek, o status ativo corresponde à participação na formação da vontade do Estado.", "Direitos políticos."),
    ("E", "A Declaração de Viena de 1993 consagrou a prevalência dos direitos civis sobre os direitos sociais.",
     "Reafirmou a indivisibilidade e a interdependência."),
    ("C", "A prevalência dos direitos humanos é princípio que rege o Brasil em suas relações internacionais.", "CF, art. 4º, II."),
    ("E", "Os tratados de direitos humanos aprovados por maioria simples equivalem a emendas constitucionais.",
     "Exige 3/5, dois turnos, cada Casa (art. 5º, § 3º)."),
    ("C", "Segundo o STF, tratados de direitos humanos não aprovados pelo rito do § 3º do art. 5º da CF têm status supralegal.", "RE 466.343."),
    ("E", "É lícita a prisão civil do depositário infiel, desde que se trate de depósito judicial.", "SV 25: ilícita em qualquer modalidade."),
    ("C", "A Convenção sobre os Direitos das Pessoas com Deficiência foi incorporada com equivalência de emenda constitucional.", "Rito do § 3º."),
    ("E", "O incidente de deslocamento de competência pode ser suscitado por qualquer cidadão perante o STF.", "PGR perante o STJ."),
    ("C", "O incidente de deslocamento de competência pode ser suscitado em qualquer fase do inquérito ou do processo.", "CF, art. 109, § 5º."),
    ("E", "Os direitos fundamentais vinculam apenas o Estado, não se aplicando às relações entre particulares.", "Eficácia horizontal."),
], 20)

SOURCES = ["CF, arts. 1º, 4º, 5º e 109, § 5º; RE 466.343 e RE 201.819 (STF); Súmula Vinculante 25; Declaração e Programa de Ação de Viena (1993).", SRC_A]
