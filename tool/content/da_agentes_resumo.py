# -- coding: utf-8 --
"""Direito Administrativo · Agentes públicos — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-agentes-01", "DA", "DA-04", "resumo",
    "Agentes públicos: conceito, classificação e regime", "Direito Administrativo · Agentes públicos",
    "administrativo_agentes", "Administrativo_Agentes_Publicos_RESUMO.pdf",
    "Direito Administrativo  ·  Agentes públicos",
    ["Agentes", "públicos"], RES_SUB,
    RES_ITEMS("classificação, concurso, estabilidade, acumulação e PAD"),
    "Tópico do edital: Agentes públicos — Direito Administrativo",
    "Base: Constituição Federal (arts. 37 a 42) e súmulas do STF e do STJ.", 40)

THEORY = [
    exam("O que a banca cobra", "**Números** e **súmulas**: concurso, estabilidade, acumulação, compulsória, SV 5, SV 21, SV 43, SV 44."),
    h2("1. Classificação"),
    bl("**Políticos** (chefes do Executivo, ministros, secretários, parlamentares); **servidores estatutários** (cargo, estatuto); **empregados** "
       "(emprego, CLT); **temporários** (art. 37, IX); **militares** (art. 42 e 142); **particulares em colaboração** (jurados, mesários, "
       "concessionários, credenciados).",
       "Cargo é **criado por lei**; emprego é **contratual**; função não tem cargo correspondente."),
    h2("2. Números da Constituição"),
    tb(["Regra", "Conteúdo"], [0.34, 0.66], [
        ("Validade do concurso", "**Até 2 anos**, prorrogável **uma vez** por igual período"),
        ("Convocação", "Aprovado do concurso anterior tem **prioridade** no prazo de validade"),
        ("Função de confiança", "**Só servidores efetivos**"),
        ("Cargo em comissão", "Livre nomeação; **percentual mínimo** de servidores de carreira"),
        ("Ambos", "Só **direção, chefia e assessoramento**"),
        ("Estabilidade", "**3 anos** + **avaliação especial** de desempenho"),
        ("Perda do cargo do estável", "Sentença transitada; PAD; avaliação periódica (LC); excesso de despesa"),
        ("Cargo extinto", "**Disponibilidade** com remuneração **proporcional**"),
        ("Compulsória", "**75 anos**"),
    ]),
    key("Acumulação permitida (com compatibilidade de horários)",
        "**2 de professor**; **professor + técnico ou científico**; **2 de saúde** (profissões regulamentadas). Militar estadual: com professor ou "
        "saúde, prevalecendo a atividade militar."),
    h2("3. Súmulas"),
    bl("**SV 43**: sem ascensão a outra carreira sem concurso. **SV 44**: psicotécnico só por **lei**.",
       "Aprovado **dentro das vagas**: direito à nomeação (STF).",
       "**SV 5**: PAD sem advogado é válido. **SV 21**: sem depósito prévio para recurso.",
       "STJ: **591** (prova emprestada), **611** (denúncia anônima com sindicância), **641** (portaria sem detalhar fatos), **378** (desvio de "
       "função: só diferenças).",
       "Absolvição penal só vincula se negar **fato** ou **autoria**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Concurso: **2 + 2** (uma prorrogação).",
       "Estabilidade: **3 anos** + avaliação especial.",
       "Função de confiança: só **efetivos**.",
       "Estabilidade é no **serviço**, não no cargo.",
       "Cargo extinto: **disponibilidade proporcional**.",
       "Acumulação: professor e saúde.",
       "Compulsória: **75 anos**.",
       "PAD sem advogado: **válido** (SV 5)."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "AGENTES PÚBLICOS",
    "rootSub": "CF/88 · arts. 37 a 42",
    "left": [
        {"label": "Classificação", "items": ["Políticos e servidores", "Empregados e temporários", "Militares e colaboradores"]},
        {"label": "Concurso", "items": ["Validade de até 2 anos", "Uma prorrogação", "Direito à nomeação nas vagas"]},
        {"label": "Confiança e comissão", "items": ["Função: só efetivos", "Comissão: percentual mínimo", "Direção, chefia, assessoramento"]},
        {"label": "Súmulas do concurso", "items": ["SV 43: sem ascensão", "SV 44: psicotécnico por lei", "Idade só se justificada"]},
    ],
    "right": [
        {"label": "Estabilidade", "items": ["Três anos de exercício", "Avaliação especial", "Perda: art. 41, par. 1º"]},
        {"label": "Institutos", "items": ["Reintegração", "Disponibilidade", "Recondução e aproveitamento"]},
        {"label": "Acumulação", "items": ["Dois de professor", "Professor e técnico", "Dois de saúde"]},
        {"label": "PAD", "items": ["SV 5: sem advogado", "SV 21: sem depósito", "Instâncias independentes"]},
    ],
}

QUIZ = quiz([
    ("C", "O concurso público tem validade de até dois anos, prorrogável uma vez, por igual período.", "Art. 37, III."),
    ("E", "A estabilidade do servidor público é adquirida após dois anos de efetivo exercício.", "São três anos, com avaliação especial de desempenho."),
    ("C", "As funções de confiança são exercidas exclusivamente por servidores ocupantes de cargo efetivo.", "Art. 37, V."),
    ("E", "É permitida a acumulação de dois cargos de nível técnico, havendo compatibilidade de horários.", "Não há essa exceção no art. 37, XVI."),
    ("C", "Extinto o cargo, o servidor estável ficará em disponibilidade, com remuneração proporcional ao tempo de serviço.", "Art. 41, § 3º."),
    ("E", "A ausência de advogado no processo administrativo disciplinar gera nulidade, por ofensa à ampla defesa.", "Súmula Vinculante 5."),
    ("C", "Somente por lei se pode sujeitar a exame psicotécnico a habilitação de candidato a cargo público.", "Súmula Vinculante 44."),
    ("E", "A absolvição criminal por insuficiência de provas impede a aplicação de sanção disciplinar pelo mesmo fato.", "Só vinculam a absolvição por inexistência do fato ou negativa de autoria."),
    ("C", "O aprovado dentro do número de vagas tem direito subjetivo à nomeação.", "STF, Tema 161."),
    ("E", "É exigível depósito prévio para a interposição de recurso administrativo.", "Súmula Vinculante 21: é inconstitucional."),
], 10)

SOURCES = ["Constituição Federal, arts. 37 a 42; Súmulas Vinculantes 5, 21, 43 e 44; Súmulas 378, 591, 611 e 641 do STJ.", SRC_R]
