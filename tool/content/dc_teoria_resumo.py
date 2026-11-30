# -- coding: utf-8 --
"""Direito Constitucional · Teoria da Constituição — RESUMO (revisão)."""
from common import *
from dc_teoria_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-teoria-01", "DC", TOPIC, "resumo",
    "Teoria da Constituição: conceito, classificação e estrutura", "Direito Constitucional · Teoria da Constituição",
    "constitucional_teoria", "Constitucional_Teoria_da_Constituicao_RESUMO.pdf",
    "Direito Constitucional  ·  Teoria da Constituição",
    ["Teoria da", "Constituição"], RES_SUB,
    RES_ITEMS("concepções, classificações, histórico, elementos e estrutura"),
    "Tópico do edital: Constituição: conceito, classificação, histórico, elementos e estrutura — Direito Constitucional",
    "Base: Constituição Federal de 1988 e doutrina constitucional.", 40)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "**Autor × concepção**, a **classificação da CF/88**, os **elementos** de José Afonso da Silva e a **estrutura** (preâmbulo sem força "
         "normativa; ADCT com força normativa)."),

    h2("1. Concepções de Constituição"),
    tb(["Sentido", "Autor", "Palavra-chave"], [0.22, 0.26, 0.52], [
        ("Sociológico", "Lassalle", "Soma dos **fatores reais de poder**; texto sem eles é **folha de papel**"),
        ("Político", "Carl Schmitt", "**Decisão política fundamental**; Constituição × leis constitucionais"),
        ("Jurídico", "Hans Kelsen", "**Norma pura**; **norma hipotética fundamental** (lógico-jurídico); norma positiva suprema (jurídico-positivo)"),
        ("Culturalista", "Meirelles Teixeira", "**Constituição total**: produto e condicionante da cultura"),
    ]),
    nt("**Konrad Hesse** (força normativa da Constituição) respondeu a Lassalle: o texto também transforma a realidade."),

    h2("2. Classificações"),
    tb(["Critério", "Tipos"], [0.28, 0.72], [
        ("Origem", "**Promulgada** (povo) · **outorgada** (imposta) · **cesarista** (imposta + referendo) · **pactuada** (pacto entre forças)"),
        ("Forma", "**Escrita** · **não escrita** (costumeira)"),
        ("Elaboração", "**Dogmática** (de uma vez) · **histórica** (lenta, pelos costumes)"),
        ("Estabilidade", "**Rígida** (processo mais difícil) · **flexível** (como lei comum) · **semirrígida** (1824) · imutável · super-rígida"),
        ("Extensão", "**Analítica** (longa) · **sintética** (concisa, EUA)"),
        ("Conteúdo", "**Material** (assunto constitucional) · **formal** (tudo o que está no texto)"),
        ("Finalidade", "**Garantia** · **balanço** · **dirigente** (programas para o Estado)"),
        ("Loewenstein", "**Normativa** (roupa sob medida) · **nominal** (roupa larga) · **semântica** (disfarce)"),
    ]),
    key("CF/88",
        "Promulgada, escrita, codificada, dogmática, **rígida** (super-rígida para alguns), **formal**, **analítica**, **dirigente**, **eclética**."),

    h2("3. Histórico"),
    tb(["Ano", "Origem", "Marca"], [0.14, 0.2, 0.66], [
        ("1824", "Outorgada", "Império; Poder Moderador; semirrígida"),
        ("1891", "Promulgada", "1ª republicana e federativa; controle difuso"),
        ("1934", "Promulgada", "1ª social; voto feminino; mandado de segurança"),
        ("1937", "Outorgada", "Estado Novo; “Polaca”"),
        ("1946", "Promulgada", "Redemocratização"),
        ("1967/69", "Outorgada", "Regime militar; EC 1/1969"),
        ("1988", "Promulgada", "Constituição Cidadã"),
    ]),

    h2("4. Elementos e estrutura"),
    tb(["Elemento", "Exemplos"], [0.32, 0.68], [
        ("Orgânicos", "Organização do Estado e dos Poderes"),
        ("Limitativos", "Direitos e garantias **individuais**"),
        ("Socioideológicos", "Direitos **sociais**; ordem econômica e social"),
        ("Estabilização constitucional", "Controle de constitucionalidade, intervenção, estado de defesa e de sítio"),
        ("Formais de aplicabilidade", "**Preâmbulo**, ADCT, art. 5º, § 1º"),
    ]),
    bl("**Preâmbulo**: sem força normativa (ADI 2.076); vetor de interpretação.",
       "**Parte dogmática**: arts. 1º a 250, em **nove títulos**.",
       "**ADCT**: força normativa e mesma hierarquia; alterável por emenda.",
       "Não há hierarquia entre normas constitucionais originárias (unidade da Constituição)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Lassalle = **fatores reais de poder** / folha de papel.",
       "Schmitt = **decisão política fundamental**.",
       "Kelsen = **norma pura** / norma hipotética fundamental.",
       "Hesse = **força normativa** da Constituição.",
       "Cesarista = elaborada pelo governante e **referendada** pelo povo.",
       "**Rígida** não é imutável: a CF/88 admite emenda (art. 60).",
       "**Formal**: tudo o que está no texto é constitucional.",
       "Direitos **sociais** = elementos **socioideológicos**.",
       "Preâmbulo **sem** força normativa; ADCT **com** força normativa.",
       "1934: primeira **social**; 1891: primeira **republicana**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TEORIA DA CONSTITUIÇÃO",
    "rootSub": "conceito · classificação · estrutura",
    "left": [
        {"label": "Concepções", "items": ["Lassalle: fatores reais de poder", "Schmitt: decisão política", "Kelsen: norma pura"]},
        {"label": "Origem", "items": ["Promulgada · outorgada", "Cesarista: com referendo", "Pactuada"]},
        {"label": "Estabilidade", "items": ["Rígida · flexível", "Semirrígida: 1824", "Super-rígida: cláusulas pétreas"]},
        {"label": "Outros critérios", "items": ["Analítica · sintética", "Material · formal", "Dirigente · garantia"]},
        {"label": "CF/88", "items": ["Promulgada, escrita, dogmática", "Rígida, formal, analítica", "Dirigente e eclética"]},
    ],
    "right": [
        {"label": "Histórico", "items": ["1824 Império · 1891 República", "1934 social · 1937 Polaca", "1946 · 1967 · 1988"]},
        {"label": "Elementos", "items": ["Orgânicos · limitativos", "Socioideológicos", "Estabilização · aplicabilidade"]},
        {"label": "Estrutura", "items": ["Preâmbulo sem força normativa", "Parte dogmática: 9 títulos", "ADCT com força normativa"]},
        {"label": "Loewenstein", "items": ["Normativa", "Nominal", "Semântica"]},
        {"label": "Supremacia", "items": ["Material e formal", "Formal vem da rigidez", "Bloco de constitucionalidade"]},
    ],
}

