# -- coding: utf-8 --
"""Informática · Segurança da informação: princípios e conceitos — RESUMO (revisão)."""
from common import *
from info_seguranca_aprof import TOPIC

MATERIAL = material(
    "info-seguranca-01", "INFO", TOPIC, "resumo",
    "Segurança da informação: princípios e conceitos", "Informática · Segurança da informação",
    "informatica_seguranca", "Informatica_Seguranca_Principios_RESUMO.pdf",
    "Informática  ·  Segurança da informação",
    ["Segurança da informação:", "princípios e conceitos"], RES_SUB,
    RES_ITEMS("princípios, risco, controles e autenticação"),
    "Tópico do edital: Noções de segurança da informação — Informática",
    "Base: ISO/IEC 27001 e 27002; CERT.br; LAI.", 20)

THEORY = [
    exam("O que a banca cobra", "**Princípio violado**, **mecanismo x princípio**, **risco** e **autenticação**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**CID**", "Confidencialidade (sigilo); integridade (sem alteração); disponibilidade (acessível)"),
        ("**Mais dois**", "Autenticidade (origem); não repúdio (não pode negar)"),
        ("**Mecanismos**", "Criptografia: sigilo; hash: integridade; backup: disponibilidade; assinatura: autenticidade, integridade e não repúdio"),
        ("**Risco**", "Ameaça explora vulnerabilidade; probabilidade x impacto; nunca zero"),
        ("**Tratamento**", "Mitigar, transferir (seguro), evitar, aceitar"),
        ("**Controles**", "Físicos, lógicos, administrativos; preventivos, detectivos, corretivos"),
        ("**Fatores**", "Sabe (senha), tem (token), é (biometria); MFA = tipos diferentes"),
        ("**Acesso**", "Menor privilégio; need to know; DAC, MAC, RBAC"),
        ("**Gestão**", "PSI da alta direção; 27001 certificável; 27002 boas práticas"),
        ("**LAI**", "Ultrassecreta 25; secreta 15; reservada 5 anos"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Vazamento: **confidencialidade**.",
       "Adulteração: **integridade**.",
       "DoS: **disponibilidade**.",
       "Assinatura: **não dá sigilo**.",
       "Senha + PIN: **não é MFA**.",
       "Vulnerabilidade: **fraqueza**.",
       "Seguro: **transfere** o risco.",
       "LAI: **25, 15, 5**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SEGURANÇA",
    "rootSub": "Princípios e conceitos",
    "left": [
        {"label": "CID", "items": ["Confidencialidade", "Integridade", "Disponibilidade"]},
        {"label": "Mais princípios", "items": ["Autenticidade", "Não repúdio", "Legalidade"]},
        {"label": "Risco", "items": ["Ameaça", "Vulnerabilidade", "Impacto"]},
        {"label": "Tratamento", "items": ["Mitigar", "Transferir", "Aceitar"]},
    ],
    "right": [
        {"label": "Controles", "items": ["Físicos", "Lógicos", "Administrativos"]},
        {"label": "Fatores", "items": ["Sabe", "Tem", "É"]},
        {"label": "Acesso", "items": ["Menor privilégio", "Need to know", "RBAC"]},
        {"label": "Gestão", "items": ["PSI", "ISO 27001", "LAI"]},
    ],
}

QUIZ = quiz([
    ("C", "Um ataque de negação de serviço compromete a disponibilidade.", "Sistema fora do ar."),
    ("E", "O hash garante a confidencialidade da mensagem.", "Garante integridade."),
    ("C", "Senha e token físico configuram dois fatores de autenticação.", "Sabe + tem."),
    ("E", "Ameaça é a fraqueza explorável de um ativo.", "Isso é vulnerabilidade."),
    ("C", "O princípio do menor privilégio limita as permissões ao necessário para a função.", "Mínimo necessário."),
    ("E", "O não repúdio garante que apenas pessoas autorizadas acessem a informação.", "Isso é confidencialidade."),
    ("C", "A informação ultrassecreta pode ter sigilo de até 25 anos pela LAI.", "Prazo máximo."),
    ("E", "Treinamentos de conscientização são exemplos de controles físicos.", "São administrativos."),
    ("C", "A assinatura digital garante autenticidade, integridade e não repúdio.", "Mas não sigilo."),
    ("E", "No RBAC, o próprio dono de cada arquivo define livremente quem pode acessá-lo.", "Isso é o DAC; RBAC usa papéis."),
], 10)

SOURCES = ["ISO/IEC 27001 e 27002; CERT.br; Lei 12.527/2011.", SRC_R]
