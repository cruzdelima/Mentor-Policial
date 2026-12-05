# -- coding: utf-8 --
"""Informática · Computação em nuvem — RESUMO (revisão)."""
from common import *
from info_nuvem_aprof import TOPIC

MATERIAL = material(
    "info-nuvem-01", "INFO", TOPIC, "resumo",
    "Computação em nuvem", "Informática · Redes e internet",
    "informatica_nuvem", "Informatica_Computacao_Nuvem_RESUMO.pdf",
    "Informática  ·  Redes e internet",
    ["Computação", "em nuvem"], RES_SUB,
    RES_ITEMS("características, IaaS, PaaS, SaaS e implantação"),
    "Tópico do edital: Computação na nuvem — Informática",
    "Base: NIST SP 800-145.", 20)

THEORY = [
    exam("O que a banca cobra", "**Características do NIST**, **IaaS, PaaS, SaaS** e **modelos de implantação**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**5 características**", "Autosserviço sob demanda; amplo acesso pela rede; agrupamento de recursos; elasticidade rápida; serviço medido"),
        ("**IaaS**", "Infraestrutura (VMs); cliente gerencia SO e aplicações"),
        ("**PaaS**", "Plataforma; cliente cuida do código e dos dados"),
        ("**SaaS**", "Software pronto (Gmail, Microsoft 365, Google Docs); provedor gerencia tudo"),
        ("**Implantação**", "Pública (aberta); privada (exclusiva, pode ser em terceiro); comunitária (interesses comuns); híbrida (combinação)"),
        ("**Prática**", "Sincronização não é backup; virtualização é a base; contêiner compartilha kernel"),
        ("**Riscos**", "Dependência de internet, lock-in, privacidade; responsabilidade compartilhada"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Elasticidade: **sobe e desce**.",
       "Serviço medido: **paga pelo uso**.",
       "IaaS: **máquina virtual**.",
       "PaaS: **plataforma** de desenvolvimento.",
       "SaaS: **Gmail**, Microsoft 365.",
       "Comunitária: **interesses comuns**.",
       "Privada **pode** ser em terceiro.",
       "Sincronizar **não é** backup."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "NUVEM",
    "rootSub": "NIST SP 800-145",
    "left": [
        {"label": "Características", "items": ["Autosserviço", "Acesso pela rede", "Pooling"]},
        {"label": "Mais duas", "items": ["Elasticidade", "Serviço medido", "Pay-as-you-go"]},
        {"label": "Serviço", "items": ["IaaS: VMs", "PaaS: plataforma", "SaaS: software"]},
        {"label": "Implantação", "items": ["Pública", "Privada", "Comunitária e híbrida"]},
    ],
    "right": [
        {"label": "Armazenamento", "items": ["OneDrive", "Google Drive", "Compartilhar"]},
        {"label": "Base técnica", "items": ["Virtualização", "Hipervisor", "Contêineres"]},
        {"label": "Vantagens", "items": ["OPEX", "Escalabilidade", "Disponibilidade"]},
        {"label": "Riscos", "items": ["Internet", "Lock-in", "Privacidade"]},
    ],
}

QUIZ = quiz([
    ("C", "O serviço medido permite cobrança conforme o uso efetivo dos recursos.", "Pay-as-you-go."),
    ("E", "No IaaS, o provedor é responsável pelas aplicações instaladas pelo cliente.", "O cliente gerencia SO e aplicações."),
    ("C", "O Google Docs é exemplo de SaaS.", "Software pronto."),
    ("E", "A nuvem híbrida é aquela compartilhada por organizações com objetivos comuns.", "Essa é a comunitária."),
    ("C", "A elasticidade permite liberar recursos quando a demanda diminui.", "Sobe e desce."),
    ("E", "A nuvem pública é de uso exclusivo de uma organização.", "Isso é a privada."),
    ("C", "A virtualização é tecnologia de base da computação em nuvem.", "Hipervisor."),
    ("E", "Arquivos apagados em um dispositivo sincronizado jamais são apagados na nuvem.", "A exclusão pode ser replicada."),
    ("C", "No PaaS, o cliente não gerencia o sistema operacional dos servidores.", "Cuida do código."),
    ("E", "A computação em nuvem elimina qualquer responsabilidade do cliente pela segurança dos seus dados.", "Responsabilidade compartilhada."),
], 10)

SOURCES = ["NIST SP 800-145.", SRC_R]
