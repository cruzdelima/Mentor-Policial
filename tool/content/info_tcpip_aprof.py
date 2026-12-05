# -- coding: utf-8 --
"""Informática · Protocolos e modelos TCP/IP e OSI — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-09"

MATERIAL = material(
    "info-tcpip-02", "INFO", TOPIC, "aprofundado",
    "Protocolos e modelos TCP/IP e OSI", "Informática · Redes e internet",
    "informatica_tcpip_osi_aprofundado", "Informatica_TCPIP_OSI_APROFUNDADO.pdf",
    "Informática  ·  Redes e internet",
    ["Modelos OSI", "e TCP/IP"],
    ["Camadas do OSI e do TCP/IP, IP, endereçamento e máscaras, TCP x UDP, protocolos de aplicação",
     "e portas, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Modelo OSI", "as 7 camadas e suas unidades de dados"),
     ("02", "Modelo TCP/IP", "as 4 camadas e a correspondência com o OSI"),
     ("03", "Camada de rede", "IPv4, IPv6, máscara, endereços privados, NAT, ICMP e ARP"),
     ("04", "Camada de transporte", "TCP x UDP e portas"),
     ("05", "Aplicação", "HTTP, DNS, DHCP, FTP, SSH, e-mail e outros"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Conjunto de protocolos TCP/IP e modelo OSI — Informática",
    "Base: ISO/IEC 7498-1 (modelo OSI); RFCs da IETF (IP, TCP, UDP); IANA (portas).", 130)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra a **camada** de cada protocolo, a diferença **TCP x UDP** e as **portas** conhecidas. Monte uma tabela com protocolo, "
         "camada, transporte (TCP ou UDP) e porta, e revise até saber de cor."),

    h2("1. Modelo OSI"),
    p("O **OSI** (Open Systems Interconnection) é o modelo de **referência** da ISO, com **7 camadas**. Cada camada presta serviço à de cima e usa o "
      "da de baixo. Mnemônico de baixo para cima: **F**ísica, **E**nlace, **R**ede, **T**ransporte, **S**essão, **A**presentação, **A**plicação."),
    tb(["Camada", "Função", "Unidade e exemplos"], [0.18, 0.47, 0.35], [
        ("**7 Aplicação**", "Interface com os programas do usuário", "Dados; HTTP, SMTP, DNS, FTP"),
        ("**6 Apresentação**", "Formato dos dados: **tradução**, **criptografia**, **compressão**", "Codificação de caracteres, TLS (em parte)"),
        ("**5 Sessão**", "Abre, mantém, sincroniza e encerra **sessões**", "Pontos de verificação (checkpoints)"),
        ("**4 Transporte**", "Comunicação **fim a fim**, segmentação, controle de fluxo e de erros", "**Segmento**; TCP, UDP"),
        ("**3 Rede**", "**Endereçamento lógico** e **roteamento**", "**Pacote**; IP, ICMP; roteador"),
        ("**2 Enlace**", "Endereçamento **físico** (MAC), quadros, detecção de erros no enlace", "**Quadro**; Ethernet, Wi-Fi; switch"),
        ("**1 Física**", "Transmissão dos **bits** no meio (sinais elétricos, luz, rádio)", "**Bit**; cabos, conectores; hub"),
    ]),

    h2("2. Modelo TCP/IP"),
    p("O **TCP/IP** é o modelo **prático** da internet. Na versão clássica, tem **4 camadas**; alguns autores o apresentam com 5 (separando física e "
      "enlace)."),
    tb(["TCP/IP", "Corresponde no OSI", "Protocolos"], [0.24, 0.36, 0.4], [
        ("**Aplicação**", "Aplicação, apresentação e sessão (7, 6 e 5)", "HTTP, HTTPS, DNS, SMTP, POP3, IMAP, FTP, SSH, DHCP"),
        ("**Transporte**", "Transporte (4)", "TCP, UDP"),
        ("**Internet** (rede)", "Rede (3)", "IP, ICMP, (ARP)"),
        ("**Acesso à rede** (enlace)", "Enlace e física (2 e 1)", "Ethernet, Wi-Fi"),
    ]),

    h2("3. Camada de rede: IP"),
    bl("**IP** (Internet Protocol): endereça e roteia os pacotes. É **não orientado à conexão** e **não confiável** (“melhor esforço”): não garante "
       "entrega nem ordem; isso fica com o TCP.",
       "**IPv4**: **32 bits**, quatro octetos decimais de 0 a 255 (192.168.0.10). Cerca de 4,3 bilhões de endereços, já esgotados.",
       "**IPv6**: **128 bits**, oito grupos hexadecimais separados por dois-pontos; zeros consecutivos podem ser abreviados com **::** (uma única vez).",
       "**Máscara de sub-rede**: separa a parte de **rede** da parte de **host**. 255.255.255.0 = **/24**: os três primeiros octetos indicam a rede; "
       "sobram 256 endereços, dos quais **254** utilizáveis por hosts (o primeiro é o da rede; o último, o de broadcast).",
       "**Endereços privados** (RFC 1918), não roteáveis na internet: **10.0.0.0/8**, **172.16.0.0/12** e **192.168.0.0/16**. **127.0.0.1** é o "
       "**loopback** (a própria máquina, localhost).",
       "**NAT**: o roteador traduz vários endereços privados em um endereço público, poupando IPv4.",
       "**DHCP**: atribui **automaticamente** IP, máscara, gateway e DNS aos dispositivos (camada de aplicação, sobre UDP).",
       "**ICMP**: mensagens de controle e erro; usado pelo **ping** e pelo **traceroute** (tracert).",
       "**ARP**: descobre o **endereço MAC** correspondente a um IP na rede local."),

    h2("4. Camada de transporte: TCP x UDP"),
    tb(["", "TCP", "UDP"], [0.24, 0.38, 0.38], [
        ("**Conexão**", "**Orientado à conexão** (three-way handshake: SYN, SYN-ACK, ACK)", "**Sem conexão**"),
        ("**Confiabilidade**", "**Confiável**: confirma recebimento, retransmite perdidos, entrega **em ordem**", "Não confiável: não confirma nem reordena"),
        ("**Controles**", "Controle de fluxo e de congestionamento", "Nenhum"),
        ("**Desempenho**", "Mais **lento**, cabeçalho maior", "Mais **rápido**, cabeçalho menor"),
        ("**Usos**", "Web, e-mail, transferência de arquivos, SSH", "**DNS** (consultas), **DHCP**, **VoIP**, **streaming** ao vivo, jogos"),
    ]),
    p("As **portas** (números de 0 a 65.535) identificam a **aplicação** dentro do host. IP + porta = **socket**. Portas de 0 a 1.023 são as **bem "
      "conhecidas**."),

    h2("5. Protocolos de aplicação e portas"),
    tb(["Protocolo", "Função", "Porta (transporte)"], [0.16, 0.56, 0.28], [
        ("**HTTP**", "Páginas web", "80 (TCP)"),
        ("**HTTPS**", "Páginas web com TLS", "443 (TCP)"),
        ("**FTP**", "Transferência de arquivos", "**20** (dados) e **21** (controle) (TCP)"),
        ("**SSH**", "Acesso remoto **seguro** (criptografado); SFTP e SCP", "22 (TCP)"),
        ("**Telnet**", "Acesso remoto **sem criptografia**", "23 (TCP)"),
        ("**SMTP**", "Envio de e-mail", "25; 587 (TCP)"),
        ("**DNS**", "Resolução de nomes", "**53** (UDP; TCP em transferências de zona)"),
        ("**DHCP**", "Configuração automática de IP", "67 e 68 (UDP)"),
        ("**POP3** / **IMAP**", "Recebimento de e-mail", "110 / 143 (TCP); com SSL, 995 / 993"),
        ("**NTP**", "Sincronização de relógios", "123 (UDP)"),
        ("**SNMP**", "Gerenciamento de rede", "161 (UDP)"),
        ("**RDP**", "Área de trabalho remota do Windows", "3389 (TCP)"),
    ]),
    trap("Pegadinha",
         "**TLS/SSL** não é protocolo de aplicação “visível”: ele protege outros (HTTPS = HTTP + TLS). **SSH** é seguro; **Telnet** não. **DNS** usa "
         "principalmente **UDP**. **DHCP** e **DNS** são da camada de **aplicação**, embora sirvam à rede."),

    h2("6. Como o Cebraspe cobra"),
    bl("Camada de cada protocolo e de cada equipamento.",
       "TCP confiável e orientado à conexão; UDP rápido e sem conexão.",
       "Portas: 20/21, 22, 23, 25, 53, 80, 110, 143, 443.",
       "Endereços privados, loopback, máscara /24, NAT e DHCP.",
       "Funções das camadas do OSI (apresentação: criptografia e compressão; sessão: diálogo)."),
]

QUIZ = quiz([
    ("C", "O modelo OSI possui sete camadas, sendo a camada de rede responsável pelo endereçamento lógico e pelo roteamento.", "Camada 3."),
    ("E", "No modelo OSI, a criptografia e a compressão dos dados são atribuições da camada de sessão.", "São da camada de apresentação."),
    ("C", "O TCP é orientado à conexão e garante a entrega ordenada dos dados.", "Confiável."),
    ("E", "O UDP oferece confirmação de recebimento e retransmissão de segmentos perdidos.", "Não; isso é o TCP."),
    ("C", "O protocolo DNS utiliza, em regra, a porta 53.", "Principalmente sobre UDP."),
    ("E", "O protocolo Telnet é recomendado para acesso remoto seguro por criptografar toda a sessão.", "Telnet não criptografa; o seguro é o SSH."),
    ("C", "O FTP utiliza as portas 20 e 21.", "Dados e controle."),
    ("E", "O endereço 192.168.1.10 é um endereço público, roteável na internet.", "É privado (RFC 1918)."),
    ("C", "O endereço 127.0.0.1 refere-se à própria máquina (loopback).", "localhost."),
    ("E", "O IPv6 utiliza endereços de 32 bits representados em notação decimal.", "128 bits, hexadecimal."),
    ("C", "Uma rede com máscara 255.255.255.0 admite até 254 endereços utilizáveis por hosts.", "256 menos rede e broadcast."),
    ("E", "O protocolo DHCP é responsável por traduzir nomes de domínio em endereços IP.", "Isso é o DNS; o DHCP atribui IPs."),
    ("C", "O comando ping utiliza o protocolo ICMP para testar a conectividade entre hosts.", "Echo request e reply."),
    ("E", "O protocolo ARP tem a função de descobrir o endereço IP a partir do nome do host.", "Descobre o MAC a partir do IP."),
    ("C", "No modelo TCP/IP clássico, a camada de aplicação engloba funções das camadas de aplicação, apresentação e sessão do OSI.", "Correspondência."),
    ("E", "O protocolo IP garante a entrega e a ordem dos pacotes.", "IP é melhor esforço; quem garante é o TCP."),
    ("C", "Aplicações de voz sobre IP e transmissões ao vivo costumam usar UDP, pois toleram perdas, mas não atrasos.", "Rapidez."),
    ("E", "O switch tradicional é equipamento típico da camada de transporte.", "Camada de enlace (2)."),
    ("C", "O NAT permite que vários dispositivos com endereços privados compartilhem um endereço IP público.", "Economia de IPv4."),
    ("E", "O HTTPS utiliza, por padrão, a porta 8080.", "Usa a 443."),
], 20)

SOURCES = ["ISO/IEC 7498-1; IETF: RFC 791 (IPv4), RFC 8200 (IPv6), RFC 9293 (TCP), RFC 768 (UDP), RFC 1918; IANA, Service Name and Transport "
           "Protocol Port Number Registry.", SRC_A]
