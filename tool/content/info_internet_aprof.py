# -- coding: utf-8 --
"""Informática · Internet, intranet e extranet — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-06"

MATERIAL = material(
    "info-internet-02", "INFO", TOPIC, "aprofundado",
    "Internet, intranet e extranet", "Informática · Redes e internet",
    "informatica_internet_aprofundado", "Informatica_Internet_Intranet_APROFUNDADO.pdf",
    "Informática  ·  Redes e internet",
    ["Internet, intranet", "e extranet"],
    ["Conceitos, web, URL, domínios e DNS, formas de acesso, intranet, extranet e VPN,",
     "com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Internet e web", "origem, TCP/IP, WWW, HTTP e HTML"),
     ("02", "Endereços", "URL, domínio, DNS e endereço IP"),
     ("03", "Acesso", "provedores e tecnologias de conexão"),
     ("04", "Intranet e extranet", "o que são, quem acessa e como"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Conceitos básicos e modos de utilização de tecnologias associados à internet e à intranet — Informática",
    "Base: Comitê Gestor da Internet no Brasil (CGI.br) e Registro.br; RFCs da IETF.", 90)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe adora a diferença entre **internet, intranet e extranet**. O erro clássico do candidato é achar que a intranet é uma rede "
         "**isolada** ou que só pode ser acessada **dentro** do prédio. Leia com atenção: intranet é **privada**, mas usa **as mesmas tecnologias** "
         "da internet e pode ser acessada de fora, de forma segura."),

    h2("1. Internet e web"),
    bl("**Internet**: rede **mundial** formada pela interligação de milhões de redes, públicas e privadas, que se comunicam pelo conjunto de protocolos "
       "**TCP/IP**. Não tem dono: é coordenada de forma descentralizada. Origem: **ARPANET** (EUA, 1969).",
       "**World Wide Web** (WWW, web): serviço da internet, criado por **Tim Berners-Lee** (1989-1991), de páginas ligadas por **hiperlinks**. "
       "Web **não é sinônimo** de internet: e-mail, transferência de arquivos (FTP) e mensagens são outros serviços da internet.",
       "**HTTP**: protocolo de transferência das páginas. **HTTPS**: HTTP com criptografia (**TLS**), indicado pelo **cadeado**.",
       "**HTML**: linguagem de marcação das páginas. **Navegador** (browser): programa cliente que solicita e exibe as páginas.",
       "**Modelo cliente-servidor**: o navegador (cliente) pede; o servidor web responde.",
       "**Web 2.0**: web colaborativa, com conteúdo gerado pelos usuários (redes sociais, wikis, blogs)."),
    p("A **deep web** é a parte da web **não indexada** pelos buscadores (páginas protegidas por senha, bancos de dados, intranets). A **dark web** é "
      "uma pequena parte dela, acessível só com programas específicos (como o **Tor**), com anonimato reforçado. Deep web não é sinônimo de "
      "atividade ilícita."),

    h2("2. Endereços: URL, domínio, DNS e IP"),
    p("Toda máquina na internet tem um **endereço IP**: no **IPv4**, 32 bits em quatro números de 0 a 255 (ex.: 200.160.2.3); no **IPv6**, 128 bits "
      "em notação hexadecimal. Como é difícil decorar números, usam-se **nomes de domínio**, traduzidos em IP pelo **DNS** (Domain Name System), "
      "uma espécie de lista telefônica distribuída da internet."),
    p("A **URL** (localizador uniforme de recursos) indica onde está um recurso:"),
    tb(["Parte", "Exemplo: https://www.gov.br:443/prf/pt-br/assuntos"], [0.25, 0.75], [
        ("**Protocolo** (esquema)", "https"),
        ("**Host** (nome do servidor)", "www"),
        ("**Domínio**", "gov.br (domínio de segundo nível gov sob o domínio de topo br)"),
        ("**Porta** (opcional)", "443 (padrão do HTTPS; o HTTP usa 80)"),
        ("**Caminho**", "/prf/pt-br/assuntos"),
    ]),
    bl("**Domínio de topo** (TLD): de país (**.br**, .pt, .ar) ou genérico (.com, .org, .net, .edu).",
       "No Brasil, os domínios .br são registrados no **Registro.br**, ligado ao **NIC.br** e ao **CGI.br**. Categorias: **.gov.br** (governo), "
       "**.jus.br** (Judiciário), **.leg.br** (Legislativo), **.mil.br** (Forças Armadas), **.edu.br** (ensino superior), .com.br, .org.br.",
       "A URL não diferencia maiúsculas no **domínio**, mas o **caminho** pode diferenciar, dependendo do servidor."),

    h2("3. Formas de acesso"),
    p("O usuário se conecta por meio de um **provedor de acesso** (ISP). Tecnologias: **fibra óptica** (FTTH, a mais rápida e estável das fixas), "
      "**cabo** coaxial, **ADSL** (linha telefônica, em desuso; permite falar ao telefone e navegar ao mesmo tempo), **rádio**, **satélite** "
      "(inclusive de órbita baixa, para áreas remotas) e **telefonia móvel** (4G, 5G). Em casa, o **roteador** distribui a conexão por cabo e por "
      "**Wi-Fi**. **Banda larga** é a conexão de alta velocidade e sempre ativa, em oposição à antiga conexão discada."),
    bl("**Download**: transferir da rede para o seu dispositivo. **Upload**: do seu dispositivo para a rede. Nas conexões residenciais, o upload costuma "
       "ser menor (conexão **assimétrica**).",
       "**Streaming**: reprodução do conteúdo enquanto ele é transmitido, sem baixar o arquivo inteiro antes.",
       "**Computação em nuvem** e **Internet das Coisas** (IoT, objetos conectados) são usos atuais da internet."),

    h2("4. Intranet e extranet"),
    tb(["", "Internet", "Intranet", "Extranet"], [0.16, 0.28, 0.28, 0.28], [
        ("**Acesso**", "Pública, aberta", "**Privada**: só usuários da organização", "Parte da intranet aberta a **parceiros externos autorizados**"),
        ("**Tecnologia**", "TCP/IP, HTTP, navegador", "**As mesmas** da internet", "As mesmas, com autenticação"),
        ("**Exemplo**", "Sites públicos", "Portal interno de RH, sistemas internos", "Portal de fornecedores, clientes ou de outro órgão parceiro"),
    ]),
    bl("A intranet usa **TCP/IP**, servidores web, navegadores, e-mail: é uma “internet particular”.",
       "A intranet **pode** estar conectada à internet (protegida por **firewall**) e **pode** ser acessada **de fora** da organização por "
       "usuários autorizados, em regra por meio de uma **VPN** (rede privada virtual).",
       "**VPN**: cria um “túnel” **criptografado** através de uma rede pública (a internet), como se o usuário estivesse dentro da rede da organização.",
       "A extranet **não** é aberta ao público: exige **autenticação** do parceiro.",
       "Intranet não é sinônimo de rede local (LAN): uma intranet pode abranger várias cidades, interligando unidades distantes."),
    trap("Pegadinha",
         "Itens que dizem que a intranet “não usa os protocolos da internet”, “só pode ser acessada dentro da empresa” ou “é necessariamente "
         "desconectada da internet” estão **errados**."),

    h2("5. Como o Cebraspe cobra"),
    bl("Diferença entre internet, intranet e extranet; acesso remoto por VPN.",
       "Web x internet; HTTP x HTTPS; função do DNS.",
       "Partes da URL e domínios brasileiros.",
       "Deep web x dark web."),
]

QUIZ = quiz([
    ("C", "A intranet é uma rede privada que utiliza as mesmas tecnologias e protocolos da internet.", "TCP/IP, HTTP, navegador."),
    ("E", "A intranet de um órgão público não pode ser acessada fora das dependências físicas da instituição.", "Pode, por VPN, para usuários autorizados."),
    ("C", "A extranet permite que parceiros externos autorizados acessem parte da rede privada de uma organização.", "Com autenticação."),
    ("E", "Os termos internet e web são sinônimos.", "A web é um dos serviços da internet."),
    ("C", "O DNS traduz nomes de domínio em endereços IP.", "Lista telefônica da internet."),
    ("E", "O protocolo HTTPS dispensa o uso de criptografia, servindo apenas para acelerar o carregamento das páginas.", "HTTPS = HTTP + TLS."),
    ("C", "Na URL https://www.gov.br/prf, o trecho https indica o protocolo utilizado.", "Esquema."),
    ("E", "O endereço IPv4 é formado por 128 bits.", "IPv4: 32 bits; IPv6: 128."),
    ("C", "A VPN cria um canal criptografado sobre uma rede pública, permitindo acesso seguro à rede da organização.", "Túnel."),
    ("E", "A extranet é uma rede aberta ao público em geral, sem necessidade de autenticação.", "Só parceiros autorizados."),
    ("C", "A intranet pode estar conectada à internet, desde que protegida por mecanismos de segurança como o firewall.", "Não é isolada."),
    ("E", "A deep web corresponde exclusivamente a sites destinados a atividades ilícitas.", "É o conteúdo não indexado; a dark web é parte dela."),
    ("C", "O domínio .jus.br é destinado a instituições do Poder Judiciário brasileiro.", "Registro.br."),
    ("E", "A intranet, por ser privada, não utiliza navegadores web.", "Usa navegadores e servidores web."),
    ("C", "A porta padrão do protocolo HTTP é a 80, e a do HTTPS, a 443.", "Portas conhecidas."),
    ("E", "A intranet é necessariamente restrita a uma única rede local em um mesmo prédio.", "Pode interligar unidades distantes."),
    ("C", "O download consiste na transferência de dados de um servidor da rede para o dispositivo do usuário.", "Upload é o inverso."),
    ("E", "O correio eletrônico não é considerado serviço da internet, por não utilizar o navegador.", "É serviço da internet, com protocolos próprios."),
    ("C", "A internet surgiu a partir da ARPANET, rede criada nos Estados Unidos no fim da década de 1960.", "1969."),
    ("E", "O HTML é o protocolo responsável pela transferência de páginas entre servidor e navegador.", "HTML é linguagem; protocolo é o HTTP."),
], 20)

SOURCES = ["CGI.br, Cartilha de Segurança para Internet; Registro.br (categorias de domínios .br); IETF, RFC 9110 (HTTP).", SRC_A]
