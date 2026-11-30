# -- coding: utf-8 --
"""Direito Administrativo · Princípios da Administração Pública — RESUMO (revisão)."""
from common import *

MATERIAL = material(
    "da-principios-01", "DA", "DA-02", "resumo",
    "Princípios da Administração Pública", "Direito Administrativo · Princípios",
    "administrativo_principios", "Administrativo_Principios_RESUMO.pdf",
    "Direito Administrativo  ·  Princípios",
    ["Princípios da", "Administração"], RES_SUB,
    RES_ITEMS("LIMPE, nepotismo, autotutela e princípios implícitos"),
    "Tópico do edital: Princípios do Direito Administrativo — Direito Administrativo",
    "Base: Constituição Federal (art. 37), Lei 9.784/1999 e súmulas do STF.", 35)

THEORY = [
    exam("O que a banca cobra",
         "**LIMPE**, o conteúdo de cada princípio, a **SV 13** e a **autotutela** (Súmulas 346 e 473; 5 anos)."),
    h2("1. LIMPE (art. 37)"),
    tb(["Princípio", "Ponto-chave"], [0.24, 0.76], [
        ("Legalidade", "Administração só faz o que a **lei permite**; particular, o que a lei **não proíbe**"),
        ("Impessoalidade", "**Finalidade** pública; **isonomia**; **sem promoção pessoal** (art. 37, § 1º); atos do órgão, não do agente"),
        ("Moralidade", "Ética, probidade, boa-fé; violação **invalida** o ato; ação popular e improbidade"),
        ("Publicidade", "Requisito de **eficácia**; sigilo só para segurança do Estado ou intimidade"),
        ("Eficiência", "Incluída pela **EC 19/1998**; não supera a legalidade"),
    ]),
    key("SV 13 — nepotismo",
        "Cônjuge, companheiro ou parente até o **3º grau** (inclusive afins) da autoridade nomeante ou de servidor em direção, chefia ou "
        "assessoramento: vedado em **cargo em comissão, de confiança ou função gratificada**, inclusive por **designações recíprocas**. "
        "Primo (4º grau) **não** entra; cargos **políticos**, em regra, **não**."),
    h2("2. Implícitos"),
    bl("**Autotutela**: **anula** o ilegal (de ofício) e **revoga** o inconveniente, respeitando direitos adquiridos (Súmulas 346 e 473).",
       "Anular ato favorável: **5 anos**, salvo **má-fé** (Lei 9.784, art. 54).",
       "**Razoabilidade/proporcionalidade**: adequação, necessidade, proporcionalidade em sentido estrito.",
       "**Motivação**: fatos + fundamentos jurídicos.",
       "**Continuidade**: serviço público não para.",
       "**Segurança jurídica**: confiança e boa-fé; sem retroagir nova interpretação.",
       "**Especialidade**: indireta só nas finalidades da lei. **Tutela**: controle finalístico, **sem hierarquia**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("LIMPE: **E** veio com a **EC 19/1998**.",
       "Publicidade = **eficácia**, não validade.",
       "Promoção pessoal na propaganda oficial fere a **impessoalidade**.",
       "Nepotismo: até o **3º grau**; inclui o **cruzado**.",
       "Nepotismo dispensa lei: decorre do art. 37.",
       "Autotutela: **anula** ilegal, **revoga** inconveniente.",
       "Prazo para anular ato favorável: **5 anos**, salvo má-fé.",
       "Direta × indireta: **tutela**, não hierarquia."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PRINCÍPIOS",
    "rootSub": "Administração Pública",
    "left": [
        {"label": "Legalidade", "items": ["Só o que a lei permite", "Juridicidade", "Decreto autônomo: art. 84, VI"]},
        {"label": "Impessoalidade", "items": ["Finalidade pública", "Isonomia", "Sem promoção pessoal"]},
        {"label": "Moralidade", "items": ["Ética e boa-fé", "Ação popular", "Nepotismo: SV 13"]},
        {"label": "Publicidade e eficiência", "items": ["Publicidade: eficácia", "Lei de Acesso à Informação", "Eficiência: EC 19/1998"]},
    ],
    "right": [
        {"label": "Autotutela", "items": ["Anula o ilegal", "Revoga por mérito", "Súmulas 346 e 473"]},
        {"label": "Prazo", "items": ["Cinco anos para anular", "Salvo má-fé", "Lei 9.784, art. 54"]},
        {"label": "Razoabilidade", "items": ["Adequação", "Necessidade", "Proporcionalidade"]},
        {"label": "Outros", "items": ["Continuidade", "Segurança jurídica", "Especialidade e tutela"]},
    ],
}

QUIZ = quiz([
    ("C", "O princípio da eficiência foi incluído no caput do art. 37 da Constituição pela EC 19/1998.",
     "Reforma administrativa."),
    ("E", "A publicidade é requisito de validade do ato administrativo.",
     "É requisito de eficácia."),
    ("C", "O ato praticado com o propósito de beneficiar terceiro determinado viola o princípio da impessoalidade, configurando desvio de finalidade.",
     "A finalidade deve ser sempre o interesse público."),
    ("E", "A nomeação de sobrinho da autoridade nomeante para cargo em comissão não configura nepotismo, por se tratar de parente de quarto grau.",
     "Sobrinho é parente de terceiro grau: a nomeação é vedada pela SV 13."),
    ("C", "A Administração pode anular seus próprios atos quando eivados de vícios que os tornem ilegais.",
     "Súmula 473 do STF."),
    ("E", "A revogação do ato administrativo fundamenta-se em vício de legalidade.",
     "A revogação decorre de conveniência ou oportunidade; o vício de legalidade leva à anulação."),
    ("C", "Salvo comprovada má-fé, decai em cinco anos o direito de a Administração anular atos de que decorram efeitos favoráveis aos destinatários.",
     "Lei 9.784/1999, art. 54."),
    ("E", "Entre a União e suas autarquias há relação de hierarquia.",
     "Há vinculação e controle finalístico (tutela)."),
    ("C", "A vedação ao nepotismo decorre diretamente dos princípios constitucionais, independentemente de lei.",
     "Entendimento do STF."),
    ("E", "Em razão do princípio da eficiência, o administrador pode afastar a aplicação da lei para alcançar melhores resultados.",
     "A eficiência atua dentro da legalidade."),
], 10)

SOURCES = ["Constituição Federal, art. 37; Lei 9.784/1999; STF, Súmulas 346 e 473 e Súmula Vinculante 13.", SRC_R]
