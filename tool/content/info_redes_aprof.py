# -- coding: utf-8 --
"""Informática · Redes de computadores: conceitos, topologias e equipamentos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-08"

MATERIAL = material(
    "info-redes-02", "INFO", TOPIC, "aprofundado",
    "Redes de computadores: conceitos, topologias e equipamentos", "Informática · Redes e internet",
    "informatica_redes_aprofundado", "Informatica_Redes_APROFUNDADO.pdf",
    "Informática  ·  Redes e internet",
    ["Redes de", "computadores"],
    ["Classificação por alcance, topologias, meios de transmissão, redes sem fio, equipamentos",
     "e modos de comunicação, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Conceitos", "o que é rede; cliente-servidor e par a par"),
     ("02", "Abrangência", "PAN, LAN, MAN e WAN"),
     ("03", "Topologias", "barramento, anel, estrela, malha e híbrida"),
     ("04", "Meios e redes sem fio", "par trançado, coaxial, fibra, Wi-Fi e Bluetooth"),
     ("05", "Equipamentos", "hub, switch, roteador, modem, ponto de acesso"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Redes de computadores: conceitos básicos, ferramentas, aplicativos e procedimentos — Informática",
    "Base: Tanenbaum e Wetherall, Redes de computadores; Kurose e Ross, Redes de computadores e a internet; padrões IEEE 802.", 140)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra redes com profundidade em concursos policiais (a PF e a PRF têm histórico de itens técnicos). Foque em três "
         "comparações: **hub x switch x roteador**, **topologias** (o que acontece quando um cabo ou o nó central falha) e **meios** "
         "(par trançado x fibra; monomodo x multimodo)."),

    h2("1. Conceitos"),
    bl("**Rede de computadores**: dois ou mais dispositivos interligados que trocam dados e compartilham recursos (arquivos, impressoras, internet).",
       "**Cliente-servidor**: um servidor centraliza serviços e os clientes os solicitam (servidor web, de arquivos, de e-mail).",
       "**Par a par** (peer-to-peer, P2P): todos os nós são, ao mesmo tempo, clientes e servidores (redes de compartilhamento de arquivos, BitTorrent).",
       "**Comutação de pacotes** (internet): os dados são divididos em **pacotes**, que podem seguir **caminhos diferentes** e são remontados no destino. "
       "**Comutação de circuitos** (telefonia tradicional): um caminho **dedicado** é reservado durante toda a comunicação.",
       "**Largura de banda**: capacidade de transmissão (bits por segundo). **Latência**: atraso para o dado chegar (o ping mede o tempo de ida e volta)."),
    tb(["Modo", "Sentido da comunicação", "Exemplo"], [0.2, 0.45, 0.35], [
        ("**Simplex**", "Um só sentido", "Rádio e TV abertos"),
        ("**Half-duplex**", "Os dois sentidos, **um de cada vez**", "Walkie-talkie, rádio da viatura"),
        ("**Full-duplex**", "Os dois sentidos **ao mesmo tempo**", "Telefone, switch moderno"),
    ]),

    h2("2. Classificação por abrangência"),
    tb(["Tipo", "Alcance", "Exemplo"], [0.16, 0.44, 0.4], [
        ("**PAN**", "Pessoal: poucos metros", "Fone Bluetooth ligado ao celular"),
        ("**LAN**", "Local: sala, prédio, campus", "Rede do posto da PRF; WLAN é a LAN sem fio"),
        ("**MAN**", "Metropolitana: uma cidade", "Rede que interliga órgãos de uma cidade"),
        ("**WAN**", "Longa distância: países e continentes", "A **internet** é a maior WAN"),
    ]),

    h2("3. Topologias"),
    p("**Topologia física** é o desenho da ligação dos cabos; **lógica** é o caminho que os dados percorrem. Podem ser diferentes: uma rede com hub "
      "tem topologia física em **estrela** e lógica em **barramento**."),
    tb(["Topologia", "Como funciona", "Vantagem e desvantagem"], [0.16, 0.42, 0.42], [
        ("**Barramento**", "Todos ligados a um **cabo único**; a transmissão chega a todos", "Barata; uma falha no cabo principal derruba a rede; colisões"),
        ("**Anel**", "Cada nó liga-se a dois vizinhos, formando um círculo; dados circulam em um sentido", "Sem colisão; a falha de um nó pode parar o anel"),
        ("**Estrela**", "Todos ligados a um **nó central** (switch)", "Falha de um cabo afeta só aquele nó; a falha do **centro** derruba tudo. "
         "É a **mais usada** em LANs"),
        ("**Malha** (mesh)", "Vários caminhos entre os nós; na malha completa, todos com todos", "Alta **redundância** e tolerância a falhas; cara"),
        ("**Árvore** e **híbrida**", "Estrelas interligadas hierarquicamente / combinação de topologias", "Escaláveis; a internet é híbrida"),
    ]),

    h2("4. Meios de transmissão"),
    tb(["Meio", "Características"], [0.22, 0.78], [
        ("**Par trançado**", "Fios de cobre trançados para reduzir interferência; conector **RJ-45**; até **100 metros** por segmento; **UTP** (sem "
         "blindagem, o mais comum) e STP (blindado). Categorias 5e, 6 e 6A (até 10 Gbit/s)"),
        ("**Cabo coaxial**", "Núcleo de cobre com malha; usado em TV a cabo e redes antigas"),
        ("**Fibra óptica**", "Transmite **luz**; **imune a interferência eletromagnética**; longas distâncias e altíssimas taxas. **Monomodo**: um feixe, "
         "núcleo fino, **distâncias maiores** (laser). **Multimodo**: vários feixes, núcleo mais grosso, distâncias menores (LED)"),
        ("**Sem fio**", "Ondas de rádio, micro-ondas, infravermelho, satélite"),
    ]),
    bl("**Wi-Fi** (padrão **IEEE 802.11**): 802.11n (Wi-Fi 4), 802.11ac (Wi-Fi 5), 802.11ax (Wi-Fi 6 e 6E), 802.11be (Wi-Fi 7). Frequências de 2,4 GHz "
       "(maior alcance, mais interferência), 5 GHz e 6 GHz (mais velocidade, menor alcance).",
       "**Segurança do Wi-Fi**: **WEP** (inseguro, obsoleto), WPA, **WPA2** (AES) e **WPA3** (o mais seguro). O **SSID** é o nome da rede.",
       "**Bluetooth** (IEEE 802.15.1): curto alcance, redes pessoais (PAN).",
       "**Ethernet** (IEEE 802.3): o padrão das redes locais cabeadas.",
       "**NFC**: comunicação por aproximação, poucos centímetros (pagamentos por aproximação)."),

    h2("5. Equipamentos"),
    tb(["Equipamento", "Camada (OSI)", "Função"], [0.2, 0.16, 0.64], [
        ("**Repetidor**", "1 (física)", "Regenera o sinal para ampliar o alcance"),
        ("**Hub**", "1 (física)", "Concentrador: **repete** o que recebe **para todas as portas** (difusão); um único domínio de colisão; obsoleto"),
        ("**Ponte** (bridge)", "2 (enlace)", "Liga e segmenta redes locais, filtrando pelo endereço MAC"),
        ("**Switch**", "2 (enlace)", "Comutador: envia o quadro **só para a porta do destino**, com base no **endereço MAC** (tabela). Cada porta é "
         "um domínio de colisão; permite full-duplex"),
        ("**Roteador**", "3 (rede)", "**Interliga redes diferentes** e escolhe o melhor caminho com base no **endereço IP** (tabela de roteamento). "
         "Liga a LAN à internet"),
        ("**Modem**", "1 (física)", "Modula e demodula o sinal para o meio do provedor (linha telefônica, cabo, fibra: ONT)"),
        ("**Ponto de acesso** (AP)", "2 (enlace)", "Conecta dispositivos sem fio à rede cabeada"),
        ("**Gateway**", "Várias", "Porta de saída da rede; pode traduzir protocolos diferentes"),
        ("**Placa de rede** (NIC)", "1 e 2", "Interface do computador com a rede; tem **endereço MAC** gravado (48 bits, hexadecimal)"),
    ]),
    nt("O “roteador Wi-Fi” doméstico é, na prática, vários equipamentos em um: roteador, switch de algumas portas, ponto de acesso e, às vezes, modem."),
    trap("Pegadinha",
         "**Hub** envia para **todos**; **switch** envia para o **destino** (MAC); **roteador** liga **redes diferentes** (IP). Item que diz que o "
         "switch usa endereço IP para encaminhar os quadros em uma LAN, ou que o hub isola o tráfego entre as portas, está errado."),

    h2("6. Como o Cebraspe cobra"),
    bl("Comparação hub x switch x roteador e a camada de cada um.",
       "Efeito de falhas em cada topologia.",
       "Fibra: imune a interferência; monomodo alcança distâncias maiores.",
       "LAN, MAN, WAN e PAN; a internet como WAN.",
       "Simplex, half-duplex e full-duplex; comutação de pacotes."),
]

QUIZ = quiz([
    ("C", "O switch encaminha os quadros apenas para a porta em que está conectado o destinatário, com base no endereço MAC.", "Camada 2."),
    ("E", "O hub analisa o endereço de destino e envia os dados apenas ao computador destinatário.", "O hub repete para todas as portas."),
    ("C", "O roteador interliga redes distintas e decide o caminho dos pacotes com base no endereço IP.", "Camada 3."),
    ("E", "Na topologia em estrela, a falha do equipamento central não afeta a comunicação entre os demais nós.", "Derruba toda a rede."),
    ("C", "A fibra óptica é imune a interferências eletromagnéticas.", "Transmite luz."),
    ("E", "A fibra multimodo alcança distâncias maiores que a monomodo.", "A monomodo alcança mais."),
    ("C", "O cabo de par trançado utiliza, em regra, conectores RJ-45 e tem limite de cerca de 100 metros por segmento.", "Padrão Ethernet."),
    ("E", "A comunicação half-duplex permite transmissão simultânea nos dois sentidos.", "Um sentido de cada vez; simultânea é full-duplex."),
    ("C", "A internet pode ser classificada como uma rede de longa distância (WAN).", "A maior delas."),
    ("E", "O protocolo WEP é o padrão mais seguro para a proteção de redes Wi-Fi atualmente.", "É obsoleto; o mais seguro é o WPA3."),
    ("C", "Na topologia em malha, a existência de múltiplos caminhos entre os nós aumenta a tolerância a falhas.", "Redundância."),
    ("E", "Uma rede que interliga os computadores de um único prédio é classificada como MAN.", "É LAN."),
    ("C", "Na comutação de pacotes, os pacotes de uma mesma mensagem podem seguir rotas diferentes até o destino.", "Remontados no destino."),
    ("E", "O Bluetooth é tecnologia típica de redes metropolitanas.", "É típico de PAN."),
    ("C", "O endereço MAC é um identificador da interface de rede, com 48 bits, normalmente representado em hexadecimal.", "Gravado na placa."),
    ("E", "Na arquitetura par a par, apenas um computador central pode atuar como servidor.", "Todos atuam como clientes e servidores."),
    ("C", "Uma rede montada com hub pode ter topologia física em estrela e topologia lógica em barramento.", "Física e lógica diferem."),
    ("E", "O padrão IEEE 802.3 refere-se às redes locais sem fio.", "802.3 é Ethernet (cabo); sem fio é 802.11."),
    ("C", "O ponto de acesso sem fio conecta dispositivos Wi-Fi a uma rede cabeada.", "Access point."),
    ("E", "Na topologia em barramento, a falha no cabo principal não interrompe a comunicação, pois cada nó tem cabo próprio até o centro.",
     "Esse é o desenho da estrela; no barramento, a falha no cabo único derruba a rede."),
], 20)

SOURCES = ["Tanenbaum e Wetherall, Redes de computadores; Kurose e Ross, Redes de computadores e a internet; IEEE 802.3, 802.11 e 802.15.", SRC_A]
