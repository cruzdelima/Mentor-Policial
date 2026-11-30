# -- coding: utf-8 --
"""Direito Administrativo · Poderes administrativos e poder de polícia — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-poderes-01", "DA", "DA-06", "resumo",
    "Poderes administrativos e poder de polícia", "Direito Administrativo · Poderes administrativos",
    "administrativo_poderes", "Administrativo_Poderes_Administrativos_RESUMO.pdf",
    "Direito Administrativo  ·  Poderes administrativos",
    ["Poderes", "administrativos"], RES_SUB,
    RES_ITEMS("abuso, discricionariedade, hierarquia, disciplina e polícia"),
    "Tópico do edital: Poderes administrativos — Direito Administrativo",
    "Base: Constituição Federal, CTN (art. 78), Lei 9.784/1999 e STF.", 35)

THEORY = [
    exam("O que a banca cobra", "**Excesso × desvio**, **delegação e avocação**, **hierárquico × disciplinar** e **poder de polícia** (atributos e ciclo)."),
    h2("1. Quadro geral"),
    tb(["Poder", "Ponto-chave"], [0.24, 0.76], [
        ("Vinculado", "Sem margem de escolha"),
        ("Discricionário", "Mérito: **conveniência e oportunidade**; Judiciário controla só a legalidade (e motivos, razoabilidade)"),
        ("Regulamentar", "Decretos para **fiel execução** (indelegável); **decreto autônomo** (art. 84, VI) delegável"),
        ("Hierárquico", "Ordenar, fiscalizar, rever, **delegar** e **avocar** — dentro da mesma pessoa"),
        ("Disciplinar", "Punir **servidores** e **particulares com vínculo** (contratados), com processo"),
        ("Polícia", "Limitar direitos e atividades em favor do interesse público (CTN, art. 78); gera **taxa**"),
    ]),
    bl("**Excesso de poder**: fora da **competência**. **Desvio**: **finalidade** diversa.",
       "**Motivos determinantes**: motivo declarado vincula; motivo falso anula.",
       "**Indelegáveis** (Lei 9.784, art. 13): **atos normativos**, **recursos** e competência **exclusiva**.",
       "**Avocação**: excepcional, temporária e justificada.",
       "Delegação revogável a qualquer tempo; decisão considerada **do delegado**."),
    h2("2. Poder de polícia"),
    tb(["Item", "Resumo"], [0.28, 0.72], [
        ("Administrativa × judiciária", "Administrativa: **bens e atividades**, preventiva (PM ostensiva). Judiciária: **pessoas**, repressiva (PC, PF)"),
        ("Atributos", "**Discricionariedade**, **autoexecutoriedade** (exceto cobrança de multa), **coercibilidade**"),
        ("Ciclo", "**Ordem** (indelegável) → **consentimento** → **fiscalização** → **sanção**"),
        ("Delegação (Tema 532)", "Consentimento, fiscalização e sanção a estatal de direito privado, capital majoritariamente público, serviço público exclusivo, sem concorrência"),
        ("Prescrição federal", "**5 anos** (Lei 9.873/1999)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Excesso = **competência**; desvio = **finalidade**.",
       "Discricionário: Judiciário **não** entra no mérito.",
       "Regulamento de execução **não inova**.",
       "Não se delega: **norma, recurso, exclusiva**.",
       "Disciplinar alcança **contratados**; particular comum = **polícia**.",
       "Multa **não** é autoexecutória.",
       "Ordem de polícia **indelegável**.",
       "PM ostensiva = polícia **administrativa**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PODERES ADMINISTRATIVOS",
    "rootSub": "poderes-deveres",
    "left": [
        {"label": "Abuso", "items": ["Excesso: competência", "Desvio: finalidade", "Omissão"]},
        {"label": "Vinculado e discricionário", "items": ["Mérito: conveniência", "Controle de legalidade", "Motivos determinantes"]},
        {"label": "Regulamentar", "items": ["Fiel execução da lei", "Indelegável", "Decreto autônomo"]},
        {"label": "Hierárquico", "items": ["Ordenar e rever", "Delegar e avocar", "Não delega: norma e recurso"]},
    ],
    "right": [
        {"label": "Disciplinar", "items": ["Servidores", "Contratados", "Com processo e defesa"]},
        {"label": "Polícia", "items": ["CTN, art. 78", "Gera taxa", "Administrativa e judiciária"]},
        {"label": "Atributos", "items": ["Discricionariedade", "Autoexecutoriedade", "Coercibilidade"]},
        {"label": "Ciclo de polícia", "items": ["Ordem: indelegável", "Consentimento e fiscalização", "Sanção: Tema 532"]},
    ],
}

QUIZ = quiz([
    ("C", "O desvio de poder ocorre quando o agente, embora competente, pratica o ato com finalidade diversa da prevista em lei.", "Vício de finalidade."),
    ("E", "O poder regulamentar autoriza o chefe do Executivo a criar obrigações não previstas em lei.", "O regulamento de execução não inova."),
    ("C", "A decisão de recursos administrativos não pode ser objeto de delegação.", "Lei 9.784/1999, art. 13, II."),
    ("E", "A avocação de competências pode ser feita a qualquer tempo, independentemente de justificativa.", "É excepcional, temporária e justificada."),
    ("C", "O poder disciplinar permite aplicar sanções a empresa contratada pela Administração que descumpre o contrato.", "Particular com vínculo especial."),
    ("E", "A autoexecutoriedade autoriza a Administração a cobrar coercitivamente as multas, sem recorrer ao Judiciário.", "A cobrança forçada exige execução judicial."),
    ("C", "A fase de ordem do ciclo de polícia é indelegável.", "Depende de lei."),
    ("E", "A polícia judiciária tem caráter predominantemente preventivo e incide sobre bens e atividades.", "Essas são características da polícia administrativa."),
    ("C", "O Poder Judiciário não pode substituir a Administração no juízo de conveniência e oportunidade do ato discricionário.", "Controla apenas a legalidade."),
    ("E", "O exercício do poder de polícia não autoriza a cobrança de taxa.", "Autoriza: art. 145, II, da Constituição."),
], 10)

SOURCES = ["Constituição Federal, arts. 84 e 145; CTN, art. 78; Lei 9.784/1999, arts. 11 a 17; STF, Tema 532.", SRC_R]
