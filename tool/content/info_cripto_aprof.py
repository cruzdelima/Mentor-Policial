# -- coding: utf-8 --
"""Informática · Criptografia, assinatura e certificado digital — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-14"

MATERIAL = material(
    "info-cripto-02", "INFO", TOPIC, "aprofundado",
    "Criptografia, assinatura e certificado digital", "Informática · Segurança da informação",
    "informatica_criptografia_aprofundado", "Informatica_Criptografia_Certificado_APROFUNDADO.pdf",
    "Informática  ·  Segurança da informação",
    ["Criptografia, assinatura", "e certificado digital"],
    ["Criptografia simétrica e assimétrica, hash, assinatura digital, certificados, ICP-Brasil,",
     "assinaturas eletrônicas da Lei 14.063/2020, com 20 questões no estilo Cebraspe."],
    [("01", "Criptografia", "simétrica, assimétrica e híbrida"),
     ("02", "Hash", "resumo de mão única e integridade"),
     ("03", "Assinatura digital", "como se assina e o que ela garante"),
     ("04", "Certificado digital", "autoridades certificadoras, ICP-Brasil, A1 e A3"),
     ("05", "Assinaturas eletrônicas", "simples, avançada e qualificada (Lei 14.063/2020)"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Criptografia, assinatura digital e certificação digital — Informática",
    "Base: MP 2.200-2/2001; Lei 14.063/2020; ITI (ICP-Brasil); Stallings, Criptografia e segurança de redes.", 120)

THEORY = [
    exam("Como estudar este material",
         "O núcleo do assunto é saber **qual chave** se usa em cada operação. Grave: para **sigilo**, cifra-se com a chave **pública do destinatário**; "
         "para **assinar**, usa-se a chave **privada do remetente**. Quase todo item difícil troca essas chaves."),

    h2("1. Criptografia"),
    p("**Criptografia** transforma o texto claro em texto **cifrado**, ininteligível para quem não tem a **chave**. A segurança está no **sigilo da chave**, "
      "não no do algoritmo (os algoritmos são públicos). **Criptoanálise** é a tentativa de quebrar a cifra; o **ataque de força bruta** testa todas as "
      "chaves possíveis, por isso chaves longas são mais seguras."),
    tb(["", "Simétrica (chave secreta)", "Assimétrica (chave pública)"], [0.18, 0.41, 0.41], [
        ("**Chaves**", "**Uma** chave, a mesma para cifrar e decifrar, compartilhada", "**Par** de chaves: **pública** (divulgada) e **privada** "
         "(só do titular)"),
        ("**Velocidade**", "**Rápida**: ideal para grandes volumes", "**Lenta**"),
        ("**Problema**", "**Distribuir** a chave com segurança", "Garantir que a chave pública é mesmo de quem diz ser (resolvido pelo certificado)"),
        ("**Algoritmos**", "**AES** (padrão atual), DES (inseguro), 3DES, RC4 (inseguro), ChaCha20", "**RSA**, **ECC** (curvas elípticas), "
         "Diffie-Hellman (troca de chaves), DSA"),
    ]),
    p("O que uma chave do par cifra, **só a outra** decifra. Na prática, usa-se **criptografia híbrida**: a assimétrica troca com segurança uma chave "
      "simétrica de sessão, e a simétrica cifra os dados. É assim que funciona o **TLS** do HTTPS."),
    key("Sigilo com chaves assimétricas",
        "Ana quer mandar mensagem sigilosa a Beto: cifra com a chave **pública de Beto**; só a chave **privada de Beto** decifra. Ninguém mais lê, nem "
        "a própria Ana depois de cifrar."),
    bl("**Esteganografia** não é criptografia: **esconde** a existência da mensagem (dentro de uma imagem, por exemplo), em vez de torná-la ilegível.",
       "**Criptografia de disco** (BitLocker, criptografia do celular) protege os dados em repouso; o **TLS**, os dados em trânsito."),

    h2("2. Função hash"),
    bl("Gera um **resumo** (digest) de **tamanho fixo** a partir de dados de qualquer tamanho.",
       "É de **mão única**: não se recupera a mensagem a partir do hash. **Não é criptografia** (não há chave nem decifração).",
       "Qualquer alteração mínima na mensagem gera um hash **completamente diferente** (efeito avalanche): por isso garante a **integridade**.",
       "Algoritmos: **SHA-256** e a família SHA-2 e SHA-3 (seguros); **MD5** e **SHA-1** são considerados **inseguros** (já há colisões conhecidas).",
       "Usos: conferir a integridade de arquivos baixados, guardar senhas (com “sal”), assinatura digital e **cadeia de custódia** de evidências "
       "digitais (o hash da imagem do disco apreendido comprova que nada foi alterado)."),

    h2("3. Assinatura digital"),
    p("Como se assina: (1) calcula-se o **hash** do documento; (2) cifra-se o hash com a chave **privada do signatário**. Como se confere: o receptor "
      "decifra a assinatura com a chave **pública do signatário**, calcula de novo o hash do documento recebido e compara os dois. Se forem iguais, o "
      "documento é **íntegro** e veio de quem tem aquela chave privada."),
    tb(["Garante", "Não garante"], [0.5, 0.5], [
        ("**Autenticidade** (autoria)", "**Confidencialidade**: o documento assinado continua legível"),
        ("**Integridade**", ""),
        ("**Não repúdio** (irretratabilidade)", ""),
    ]),
    p("Para ter sigilo **e** assinatura, assina-se com a privada do remetente **e** cifra-se com a pública do destinatário."),
    trap("Pegadinha",
         "“A assinatura digital é feita com a chave pública do remetente” — **errado** (é a privada). “O destinatário usa sua chave privada para "
         "verificar a assinatura” — **errado** (usa a pública do remetente). Assinatura digital **não** é a imagem da assinatura escaneada."),

    h2("4. Certificado digital"),
    bl("**Certificado digital** é um documento eletrônico que **vincula uma chave pública a um titular** (pessoa física, jurídica ou servidor), "
       "assinado digitalmente por uma **Autoridade Certificadora** (AC), que atesta essa vinculação. É a “identidade digital”.",
       "Contém: nome do titular, **chave pública** (nunca a privada), período de **validade**, número de série, dados e **assinatura da AC**. Padrão X.509.",
       "**ICP-Brasil** (MP 2.200-2/2001): infraestrutura de chaves públicas brasileira. A **AC Raiz** é o **ITI** (Instituto Nacional de Tecnologia da "
       "Informação); abaixo, as ACs e as **Autoridades de Registro** (AR), que **identificam presencialmente ou por videoconferência** o titular.",
       "Documentos assinados com certificado ICP-Brasil têm **presunção de veracidade** em relação aos signatários (art. 10, § 1º, da MP 2.200-2/2001).",
       "**LCR** (lista de certificados revogados): certificados cancelados antes do vencimento (perda, comprometimento da chave privada).",
       "Tipos: **A1**, gerado e guardado em **software** (no computador), com validade de até 1 ano; **A3**, guardado em **hardware** criptográfico "
       "(token USB ou cartão inteligente), de onde a chave privada não sai, com validade maior. Há também certificados em nuvem.",
       "**Certificado SSL/TLS** de sites: comprova a identidade do servidor e viabiliza o HTTPS."),

    h2("5. Assinaturas eletrônicas (Lei 14.063/2020)"),
    tb(["Tipo", "Características", "Exemplo"], [0.18, 0.5, 0.32], [
        ("**Simples**", "Identifica o signatário e associa dados a ele", "Login e senha, confirmação por e-mail"),
        ("**Avançada**", "Usa certificado **não** ICP-Brasil ou outro meio que garanta vínculo único e detecte alterações", "Assinatura **gov.br** "
         "(contas prata e ouro)"),
        ("**Qualificada**", "Usa **certificado ICP-Brasil**: o **maior nível** de confiabilidade", "Token ou cartão A3, certificado A1"),
    ]),
    p("Atos de maior relevância, como transferência de imóveis e os previstos em lei, exigem a **qualificada**. Assinatura digital é a técnica "
      "criptográfica; assinatura eletrônica é o gênero jurídico."),

    h2("6. Como o Cebraspe cobra"),
    bl("Qual chave cifra e qual decifra em cada situação.",
       "Simétrica rápida, problema de distribuição; assimétrica lenta, par de chaves.",
       "Hash: mão única, tamanho fixo, integridade; MD5 inseguro.",
       "Assinatura digital: autenticidade, integridade, não repúdio, sem sigilo.",
       "Certificado contém a chave pública; AC Raiz é o ITI; A1 software, A3 hardware."),
]

QUIZ = quiz([
    ("C", "Na criptografia simétrica, a mesma chave é utilizada para cifrar e decifrar a mensagem.", "Chave secreta compartilhada."),
    ("E", "A criptografia assimétrica é mais rápida que a simétrica, razão pela qual é usada para cifrar grandes volumes de dados.",
     "É mais lenta; grandes volumes usam a simétrica."),
    ("C", "Para enviar uma mensagem sigilosa, o remetente deve cifrá-la com a chave pública do destinatário.", "Só a privada do destinatário decifra."),
    ("E", "Na assinatura digital, o remetente utiliza a chave pública do destinatário para assinar o documento.", "Usa a própria chave privada."),
    ("C", "Para verificar uma assinatura digital, utiliza-se a chave pública do signatário.", "Disponível no certificado."),
    ("E", "A assinatura digital garante a confidencialidade do documento assinado.", "Não dá sigilo."),
    ("C", "A função hash gera um resumo de tamanho fixo, a partir do qual não é possível reconstituir a mensagem original.", "Mão única."),
    ("E", "O MD5 é atualmente recomendado como algoritmo de hash seguro.", "Inseguro: colisões conhecidas."),
    ("C", "O certificado digital vincula uma chave pública a seu titular e é assinado por uma autoridade certificadora.", "Identidade digital."),
    ("E", "O certificado digital contém a chave privada do titular, para que terceiros possam verificar suas assinaturas.", "Contém a pública."),
    ("C", "Na ICP-Brasil, a função de autoridade certificadora raiz é exercida pelo ITI.", "MP 2.200-2/2001."),
    ("E", "O certificado do tipo A3 é armazenado em arquivo no disco rígido do computador.", "A3: token ou cartão; A1: software."),
    ("C", "A alteração de um único caractere de um arquivo produz um hash totalmente diferente.", "Efeito avalanche."),
    ("E", "O AES é exemplo de algoritmo de criptografia assimétrica.", "É simétrico; RSA é assimétrico."),
    ("C", "O protocolo TLS combina criptografia assimétrica, para estabelecer a chave de sessão, e simétrica, para cifrar os dados.", "Híbrida."),
    ("E", "A esteganografia é espécie de criptografia simétrica.", "Oculta a existência da mensagem; não é criptografia."),
    ("C", "Pela Lei 14.063/2020, a assinatura eletrônica qualificada é a que utiliza certificado digital ICP-Brasil.", "Maior confiabilidade."),
    ("E", "A assinatura pela plataforma gov.br é classificada como assinatura eletrônica qualificada.", "É avançada."),
    ("C", "A lista de certificados revogados relaciona certificados invalidados antes do fim do prazo de validade.", "LCR."),
    ("E", "Na criptografia assimétrica, o que é cifrado com a chave pública pode ser decifrado com a mesma chave pública.", "Só com a privada do par."),
], 20)

SOURCES = ["MP 2.200-2/2001 (ICP-Brasil), art. 10; Lei 14.063/2020, art. 4º; ITI, Glossário ICP-Brasil; Stallings, Criptografia e segurança de redes; "
           "NIST FIPS 180-4 (SHA) e 197 (AES).", SRC_A]
