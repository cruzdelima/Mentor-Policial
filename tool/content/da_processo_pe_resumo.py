# -- coding: utf-8 --
"""Direito Administrativo · Processo administrativo estadual de PE (Lei 11.781/2000) — RESUMO (revisão)."""
from common import *
from da_processo_pe_aprof import TOPIC

MATERIAL = material(
    "da-processo-pe-01", "DA", TOPIC, "resumo",
    "Processo administrativo estadual (Lei 11.781/2000)", "Direito Administrativo · Legislação de Pernambuco",
    "administrativo_processo_pe", "Administrativo_Processo_PE_RESUMO.pdf",
    "Direito Administrativo  ·  Lei 11.781/2000",
    ["Processo administrativo", "de Pernambuco"], RES_SUB,
    RES_ITEMS("prazos, dias úteis, avocação, decadência e recurso"),
    "Tópico do edital: Processo administrativo estadual (Lei 11.781/2000) — Direito Administrativo",
    "Base: Lei estadual 11.781/2000, atualizada até a Lei 19.184/2026.", 30)

THEORY = [
    exam("O que a banca cobra", "As **diferenças** em relação à lei federal 9.784: princípios, **prazos**, **dias úteis**, recesso, avocação e decadência."),
    h2("1. Alcance, princípios e competência"),
    bl("Administração estadual **direta, indireta e fundacional**; processos específicos seguem lei própria (aplicação **subsidiária**).",
       "Art. 2º: traz **impessoalidade**; **não** traz eficiência (o inverso da lei federal).",
       "Advogado **facultativo**; capazes os **maiores de 18**; recusa imotivada de documentos é **vedada**.",
       "Indelegáveis: **atos normativos**, **recursos** e competência **exclusiva**.",
       "Avocação: excepcional, temporária e **não se repete no exercício financeiro**.",
       "Sem competência específica: começa na autoridade de **menor** grau.",
       "Impedido que não comunica comete **falta grave**; suspeição indeferida: recurso **sem efeito suspensivo**."),
    h2("2. Prazos e números"),
    tb(["Ato", "Prazo"], [0.55, 0.45], [
        ("Prazo geral (art. 24)", "**5 dias**, dilatável **até 30**"),
        ("Antecedência da intimação", "**3 dias úteis**"),
        ("Parecer obrigatório", "**15 dias**"),
        ("Alegações finais", "**5 a 10 dias**"),
        ("Decidir após a instrução", "**30 dias**"),
        ("Reconsideração", "**5 dias**"),
        ("Recurso", "**10 dias**"),
        ("Julgar o recurso", "**30 dias**, prorrogável por igual"),
        ("Alegações de outros interessados", "**5 dias úteis**"),
        ("Decadência para anular", "**5 anos**, salvo má-fé"),
    ]),
    nt("Prazos em dias contam **só dias úteis**; suspensão de **20/12 a 20/1** (não vale para licitações)."),
    h2("3. Decisão e recurso"),
    bl("Deve **anular** o ilegal; pode **revogar** o inconveniente; pode **convalidar** defeito sanável.",
       "Parecer **vinculante** atrasado: processo **para**; não vinculante: **segue**.",
       "Recurso: legalidade e mérito; **sem caução**; até **três instâncias**; em regra **sem efeito suspensivo**.",
       "Órgão incompetente: não conhece, indica o competente e **devolve o prazo**.",
       "Possível **reformatio in pejus**: recorrente é cientificado antes.",
       "Revisão de sanção **a qualquer tempo**, com fatos novos, **sem agravamento**.",
       "Sanção só depois de **ultrapassadas as instâncias recursais**.",
       "**Prioridade**: 60+, deficiência, mobilidade reduzida, câncer e doença grave, doença rara, TEA, ostomizados."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Impessoalidade **sim**; eficiência **não**.",
       "Prazo geral: **5**, até **30**.",
       "Intimação: **3 dias úteis**.",
       "Dias **úteis**; recesso 20/12 a 20/1.",
       "Avocação não se repete no **exercício**.",
       "Decadência: **5 anos**.",
       "Recurso: **10** dias; decide em **30**.",
       "Revisão nunca **agrava**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 11.781/2000",
    "rootSub": "Processo administrativo de PE",
    "left": [
        {"label": "Princípios", "items": ["Impessoalidade: sim", "Eficiência: não", "Aplicação subsidiária"]},
        {"label": "Competência", "items": ["Recurso é indelegável", "Avocação temporária", "Menor grau inicia"]},
        {"label": "Prazos", "items": ["Geral: 5 até 30 dias", "Intimação: 3 dias úteis", "Alegações: 5 a 10 dias"]},
        {"label": "Contagem", "items": ["Só dias úteis", "Recesso de fim de ano", "Licitação não suspende"]},
    ],
    "right": [
        {"label": "Decisão", "items": ["Decidir em 30 dias", "Motivação obrigatória", "Parecer vinculante para"]},
        {"label": "Invalidação", "items": ["Anula o ilegal", "Revoga o inconveniente", "Decadência: 5 anos"]},
        {"label": "Recurso", "items": ["Dez dias", "Três instâncias", "Sem efeito suspensivo"]},
        {"label": "Sanção", "items": ["Após as instâncias", "Revisão sem agravar", "Prioridade legal"]},
    ],
}

QUIZ = quiz([
    ("C", "A Lei 11.781/2000 prevê expressamente o princípio da impessoalidade em seu art. 2º.", "Diferentemente da lei federal, que lista a eficiência."),
    ("E", "O prazo geral de cinco dias para a prática de atos no processo pode ser dilatado, no máximo, até o dobro.", "Na lei de PE, até trinta dias (art. 24)."),
    ("C", "Na contagem de prazos fixados em dias, computam-se somente os dias úteis.", "Art. 66, § 2º."),
    ("E", "A avocação de competência pode repetir-se livremente no mesmo exercício financeiro.", "Não se repetirá durante o exercício financeiro do órgão (art. 15)."),
    ("C", "Suspende-se o curso dos prazos processuais entre 20 de dezembro e 20 de janeiro, inclusive, exceto nos processos de licitação.", "Art. 67."),
    ("E", "O direito de anular atos favoráveis aos destinatários decai em dez anos, segundo a redação atual da lei.", "Desde a Lei 18.570/2024, o prazo é de cinco anos."),
    ("C", "O recurso administrativo tramita por, no máximo, três instâncias, salvo disposição legal diversa.", "Art. 57."),
    ("E", "O recurso administrativo tem, em regra, efeito suspensivo.", "Em regra, não tem (art. 61)."),
    ("C", "As sanções serão aplicadas depois de ultrapassadas as instâncias administrativas recursais.", "Art. 68, parágrafo único."),
    ("E", "Da revisão de processo de que resultou sanção pode resultar agravamento da penalidade.", "É vedado o agravamento (art. 65, parágrafo único)."),
], 10)

SOURCES = ["Lei estadual 11.781/2000 (PE), com as alterações até 2026; Lei federal 9.784/1999 (comparação).", SRC_R]