QUIZ = quiz([
    ("C", "A concepção sociológica de Constituição, associada a Ferdinand Lassalle, identifica a Constituição real com os fatores reais de poder.",
     "Lassalle chamava o texto que não reflete esses fatores de folha de papel."),
    ("E", "Para Carl Schmitt, a Constituição é norma pura, situada no topo da pirâmide normativa.",
     "Essa é a concepção jurídica de Kelsen. Para Schmitt, a Constituição é a decisão política fundamental."),
    ("C", "A Constituição Federal de 1988 é promulgada, escrita, dogmática, rígida e analítica.",
     "É a classificação usual da CF/88."),
    ("E", "Constituição flexível é aquela que exige, para sua alteração, procedimento mais solene e dificultoso que o das leis ordinárias.",
     "Essa é a rígida. A flexível é alterada pelo mesmo processo das leis comuns."),
    ("C", "A Constituição de 1824 é exemplo de constituição semirrígida.",
     "Só parte do seu texto exigia processo especial de reforma (art. 178)."),
    ("E", "Os direitos e garantias individuais compõem os elementos socioideológicos da Constituição.",
     "São elementos limitativos. Os socioideológicos são os direitos sociais e as ordens econômica e social."),
    ("C", "O preâmbulo da Constituição de 1988 não possui força normativa, segundo o STF.",
     "ADI 2.076: o preâmbulo serve de diretriz de interpretação, mas não é norma."),
    ("E", "As normas do ADCT possuem hierarquia inferior às normas da parte permanente da Constituição.",
     "O ADCT tem a mesma hierarquia das demais normas constitucionais."),
    ("C", "A Constituição de 1934 foi a primeira constituição brasileira a prever direitos sociais e o voto feminino.",
     "Inspirada na Constituição de Weimar, inaugurou o constitucionalismo social no Brasil."),
    ("E", "Constituição outorgada é aquela elaborada pelo governante e posteriormente submetida a referendo popular.",
     "Essa é a cesarista (bonapartista). A outorgada é imposta, sem consulta ao povo."),
], 10)

SOURCES = [
    "Constituição Federal de 1988; STF, ADI 2.076; José Afonso da Silva, Curso de direito constitucional positivo.",
    SRC_R,
]
