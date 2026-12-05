# -- coding: utf-8 --
"""Informática · Criptografia, assinatura e certificado digital — RESUMO (revisão)."""
from common import *
from info_cripto_aprof import TOPIC

MATERIAL = material(
    "info-cripto-01", "INFO", TOPIC, "resumo",
    "Criptografia, assinatura e certificado digital", "Informática · Segurança da informação",
    "informatica_criptografia", "Informatica_Criptografia_Certificado_RESUMO.pdf",
    "Informática  ·  Segurança da informação",
    ["Criptografia, assinatura", "e certificado digital"], RES_SUB,
    RES_ITEMS("chaves, hash, assinatura e ICP-Brasil"),
    "Tópico do edital: Criptografia e certificação digital — Informática",
    "Base: MP 2.200-2/2001; Lei 14.063/2020; ITI.", 25)

THEORY = [
    exam("O que a banca cobra", "**Qual chave** em cada operação, **hash**, **o que a assinatura garante** e **certificado**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Simétrica**", "Uma chave; rápida; problema de distribuição; AES, 3DES"),
        ("**Assimétrica**", "Par pública e privada; lenta; RSA, ECC"),
        ("**Sigilo**", "Cifra com a pública do destinatário; decifra com a privada dele"),
        ("**Assinatura**", "Hash cifrado com a privada do remetente; verifica com a pública dele"),
        ("**Garante**", "Assinatura: autenticidade, integridade, não repúdio; não sigilo"),
        ("**Hash**", "Tamanho fixo, mão única, integridade; SHA-256 seguro; MD5 e SHA-1 inseguros"),
        ("**Certificado**", "Liga chave pública ao titular; assinado pela AC; X.509; LCR"),
        ("**ICP-Brasil**", "AC Raiz: ITI; AR identifica; presunção de veracidade"),
        ("**A1 x A3**", "A1: software, até 1 ano; A3: token ou cartão"),
        ("**Lei 14.063**", "Simples; avançada (gov.br); qualificada (ICP-Brasil)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Sigilo: **pública do destinatário**.",
       "Assinar: **privada do remetente**.",
       "Verificar: **pública do remetente**.",
       "Assinatura: **sem sigilo**.",
       "Hash: **mão única**.",
       "Certificado: **chave pública**.",
       "AC Raiz: **ITI**.",
       "gov.br: **avançada**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIPTOGRAFIA",
    "rootSub": "Assinatura e certificado",
    "left": [
        {"label": "Simétrica", "items": ["Uma chave", "Rápida", "AES"]},
        {"label": "Assimétrica", "items": ["Par de chaves", "Lenta", "RSA"]},
        {"label": "Sigilo", "items": ["Pública do destino", "Privada decifra", "TLS: híbrida"]},
        {"label": "Hash", "items": ["Tamanho fixo", "Mão única", "SHA-256"]},
    ],
    "right": [
        {"label": "Assinatura", "items": ["Privada assina", "Pública verifica", "Sem sigilo"]},
        {"label": "Certificado", "items": ["Chave pública", "Assinado pela AC", "LCR"]},
        {"label": "ICP-Brasil", "items": ["AC Raiz: ITI", "AR identifica", "A1 e A3"]},
        {"label": "Lei 14.063", "items": ["Simples", "Avançada: gov.br", "Qualificada"]},
    ],
}

QUIZ = quiz([
    ("C", "A assinatura digital utiliza a chave privada do signatário.", "Verificação com a pública."),
    ("E", "O destinatário decifra uma mensagem sigilosa com a chave pública do remetente.", "Com a própria chave privada."),
    ("C", "O hash é utilizado para verificar a integridade de arquivos.", "Resumo comparável."),
    ("E", "A criptografia simétrica utiliza um par de chaves, uma pública e outra privada.", "Isso é a assimétrica."),
    ("C", "O certificado A1 é armazenado em software.", "A3 em hardware."),
    ("E", "A autoridade de registro é a responsável por assinar os certificados na ICP-Brasil.", "Quem assina é a AC; a AR identifica."),
    ("C", "O RSA é algoritmo de criptografia assimétrica.", "Chave pública."),
    ("E", "O hash permite recuperar o conteúdo original da mensagem.", "Mão única."),
    ("C", "A assinatura eletrônica qualificada exige certificado ICP-Brasil.", "Lei 14.063/2020."),
    ("E", "A assinatura digital torna o conteúdo do documento ilegível para terceiros.", "Não garante sigilo."),
], 10)

SOURCES = ["MP 2.200-2/2001; Lei 14.063/2020; ITI.", SRC_R]
