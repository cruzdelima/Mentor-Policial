# -- coding: utf-8 --
"""Direito Administrativo · Licitações e contratos (Lei 14.133/2021) — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-licitacoes-01", "DA", "DA-13", "resumo",
    "Licitações e contratos (Lei 14.133/2021)", "Direito Administrativo · Licitações e contratos",
    "administrativo_licitacoes", "Administrativo_Licitacoes_e_Contratos_RESUMO.pdf",
    "Direito Administrativo  ·  Licitações e contratos",
    ["Licitações e", "contratos"], RES_SUB,
    RES_ITEMS("modalidades, fases, contratação direta, contratos e sanções"),
    "Tópico do edital: Licitações e contratos: Lei 14.133/2021 — Direito Administrativo",
    "Base: Lei 14.133/2021.", 40)

THEORY = [
    exam("O que a banca cobra", "**Modalidades**, **ordem das fases**, **inexigibilidade × dispensa**, **25%** e **sanções**."),
    h2("1. Modalidades"),
    tb(["Modalidade", "Para quê", "Critério"], [0.22, 0.5, 0.28], [
        ("Pregão", "Bens e serviços **comuns** (inclui serviço comum de engenharia)", "Menor preço / maior desconto"),
        ("Concorrência", "Bens e serviços **especiais**, **obras** e engenharia", "Vários"),
        ("Concurso", "Trabalho técnico, científico ou artístico", "Melhor técnica ou conteúdo artístico"),
        ("Leilão", "Alienação de imóveis e móveis inservíveis ou apreendidos", "Maior lance"),
        ("Diálogo competitivo", "Soluções inovadoras com licitantes pré-selecionados", "Propostas finais"),
    ]),
    nt("Tomada de preços e convite **extintos**; proibido criar ou combinar modalidades."),
    h2("2. Fases (art. 17)"),
    p("**Preparatória → edital → propostas e lances → julgamento → habilitação → recursal → homologação.** Inversão (habilitação antes) só "
      "**motivada** e **prevista no edital**. Forma **eletrônica** preferencial. Recurso: **3 dias úteis**."),
    h2("3. Contratação direta"),
    tb(["", "Inexigibilidade", "Dispensa"], [0.18, 0.41, 0.41], [
        ("Ideia", "Competição **inviável**", "Competição possível; lei **permite** não licitar"),
        ("Rol", "Exemplificativo", "Taxativo"),
        ("Exemplos", "Fornecedor exclusivo; artista consagrado; notória especialização (não publicidade); credenciamento; imóvel singular",
         "Pequeno valor (R$ 100 mil engenharia; R$ 50 mil demais, atualizados); deserta/fracassada; **emergência** (até 1 ano, sem prorrogação)"),
    ]),
    h2("4. Contratos e sanções"),
    bl("Alteração unilateral: **25%**; reforma: acréscimos até **50%**.",
       "Contínuos: **5 anos**, prorrogáveis até **10**.",
       "Garantia: **5%** (até **10%**); grande vulto: seguro de até **30%**.",
       "Atraso da Administração **> 2 meses**: contratado pode suspender.",
       "Sanções: advertência; multa (**0,5% a 30%**); impedimento (**ente**, até **3 anos**); inidoneidade (**todos**, **3 a 6 anos**).",
       "Crimes: Código Penal, **arts. 337-E a 337-P**. Estatais: **Lei 13.303/2016**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**5** modalidades; sem tomada de preços e convite.",
       "Pregão: bens e serviços **comuns**.",
       "Julgamento **antes** da habilitação.",
       "Inexigível = **inviável**; dispensa = **permitida**.",
       "Emergência: até **1 ano**, sem prorrogar.",
       "Alteração: **25%** (50% acréscimo em reforma).",
       "Impedimento: **ente, 3 anos**; inidoneidade: **todos, 3 a 6**.",
       "Recurso: **3 dias úteis**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 14.133/2021",
    "rootSub": "licitações e contratos",
    "left": [
        {"label": "Modalidades", "items": ["Pregão e concorrência", "Concurso e leilão", "Diálogo competitivo"]},
        {"label": "Extintas", "items": ["Tomada de preços", "Convite", "Vedado combinar"]},
        {"label": "Fases", "items": ["Julgamento antes", "Habilitação depois", "Forma eletrônica"]},
        {"label": "Inexigibilidade", "items": ["Competição inviável", "Fornecedor exclusivo", "Notória especialização"]},
    ],
    "right": [
        {"label": "Dispensa", "items": ["Rol taxativo", "Pequeno valor", "Emergência: um ano"]},
        {"label": "Contratos", "items": ["Alteração de 25%", "Reforma: 50% acréscimo", "Contínuos: 5 a 10 anos"]},
        {"label": "Sanções", "items": ["Advertência e multa", "Impedimento: 3 anos", "Inidoneidade: 3 a 6"]},
        {"label": "Outros", "items": ["Recurso: 3 dias úteis", "Crimes no Código Penal", "Estatais: Lei 13.303"]},
    ],
}

QUIZ = quiz([
    ("C", "O diálogo competitivo é modalidade de licitação prevista na Lei 14.133/2021.", "Art. 28, V."),
    ("E", "O convite é modalidade de licitação para contratações de pequeno valor na Lei 14.133/2021.", "O convite foi extinto."),
    ("C", "Em regra, a fase de julgamento antecede a de habilitação.", "Art. 17."),
    ("E", "A dispensa de licitação decorre da inviabilidade de competição.", "Inviabilidade de competição é inexigibilidade."),
    ("C", "A contratação de fornecedor exclusivo é hipótese de inexigibilidade.", "Art. 74, I."),
    ("E", "O contrato emergencial pode ser prorrogado sucessivamente enquanto durar a situação.", "Prazo máximo de um ano, vedada a prorrogação."),
    ("C", "O contratado é obrigado a aceitar acréscimos ou supressões de até 25% do valor inicial atualizado.", "Art. 125."),
    ("E", "O impedimento de licitar e contratar abrange todos os entes federativos.", "Vale no âmbito do ente que aplicou; a inidoneidade é que alcança todos."),
    ("C", "O prazo de recurso contra o julgamento das propostas é de três dias úteis.", "Art. 165."),
    ("E", "O leilão é a modalidade adequada para a aquisição de bens comuns.", "Para bens comuns, o pregão; o leilão serve à alienação."),
], 10)

SOURCES = ["Lei 14.133/2021; Código Penal, arts. 337-E a 337-P.", SRC_R]
