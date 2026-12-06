# -- coding: utf-8 --
"""Estatística · Conceitos básicos: população, amostra e variáveis — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-01"

MATERIAL = material(
    "est-conceitos-02", "EST", TOPIC, "aprofundado",
    "Conceitos básicos: população, amostra e variáveis", "Estatística · Fundamentos",
    "estatistica_conceitos_aprofundado", "Estatistica_Conceitos_Basicos_APROFUNDADO.pdf",
    "Estatística  ·  Fundamentos",
    ["População, amostra", "e variáveis"],
    ["Estatística descritiva e inferencial, população e amostra, censo e amostragem, técnicas de amostragem probabilística",
     "e não probabilística, parâmetros e estatísticas, tipos de variáveis e erros, com 20 questões no estilo Cebraspe."],
    [("01", "O que é Estatística", "descritiva, inferencial e probabilidade"),
     ("02", "População e amostra", "censo, parâmetro e estatística"),
     ("03", "Amostragem", "aleatória simples, sistemática, estratificada e por conglomerados"),
     ("04", "Variáveis", "qualitativas (nominal, ordinal) e quantitativas (discreta, contínua)"),
     ("05", "Erros", "amostral, não amostral e viés"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Conceitos básicos: população, amostra e variáveis — Estatística",
    "Base: bibliografia clássica de estatística básica (Bussab e Morettin; Triola).", 60)

THEORY = [
    exam("Como estudar este material",
         "Este assunto é **conceitual** e rende questões rápidas: classificar uma **variável** (o número de filhos é quantitativa **discreta**; a altura é "
         "**contínua**; a escolaridade é qualitativa **ordinal**), reconhecer a **técnica de amostragem** descrita no enunciado e distinguir **parâmetro** "
         "(da população) de **estatística** (da amostra). Treine classificando exemplos do seu dia a dia."),

    h2("1. O que é Estatística"),
    tb(["Ramo", "O que faz"], [0.25, 0.75], [
        ("**Descritiva**", "Organiza, resume e apresenta dados: tabelas, gráficos, médias, desvios"),
        ("**Inferencial**", "Tira **conclusões sobre a população** a partir de uma **amostra**: estimação, intervalos de confiança e testes de hipóteses"),
        ("**Probabilidade**", "Mede a incerteza e dá a base matemática para a inferência"),
    ]),

    h2("2. População, amostra e censo"),
    bl("**População** (ou universo): conjunto de **todos** os elementos com a característica de interesse. Pode ser **finita** (servidores de um órgão) ou "
       "**infinita** (lançamentos possíveis de uma moeda).",
       "**Amostra**: **subconjunto** da população, usado para estudá-la com menos custo e tempo.",
       "**Censo**: pesquisa com **todos** os elementos da população. Não tem erro amostral, mas pode ter erros de medição e de digitação.",
       "**Parâmetro**: medida que descreve a **população** (média populacional μ, desvio padrão σ, proporção p). Em geral é **desconhecido** e **fixo**.",
       "**Estatística** (ou estimador): medida calculada na **amostra** (média amostral x̄, desvio padrão s, proporção p̂). **Varia** de amostra para amostra."),
    key("Para memorizar",
        "**P**opulação → **P**arâmetro; **A**mostra → estatística (**E**stimador). Letras gregas (μ, σ) para a população; letras latinas (x̄, s) para a amostra."),

    h2("3. Técnicas de amostragem"),
    h3("3.1 Probabilísticas (todo elemento tem probabilidade conhecida e não nula de ser escolhido)"),
    tb(["Técnica", "Como funciona", "Exemplo"], [0.22, 0.43, 0.35], [
        ("**Aleatória simples**", "Todos os elementos têm a **mesma chance**; sorteio (com ou sem reposição)", "Sortear 50 nomes de uma lista de 1.000"),
        ("**Sistemática**", "Escolhe-se um início aleatório e depois **um a cada k** elementos (k = N/n)", "Uma a cada 20 fichas de um arquivo"),
        ("**Estratificada**", "Divide a população em **estratos homogêneos** (internamente) e sorteia **em cada estrato**, muitas vezes de forma proporcional",
         "Sortear soldados, cabos e sargentos proporcionalmente ao efetivo"),
        ("**Por conglomerados**", "Divide a população em **grupos heterogêneos** (conglomerados) e sorteia **grupos inteiros**", "Sortear 5 quarteirões e entrevistar todos os moradores"),
    ]),
    trap("Pegadinha: estratos x conglomerados",
         "Nos **estratos**, sorteiam-se **elementos de todos os estratos**; nos **conglomerados**, sorteiam-se **alguns grupos** e pesquisam-se todos (ou parte) "
         "dos seus elementos. Estratos são **homogêneos por dentro**; conglomerados são **heterogêneos por dentro** (cada um é uma miniatura da população)."),
    h3("3.2 Não probabilísticas"),
    bl("**Por conveniência** (acidental): escolhem-se os elementos mais acessíveis.",
       "**Por julgamento** (intencional): o pesquisador escolhe quem considera representativo.",
       "**Por cotas**: fixam-se cotas por característica (sexo, idade), mas a escolha dentro da cota **não é aleatória**.",
       "**Bola de neve**: cada participante indica outros (útil para populações difíceis de alcançar).",
       "Amostras não probabilísticas **não permitem** calcular o erro amostral nem generalizar com segurança."),

    h2("4. Variáveis"),
    tb(["Tipo", "Subtipo", "Exemplos"], [0.25, 0.3, 0.45], [
        ("**Qualitativa** (categórica)", "**Nominal**: categorias sem ordem", "Sexo, tipo sanguíneo, estado civil, cor do veículo"),
        ("", "**Ordinal**: categorias com ordem", "Escolaridade, posto ou graduação, classe social, grau de satisfação"),
        ("**Quantitativa** (numérica)", "**Discreta**: valores **contáveis** (em geral inteiros)", "Número de filhos, de ocorrências, de acertos"),
        ("", "**Contínua**: qualquer valor num **intervalo** (medição)", "Altura, peso, tempo, velocidade, renda"),
    ]),
    bl("Um número **não** torna a variável quantitativa: **CEP**, **número da matrícula** e **telefone** são **qualitativas** (servem só para identificar).",
       "**Escalas de mensuração**: **nominal**, **ordinal**, **intervalar** (zero arbitrário, como a temperatura em °C) e **razão** (zero absoluto, como peso e "
       "tempo: permite dizer “o dobro”)."),

    h2("5. Erros e vieses"),
    bl("**Erro amostral**: diferença entre a estatística e o parâmetro que ocorre **porque se observou só uma parte** da população. Diminui quando o "
       "**tamanho da amostra aumenta**.",
       "**Erro não amostral**: decorre de falhas de coleta, perguntas mal feitas, recusa de resposta, erros de digitação. Pode ocorrer **até no censo**.",
       "**Viés** (vício) de seleção: a amostra não representa a população (ex.: pesquisa por telefone fixo que exclui quem só tem celular). Aumentar a "
       "amostra **não corrige** o viés."),

    h2("6. Como o Cebraspe cobra"),
    bl("Parâmetro: **população**; estatística: **amostra**.",
       "Censo **não** tem erro amostral, mas pode ter erro não amostral.",
       "Estratos: sorteio **em todos**; conglomerados: sorteio **de grupos**.",
       "Contagem: **discreta**; medição: **contínua**.",
       "Ordem entre categorias: **ordinal**; sem ordem: **nominal**.",
       "Número de identificação é **qualitativo**."),
]

QUIZ = quiz([
    ("C", "A estatística inferencial busca tirar conclusões sobre uma população a partir de dados de uma amostra.", "Estimação e testes de hipóteses."),
    ("E", "Censo é a pesquisa realizada com uma parte representativa da população.", "Censo abrange todos os elementos."),
    ("C", "Os resultados de um censo não estão sujeitos a erro amostral, embora possam conter erros não amostrais.", "Sem amostra, não há erro amostral."),
    ("E", "Parâmetro é uma medida calculada a partir dos dados da amostra.", "Parâmetro é da população; da amostra é estatística."),
    ("C", "A média amostral é uma estatística que pode variar de uma amostra para outra.", "Estimador."),
    ("C", "Na amostragem aleatória simples, todos os elementos da população têm a mesma probabilidade de serem selecionados.", "Equiprobabilidade."),
    ("E", "Na amostragem sistemática, todos os elementos são escolhidos por sorteio independente.", "Sorteia-se só o início; depois, um a cada k."),
    ("C", "Na amostragem estratificada, a população é dividida em grupos homogêneos e são selecionados elementos de cada grupo.", "Estratos."),
    ("E", "Na amostragem por conglomerados, são sorteados elementos de todos os conglomerados.", "Sorteiam-se alguns conglomerados inteiros."),
    ("E", "A amostragem por cotas é uma técnica probabilística.", "É não probabilística: a escolha dentro da cota não é aleatória."),
    ("C", "Amostras por conveniência não permitem calcular o erro amostral com base na teoria das probabilidades.", "Não probabilística."),
    ("C", "O número de ocorrências policiais registradas em um dia é uma variável quantitativa discreta.", "Contagem."),
    ("E", "O tempo de resposta de uma viatura a um chamado é uma variável quantitativa discreta.", "É contínua (medição)."),
    ("C", "O posto ou graduação de um militar é uma variável qualitativa ordinal.", "Há ordem hierárquica."),
    ("E", "O tipo sanguíneo é uma variável qualitativa ordinal.", "É nominal: não há ordem."),
    ("E", "O número da matrícula funcional, por ser um número, é uma variável quantitativa discreta.", "Serve só para identificar: qualitativa."),
    ("C", "A temperatura em graus Celsius é medida em escala intervalar, pois o zero dessa escala é arbitrário.", "0 °C não é ausência de temperatura."),
    ("C", "Em regra, o erro amostral diminui quando o tamanho da amostra aumenta.", "Mais informação, menor erro."),
    ("E", "Aumentar o tamanho da amostra elimina o viés de seleção.", "O viés persiste se a forma de seleção continua errada."),
    ("C", "Letras gregas, como μ e σ, costumam representar parâmetros populacionais.", "Convenção."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.", SRC_A]
