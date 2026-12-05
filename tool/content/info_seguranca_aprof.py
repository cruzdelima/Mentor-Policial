# -- coding: utf-8 --
"""Informática · Segurança da informação: princípios e conceitos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-11"

MATERIAL = material(
    "info-seguranca-02", "INFO", TOPIC, "aprofundado",
    "Segurança da informação: princípios e conceitos", "Informática · Segurança da informação",
    "informatica_seguranca_aprofundado", "Informatica_Seguranca_Principios_APROFUNDADO.pdf",
    "Informática  ·  Segurança da informação",
    ["Segurança da informação:", "princípios e conceitos"],
    ["Pilares (CID), autenticidade e não repúdio, risco, controles, autenticação e controle de acesso,",
     "política de segurança e classificação da informação, com 20 questões no estilo Cebraspe."],
    [("01", "Princípios", "confidencialidade, integridade, disponibilidade, autenticidade, não repúdio"),
     ("02", "Risco", "ativo, ameaça, vulnerabilidade, impacto e incidente"),
     ("03", "Controles", "físicos, lógicos e administrativos; preventivos, detectivos e corretivos"),
     ("04", "Autenticação e acesso", "fatores, MFA, menor privilégio e modelos de controle"),
     ("05", "Gestão", "política de segurança, normas ISO e classificação da informação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Noções de segurança da informação: princípios e conceitos — Informática",
    "Base: ABNT NBR ISO/IEC 27001 e 27002; Cartilha de Segurança para Internet (CERT.br); Lei 12.527/2011 (LAI).", 100)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a **correspondência** entre o fato e o princípio violado: o vazamento viola a **confidencialidade**; a alteração de um laudo, a "
         "**integridade**; a queda do sistema, a **disponibilidade**. E pergunta que mecanismo garante qual princípio (a assinatura digital garante "
         "autenticidade, integridade e não repúdio, **mas não** sigilo)."),

    h2("1. Princípios"),
    tb(["Princípio", "Garante que", "Ameaçado por"], [0.2, 0.45, 0.35], [
        ("**Confidencialidade** (sigilo)", "Só pessoas **autorizadas** acessam a informação", "Vazamento, espionagem, spyware, acesso indevido"),
        ("**Integridade**", "A informação **não é alterada** indevidamente (de forma não autorizada ou acidental)", "Adulteração, vírus que corrompe arquivos"),
        ("**Disponibilidade**", "A informação e os sistemas estão **acessíveis** quando necessários", "Ataque de negação de serviço (DoS), ransomware, "
         "falta de energia"),
        ("**Autenticidade**", "A **origem** e a identidade do autor são verdadeiras", "Falsificação de remetente (spoofing)"),
        ("**Não repúdio** (irretratabilidade)", "O autor **não pode negar** a autoria de uma ação ou documento", "Ausência de assinatura e de registros"),
    ]),
    p("Os três primeiros formam a **tríade CID** (em inglês, CIA). Autenticidade e não repúdio completam o grupo mais cobrado. Alguns autores somam "
      "**legalidade** (conformidade com a lei), **auditabilidade** e **privacidade**."),
    key("Ponto-chave", "Mecanismo x princípio: **criptografia** → confidencialidade; **hash** → integridade; **backup** e **redundância** → "
        "disponibilidade; **assinatura digital** → autenticidade, integridade e não repúdio; **certificado digital** → autenticidade da chave pública."),

    h2("2. Risco e seus elementos"),
    tb(["Termo", "Significado"], [0.22, 0.78], [
        ("**Ativo**", "Tudo o que tem valor para a organização: informação, sistemas, equipamentos, pessoas, imagem"),
        ("**Vulnerabilidade**", "**Fraqueza** de um ativo que pode ser explorada (software desatualizado, senha fraca, porta destrancada)"),
        ("**Ameaça**", "Causa potencial de um incidente (hacker, malware, incêndio, funcionário mal-intencionado)"),
        ("**Risco**", "Combinação da **probabilidade** de a ameaça explorar a vulnerabilidade com o **impacto** resultante"),
        ("**Incidente**", "Evento indesejado que compromete (ou pode comprometer) a segurança"),
    ]),
    p("Tratamento do risco: **mitigar** (reduzir, com controles), **transferir** (seguro, terceirização), **evitar** (eliminar a atividade) ou **aceitar** "
      "(conscientemente). O risco **nunca é zero**: sempre há risco residual."),

    h2("3. Controles"),
    bl("Por **natureza**: **físicos** (catracas, cadeados, câmeras, salas-cofre, nobreak), **lógicos** ou técnicos (senhas, firewall, criptografia, "
       "antivírus) e **administrativos** (políticas, treinamentos, termos de responsabilidade).",
       "Por **função**: **preventivos** (impedem: firewall, senha), **detectivos** (identificam: IDS, logs, câmeras) e **corretivos** (restauram: backup, "
       "antivírus que remove a praga).",
       "**Segurança física** importa tanto quanto a lógica: de nada adianta senha forte se o servidor fica em sala aberta.",
       "**Engenharia social**: explora a **confiança** e o descuido das pessoas (falso técnico ao telefone, phishing). O fator humano é o elo mais "
       "fraco; a defesa principal é **conscientização**."),

    h2("4. Autenticação e controle de acesso"),
    p("**Identificação** é dizer quem é (login); **autenticação** é provar (senha); **autorização** é definir o que pode fazer (permissões); "
      "**auditoria** (accountability) é registrar o que fez."),
    tb(["Fator de autenticação", "Exemplos"], [0.3, 0.7], [
        ("**Algo que você sabe**", "Senha, PIN, resposta secreta"),
        ("**Algo que você tem**", "Token, celular com código, cartão inteligente, chave de segurança"),
        ("**Algo que você é**", "Biometria: digital, face, íris, voz"),
    ]),
    bl("**Autenticação multifator** (MFA): combina **fatores de tipos diferentes**. Senha + PIN são dois itens do mesmo fator: **não** é MFA. Senha + "
       "código no celular é **dois fatores** (2FA).",
       "**Senha forte**: longa, com letras, números e símbolos, sem dados pessoais; diferente para cada serviço; uso de **gerenciador de senhas**.",
       "**Princípio do menor privilégio**: cada usuário recebe só as permissões **estritamente necessárias**. **Necessidade de conhecer** (need to know): "
       "acesso só ao que a função exige.",
       "**Segregação de funções**: quem executa não aprova (reduz fraudes).",
       "Modelos: **DAC** (discricionário: o dono do recurso decide), **MAC** (obrigatório: rótulos de classificação definidos pela organização) e "
       "**RBAC** (baseado em **papéis** ou funções)."),

    h2("5. Gestão da segurança"),
    bl("**Política de Segurança da Informação** (PSI): documento aprovado pela alta direção com diretrizes, responsabilidades e sanções; deve ser "
       "**divulgada** a todos e **revisada** periodicamente.",
       "**ISO/IEC 27001**: requisitos do **sistema de gestão** da segurança da informação (SGSI), com ciclo **PDCA**; é **certificável**. "
       "**ISO/IEC 27002**: código de **boas práticas** e controles.",
       "**Plano de continuidade de negócios** e **plano de recuperação de desastres**: mantêm e restabelecem as atividades críticas.",
       "**Classificação da informação** (Lei 12.527/2011, LAI): informações sigilosas podem ser **ultrassecretas** (até **25 anos**), **secretas** "
       "(até **15 anos**) ou **reservadas** (até **5 anos**). A regra é a publicidade; o sigilo é exceção.",
       "**LGPD** (Lei 13.709/2018): exige medidas de segurança para proteger dados pessoais contra acessos não autorizados e incidentes."),

    h2("6. Como o Cebraspe cobra"),
    bl("Qual princípio foi violado em uma situação concreta.",
       "Qual mecanismo garante qual princípio.",
       "Ameaça x vulnerabilidade x risco.",
       "MFA exige fatores de tipos diferentes; menor privilégio.",
       "Prazos de sigilo da LAI (25, 15 e 5 anos)."),
]

QUIZ = quiz([
    ("C", "O vazamento de dados sigilosos de investigação para pessoas não autorizadas viola a confidencialidade.", "Sigilo."),
    ("E", "A indisponibilidade de um sistema causada por ataque de negação de serviço viola a integridade.", "Viola a disponibilidade."),
    ("C", "A alteração não autorizada do conteúdo de um documento oficial compromete sua integridade.", "Adulteração."),
    ("E", "A assinatura digital, por si só, garante a confidencialidade do documento assinado.", "Garante autenticidade, integridade e não repúdio."),
    ("C", "O não repúdio impede que o autor de uma mensagem negue tê-la enviado.", "Irretratabilidade."),
    ("E", "Vulnerabilidade é a causa potencial de um incidente, como a ação de um hacker.", "Isso é ameaça; vulnerabilidade é a fraqueza."),
    ("C", "O risco considera a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto decorrente.", "Probabilidade e impacto."),
    ("E", "A combinação de senha e PIN caracteriza autenticação multifator.", "Ambos são algo que se sabe: mesmo fator."),
    ("C", "A combinação de senha e impressão digital constitui autenticação de dois fatores.", "Sabe + é."),
    ("E", "O princípio do menor privilégio recomenda conceder aos usuários o máximo de permissões, para evitar interrupções no trabalho.",
     "Só as estritamente necessárias."),
    ("C", "Câmeras de vigilância e logs de acesso são exemplos de controles detectivos.", "Identificam eventos."),
    ("E", "A engenharia social explora, sobretudo, falhas técnicas em softwares desatualizados.", "Explora a confiança das pessoas."),
    ("C", "A política de segurança da informação deve ser aprovada pela alta direção e divulgada aos usuários.", "Diretriz institucional."),
    ("E", "A norma ISO/IEC 27002 estabelece os requisitos certificáveis do sistema de gestão de segurança da informação.",
     "Requisitos certificáveis: 27001; a 27002 traz boas práticas."),
    ("C", "Pela Lei de Acesso à Informação, a informação classificada como reservada tem prazo máximo de sigilo de cinco anos.", "25, 15 e 5."),
    ("E", "Com a adoção de controles adequados, é possível eliminar totalmente o risco.", "Sempre há risco residual."),
    ("C", "O backup contribui para a disponibilidade da informação.", "Permite recuperar."),
    ("E", "No modelo de controle de acesso discricionário, o acesso é definido exclusivamente por rótulos de classificação impostos pela organização.",
     "Isso é o MAC; no DAC, o dono decide."),
    ("C", "A autenticidade assegura que a informação provém da fonte anunciada.", "Origem verdadeira."),
    ("E", "Contratar um seguro contra incidentes cibernéticos é exemplo de aceitação do risco.", "É transferência."),
], 20)

SOURCES = ["ABNT NBR ISO/IEC 27001:2022 e 27002:2022; CERT.br, Cartilha de Segurança para Internet; Lei 12.527/2011, art. 24; Lei 13.709/2018, art. 46.",
           SRC_A]
