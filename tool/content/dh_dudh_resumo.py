# -- coding: utf-8 --
"""Direitos Humanos · Declaração Universal dos Direitos Humanos — RESUMO (revisão)."""
from common import *
from dh_dudh_aprof import TOPIC

MATERIAL = material(
    "dh-dudh-01", "DH", TOPIC, "resumo",
    "Declaração Universal dos Direitos Humanos", "Direitos Humanos · Sistema global",
    "direitos_humanos_dudh", "Direitos_Humanos_DUDH_RESUMO.pdf",
    "Direitos Humanos  ·  DUDH (1948)",
    ["Declaração Universal", "dos Direitos Humanos"], RES_SUB,
    RES_ITEMS("natureza, artigos clássicos e pegadinhas"),
    "Tópico do edital: Declaração Universal dos Direitos Humanos — Direitos Humanos",
    "Base: DUDH, Resolução 217-A (III) da ONU, 1948.", 25)

THEORY = [
    exam("O que a banca cobra", "A **letra** dos artigos clássicos e a **natureza** de resolução (soft law)."),
    h2("1. Origem e estrutura"),
    bl("Assembleia Geral da ONU, **10/12/1948**, Paris, Resolução **217-A (III)**: 48 votos a favor, 0 contra, 8 abstenções.",
       "**Resolução**, não tratado; muitos preceitos valem como **costume internacional**.",
       "Com os dois Pactos de 1966, forma a **Carta Internacional de Direitos Humanos**.",
       "Arts. 1º e 2º: liberdade, igualdade e **não discriminação**; 3º a 21: civis e políticos; 22 a 27: sociais e culturais; 28 a 30: ordem, "
       "deveres e interpretação."),
    h2("2. Artigos que mais caem"),
    tb(["Artigo", "Regra"], [0.14, 0.86], [
        ("**5º**", "Proibição de **tortura** e de tratamento cruel, desumano ou degradante"),
        ("**9º**", "Ninguém **arbitrariamente** preso, detido ou **exilado**"),
        ("**11**", "**Presunção de inocência**; irretroatividade da lei penal mais grave"),
        ("**13**", "Locomoção interna; **sair** de qualquer país e **regressar** ao seu"),
        ("**14**", "**Asilo**, salvo crimes de **direito comum**"),
        ("**15**", "**Nacionalidade**; vedada a privação arbitrária; direito de **mudar**"),
        ("**16**", "Casamento: **maior idade**, **livre e pleno** consentimento"),
        ("**20**", "Reunião e associação **pacíficas**; ninguém **obrigado** a associar-se"),
        ("**21**", "Eleições periódicas, sufrágio universal, **voto secreto**"),
        ("**24**", "Repouso, lazer e **férias remuneradas** periódicas"),
        ("**26**", "Instrução **gratuita** nos graus elementares; **elementar obrigatória**; **pais** escolhem"),
        ("**29**", "**Deveres** com a comunidade; limites **só por lei**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**10/12/1948**, Paris.",
       "Resolução: **soft law**.",
       "Asilo: não para crime **comum**.",
       "Sair e **voltar**, não entrar.",
       "Ninguém obrigado a associar-se.",
       "Instrução elementar **obrigatória**.",
       "Pais escolhem a instrução.",
       "Limites só **por lei**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DUDH",
    "rootSub": "Declaração Universal de 1948",
    "left": [
        {"label": "Origem", "items": ["Assembleia Geral da ONU", "10 de dezembro de 1948", "Resolução 217-A"]},
        {"label": "Natureza", "items": ["Não é tratado", "Costume internacional", "Carta Internacional"]},
        {"label": "Liberdades", "items": ["Vida e segurança", "Sem tortura", "Sem prisão arbitrária"]},
        {"label": "Garantias", "items": ["Presunção de inocência", "Asilo, salvo crime comum", "Nacionalidade"]},
    ],
    "right": [
        {"label": "Família", "items": ["Maior idade", "Consentimento livre", "Núcleo da sociedade"]},
        {"label": "Política", "items": ["Eleições periódicas", "Voto secreto", "Acesso ao serviço público"]},
        {"label": "Sociais", "items": ["Trabalho e sindicato", "Férias remuneradas", "Instrução gratuita"]},
        {"label": "Limites", "items": ["Deveres comunitários", "Restrição só por lei", "Propósitos da ONU"]},
    ],
}

QUIZ = quiz([
    ("C", "A DUDH foi proclamada por resolução da Assembleia Geral da ONU, e não por tratado.", "Resolução 217-A (III), de 1948."),
    ("E", "A DUDH foi aprovada por unanimidade, sem abstenções.", "Houve oito abstenções e nenhum voto contrário."),
    ("C", "Ninguém será arbitrariamente preso, detido ou exilado.", "Art. 9º."),
    ("E", "O asilo pode ser invocado por qualquer pessoa perseguida, inclusive por crime de direito comum.", "Não pode ser invocado nesses casos (art. 14, 2)."),
    ("C", "Toda pessoa tem o direito de deixar qualquer país, inclusive o próprio, e a ele regressar.", "Art. 13, 2."),
    ("E", "Segundo a DUDH, toda pessoa pode ser obrigada a fazer parte de associação, se a lei assim determinar.", "Ninguém pode ser obrigado (art. 20, 2)."),
    ("C", "A instrução elementar será obrigatória.", "Art. 26, 1."),
    ("E", "A DUDH só protege direitos civis e políticos.", "Também os econômicos, sociais e culturais (arts. 22 a 27)."),
    ("C", "A DUDH prevê que toda pessoa tem deveres para com a comunidade.", "Art. 29, 1."),
    ("E", "A DUDH assegura o casamento a partir dos dezesseis anos.", "Fala em homens e mulheres de maior idade, sem fixar idade (art. 16)."),
], 10)

SOURCES = ["Declaração Universal dos Direitos Humanos (1948).", SRC_R]
