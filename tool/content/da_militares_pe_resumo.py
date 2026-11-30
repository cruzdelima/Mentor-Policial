# -- coding: utf-8 --
"""Direito Administrativo · Estatuto dos Militares de PE (Lei 6.783/1974) — RESUMO (revisão)."""
from common import *
from da_militares_pe_aprof import TOPIC, TOPIC_BM

MATERIAL = material(
    "da-militares-pe-01", "DA", TOPIC, "resumo",
    "Estatuto dos Militares de Pernambuco (Lei 6.783/1974)", "Direito Administrativo · Legislação de Pernambuco",
    "administrativo_militares_pe", "Administrativo_Estatuto_Militares_PE_RESUMO.pdf",
    "Legislação de PE  ·  Lei 6.783/1974",
    ["Estatuto dos Militares", "de Pernambuco"], RES_SUB,
    RES_ITEMS("hierarquia, conselhos, prerrogativas, agregação e exclusão"),
    "Tópico do edital: Estatuto dos Militares de PE (Lei 6.783/1974) — CFO PMPE e CFO CBMPE",
    "Base: Lei estadual 6.783/1974, com as alterações até a LC 460/2021.", 30)
MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("O que a banca cobra", "Hierarquia e disciplina, **posto x graduação**, **conselhos**, **prerrogativas**, **agregação** e **exclusão**."),
    h2("1. Base da carreira"),
    bl("PM: **subordinada ao Governador**; força auxiliar e reserva do Exército; militares são **categoria especial** de servidores.",
       "Situações: **ativa**; **reserva remunerada** (pode ser convocada); **reformado** (dispensado em definitivo).",
       "Hierarquia: por **postos e graduações**; no mesmo grau, **antiguidade**. Disciplina vale para ativa, reserva e reformados.",
       "**Posto** = oficial, ato do **Governador**; **graduação** = praça, ato do **Comandante-Geral**.",
       "**Praças especiais**: Aspirante (acima de todas as praças) e Aluno-Oficial (acima do Subtenente).",
       "Ativa: **vedado comerciar**, salvo acionista ou quotista; manifestações **coletivas** proibidas."),
    h2("2. Deveres, conselhos e direitos"),
    tb(["Tema", "Regra"], [0.34, 0.66], [
        ("Ética", "Violação **mais grave** quanto **maior** o grau"),
        ("Crime + transgressão", "Aplica-se **só a pena do crime**"),
        ("Prisão disciplinar", "Até **30 dias**"),
        ("Conselho de Justificação", "**Oficial**; julga o **TJPE**"),
        ("Conselho de Disciplina", "**Aspirante e praça estável**; julga o **Comandante-Geral**"),
        ("Recurso administrativo", "**15 dias** (quota e Quadro de Acesso) ou **120 dias**; nunca coletivo"),
        ("Estabilidade da praça", "**10 anos** de efetivo serviço"),
        ("Promoção", "Antiguidade e merecimento; **bravura** sem vaga; post mortem; preterição"),
        ("Núpcias / luto", "**8 dias**; instalação até **10**; trânsito até **30**"),
        ("Licença especial", "**6 meses** por **decênio**"),
        ("Interesse particular", "Mais de **10 anos**; sem remuneração e sem contar tempo"),
    ]),
    nt("Prerrogativa: preso por autoridade policial **só em flagrante**, com entrega **imediata** à autoridade militar; dispensa de **júri**."),
    h2("3. Situações especiais e exclusão"),
    bl("**Agregação**: sem número; **não abre vaga**; adido com a sigla **Ag**; só concorre por **antiguidade**.",
       "**Excedente**: transitório e automático (ex.: bravura sem vaga). **Reversão**: o agregado volta ao quadro.",
       "**Ausente**: mais de **24 horas**; **desaparecido**: mais de **8 dias**; **extraviado**: mais de **30 dias**.",
       "Exclusão: reserva, reforma, **demissão** (só **oficial**), perda do posto e patente (**TJPE**), **licenciamento** (só **praça**), "
       "exclusão a bem da disciplina, deserção, falecimento, extravio.",
       "Reforma é sempre **de ofício**; incapaz para a atividade-fim pode ser **readaptado**.",
       "Licença para interesse particular e tempo como **desertor** não contam para nada."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Hierarquia e disciplina: **base**.",
       "Posto: **Governador**.",
       "Graduação: **Comandante-Geral**.",
       "Crime + transgressão: **só o crime**.",
       "Justificação: oficial, **TJPE**.",
       "Disciplina: praça estável.",
       "Agregação **não abre vaga**.",
       "Demissão: **oficial**; licenciamento: **praça**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 6.783/1974",
    "rootSub": "Estatuto dos Militares de PE",
    "left": [
        {"label": "Hierarquia", "items": ["Postos e graduações", "Antiguidade desempata", "Praças especiais"]},
        {"label": "Deveres", "items": ["Valor e ética", "Sem comércio na ativa", "Sem manifestação coletiva"]},
        {"label": "Violação", "items": ["Crime ou transgressão", "Só a pena do crime", "Prisão até 30 dias"]},
        {"label": "Conselhos", "items": ["Justificação: oficial", "Disciplina: praça estável", "TJPE e Comandante"]},
    ],
    "right": [
        {"label": "Direitos", "items": ["Estabilidade: 10 anos", "Licença especial", "Recurso: 15 ou 120 dias"]},
        {"label": "Prerrogativas", "items": ["Prisão só em flagrante", "Entrega imediata", "Dispensa do júri"]},
        {"label": "Situações", "items": ["Agregação sem vaga", "Ausente: 24 horas", "Extraviado: 30 dias"]},
        {"label": "Exclusão", "items": ["Demissão: oficial", "Licenciamento: praça", "Reforma de ofício"]},
    ],
}

QUIZ = quiz([
    ("C", "A graduação é o grau hierárquico da praça, conferido por ato do Comandante-Geral.", "Art. 14, § 2º."),
    ("E", "O Aspirante a Oficial não é considerado praça especial.", "Aspirantes e Alunos-Oficiais são praças especiais (art. 14, § 3º)."),
    ("C", "No concurso de crime militar e de transgressão disciplinar, aplica-se somente a pena relativa ao crime.", "Art. 40, § 2º."),
    ("E", "O Conselho de Disciplina destina-se aos oficiais presumivelmente incapazes de permanecer na ativa.", "Aos oficiais destina-se o Conselho de Justificação."),
    ("C", "A estabilidade é direito da praça com dez ou mais anos de tempo de efetivo serviço.", "Art. 49, IV, a."),
    ("E", "O pedido de reconsideração pode ser apresentado coletivamente quando o ato atingir vários militares.", "Não pode ser coletivo (art. 50, § 2º)."),
    ("C", "O militar agregado permanece sem número na escala hierárquica, e a agregação não abre vaga.", "Art. 75."),
    ("E", "O licenciamento do serviço ativo aplica-se aos oficiais e às praças.", "Somente às praças (art. 109)."),
    ("C", "A passagem do militar à inatividade mediante reforma efetua-se de ofício.", "Art. 93."),
    ("E", "O militar desaparecido é considerado extraviado após oito dias.", "Após trinta dias de desaparecimento (art. 84)."),
], 10)

SOURCES = ["Lei estadual 6.783/1974 (PE), com as alterações até a LC 460/2021; Constituição Federal, art. 14, § 8º.", SRC_R]
