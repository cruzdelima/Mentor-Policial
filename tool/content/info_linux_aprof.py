# -- coding: utf-8 --
"""Informática · Linux: conceitos e comandos básicos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-03"

MATERIAL = material(
    "info-linux-02", "INFO", TOPIC, "aprofundado",
    "Linux: conceitos e comandos básicos", "Informática · Sistemas operacionais",
    "informatica_linux_aprofundado", "Informatica_Linux_APROFUNDADO.pdf",
    "Informática  ·  Sistemas operacionais",
    ["Linux:", "conceitos e comandos"],
    ["Kernel e distribuições, estrutura de diretórios, usuários e permissões, terminal",
     "e comandos essenciais, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Conceitos", "kernel, shell, distribuições e licença GPL"),
     ("02", "Diretórios", "a árvore a partir da raiz /"),
     ("03", "Usuários e permissões", "root, sudo, rwx e chmod"),
     ("04", "Comandos", "navegação, arquivos, busca, processos e pacotes"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sistema operacional Linux: conceitos e comandos básicos — Informática",
    "Base: Filesystem Hierarchy Standard (FHS); páginas de manual (man) do GNU/Linux.", 120)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe gosta de Linux: cobra **o que cada comando faz**, **permissões** (rwx e a forma numérica) e a **estrutura de diretórios**. "
         "Os itens costumam trazer um comando com opções (ls -la, rm -r, chmod 755) e perguntar o resultado. Decore os comandos em pares "
         "(cp x mv, rm x rmdir, cat x less) e treine a conta das permissões."),

    h2("1. Conceitos"),
    bl("**Linux** é, a rigor, o **kernel** (núcleo), criado por **Linus Torvalds** em 1991. Somado às ferramentas do projeto **GNU**, forma o "
       "sistema **GNU/Linux**. É **software livre**, sob a licença **GPL**.",
       "**Distribuição** (distro): kernel + programas + instalador + gerenciador de pacotes: Ubuntu, Debian, Fedora, Linux Mint, Red Hat, openSUSE, "
       "Arch. O **Android** também usa o kernel Linux.",
       "**Shell**: interpretador de comandos (o mais comum é o **bash**). O **terminal** é o programa que dá acesso ao shell.",
       "É **multiusuário** e **multitarefa**. Interfaces gráficas (ambientes de desktop): GNOME, KDE Plasma, XFCE, Cinnamon.",
       "**Diferencia maiúsculas de minúsculas** (case sensitive): Arquivo.txt e arquivo.txt são arquivos diferentes.",
       "Arquivos que começam com **ponto** (.bashrc) são **ocultos**. A extensão é opcional e não define o tipo para o sistema."),

    h2("2. Estrutura de diretórios"),
    p("Tudo parte de uma única raiz, a **/** (barra **normal**). Não há letras de unidade: discos e pen drives são **montados** em pastas da árvore."),
    tb(["Diretório", "Conteúdo"], [0.18, 0.82], [
        ("**/**", "Raiz de todo o sistema"),
        ("**/bin** e **/sbin**", "Comandos essenciais (sbin: de administração)"),
        ("**/boot**", "Arquivos de inicialização e o kernel"),
        ("**/dev**", "Arquivos de **dispositivos** (discos: /dev/sda)"),
        ("**/etc**", "Arquivos de **configuração** do sistema"),
        ("**/home**", "Pastas pessoais dos usuários (/home/ana)"),
        ("**/root**", "Pasta pessoal do **superusuário**"),
        ("**/tmp**", "Arquivos **temporários**"),
        ("**/var**", "Dados variáveis: **logs** (/var/log), filas, cache"),
        ("**/usr**", "Programas e bibliotecas instalados para os usuários"),
        ("**/mnt** e **/media**", "Pontos de montagem (mídias removíveis em /media)"),
        ("**/proc**", "Sistema de arquivos virtual com informações do kernel e dos processos"),
        ("**/lib**", "Bibliotecas compartilhadas"),
    ]),
    bl("**~** (til): pasta pessoal do usuário. **.** (ponto): diretório atual. **..** (dois pontos): diretório pai.",
       "Caminho **absoluto** começa com / (/home/ana/docs); **relativo** parte do diretório atual (docs/relatorio.txt)."),

    h2("3. Usuários e permissões"),
    bl("**root** é o **superusuário** (administrador), com poderes totais. Prompt do root termina em **#**; do usuário comum, em **$**.",
       "**sudo** executa um comando com privilégios de outro usuário (em regra, root). **su** troca de usuário.",
       "Cada arquivo tem **dono** (u), **grupo** (g) e **outros** (o). Para cada um: **r** (read, leitura), **w** (write, escrita) e **x** (execute; em "
       "diretório, permite entrar)."),
    tb(["Permissão", "Valor"], [0.3, 0.7], [
        ("r (leitura)", "**4**"), ("w (escrita)", "**2**"), ("x (execução)", "**1**"),
        ("Exemplo **755**", "rwx (7) para o dono; r-x (5) para grupo e outros"),
        ("Exemplo **644**", "rw- (6) para o dono; r-- (4) para grupo e outros"),
        ("Exemplo **700**", "Tudo para o dono; nada para os demais"),
    ]),
    p("No ls -l, a linha **-rwxr-xr--** se lê assim: o primeiro caractere é o tipo (**-** arquivo comum, **d** diretório, **l** link); depois, três "
      "trincas: dono rwx, grupo r-x, outros r--. Isso equivale a **754**."),

    h2("4. Comandos essenciais"),
    tb(["Comando", "Função"], [0.22, 0.78], [
        ("**pwd**", "Mostra o diretório atual"),
        ("**ls**", "Lista o conteúdo; **-l** formato longo; **-a** inclui ocultos; **-h** tamanhos legíveis"),
        ("**cd**", "Muda de diretório (cd .. sobe; cd ~ ou cd vai para a pasta pessoal)"),
        ("**mkdir** / **rmdir**", "Cria diretório / remove diretório **vazio**"),
        ("**cp**", "**Copia** (-r para diretórios)"),
        ("**mv**", "**Move ou renomeia**"),
        ("**rm**", "Remove arquivos (**-r** recursivo, apaga diretórios com conteúdo; **-f** força). **Não há Lixeira**"),
        ("**touch**", "Cria arquivo vazio ou atualiza a data"),
        ("**cat**", "Exibe ou concatena o conteúdo de arquivos"),
        ("**less** / **more**", "Exibe o conteúdo página a página"),
        ("**head** / **tail**", "Primeiras / últimas linhas (10 por padrão; tail -f acompanha logs)"),
        ("**grep**", "Procura **texto** dentro de arquivos"),
        ("**find**", "Procura **arquivos** pelo nome, tipo ou data"),
        ("**chmod**", "Altera **permissões**"),
        ("**chown**", "Altera o **dono** (e o grupo)"),
        ("**ps** / **top**", "Lista processos / monitora em tempo real"),
        ("**kill**", "Envia sinal a um processo (kill -9: encerra à força)"),
        ("**df** / **du**", "Espaço livre nas partições / espaço usado por arquivos e pastas"),
        ("**tar**, **gzip**, **zip**", "Empacotar e compactar"),
        ("**man**", "Manual do comando"),
        ("**apt** / **dnf**", "Gerenciadores de pacotes (Debian e Ubuntu / Fedora e Red Hat)"),
        ("**ping**, **ifconfig** / **ip**", "Testar conectividade / configurar interfaces de rede"),
        ("**passwd**", "Altera a senha"),
        ("**history**", "Histórico de comandos"),
    ]),
    bl("**Redirecionamento**: **>** grava a saída em arquivo (sobrescreve); **>>** acrescenta ao final; **<** usa arquivo como entrada.",
       "**Pipe** ( | ): envia a saída de um comando para a entrada de outro: ls -l | grep pdf.",
       "**Curingas**: * (qualquer sequência), ? (um caractere): rm *.tmp.",
       "**Tab** completa nomes; as setas percorrem o histórico."),
    trap("Pegadinha",
         "**rm** apaga sem Lixeira; **rmdir** só remove diretório **vazio**; **mv** também serve para **renomear**; **grep** busca **conteúdo**, e "
         "**find**, **arquivos**."),

    h2("5. Como o Cebraspe cobra"),
    bl("Função de cada comando e suas opções mais comuns.",
       "Conta de permissões (755, 644) e leitura do ls -l.",
       "Árvore de diretórios: /etc configuração, /home usuários, /var/log registros, /dev dispositivos.",
       "Case sensitive e arquivos ocultos com ponto.",
       "Linux é livre e pode ser distribuído comercialmente."),
]

QUIZ = quiz([
    ("C", "No Linux, o diretório /etc armazena principalmente arquivos de configuração do sistema.", "FHS."),
    ("E", "O comando rmdir remove diretórios e todo o seu conteúdo.", "Só remove diretório vazio; com conteúdo: rm -r."),
    ("C", "O comando mv pode ser usado tanto para mover quanto para renomear arquivos.", "mv antigo novo."),
    ("E", "O Linux não diferencia letras maiúsculas de minúsculas nos nomes de arquivos.", "É case sensitive."),
    ("C", "Arquivos cujo nome começa com ponto são ocultos e são listados com o comando ls -a.", "Opção -a."),
    ("E", "A permissão 644 concede ao dono do arquivo direito de execução.", "6 = rw-: sem execução."),
    ("C", "O comando chmod 755 script.sh atribui ao dono leitura, escrita e execução, e aos demais leitura e execução.", "7 = rwx; 5 = r-x."),
    ("E", "O comando grep é utilizado para localizar arquivos pelo nome na árvore de diretórios.", "Isso é o find; grep busca conteúdo."),
    ("C", "O comando pwd exibe o caminho completo do diretório de trabalho atual.", "print working directory."),
    ("E", "No terminal, o símbolo # no prompt indica, por convenção, sessão de usuário comum.", "Indica root; o comum usa $."),
    ("C", "No Linux, os dispositivos de hardware são representados por arquivos no diretório /dev.", "Tudo é arquivo."),
    ("E", "Os arquivos apagados com o comando rm são enviados para a Lixeira e podem ser restaurados.", "rm não usa Lixeira."),
    ("C", "Em ls -l, a sequência drwxr-x--- indica um diretório em que outros usuários não têm permissão alguma.", "d = diretório; última trinca ---."),
    ("E", "O operador > acrescenta a saída de um comando ao final de um arquivo existente, preservando seu conteúdo.", "> sobrescreve; >> acrescenta."),
    ("C", "O comando cd .. leva ao diretório pai do diretório atual.", ".. = pai."),
    ("E", "O Linux é software proprietário cuja distribuição comercial é vedada.", "É livre (GPL); distribuições podem ser comerciais."),
    ("C", "O comando tail exibe, por padrão, as últimas dez linhas de um arquivo.", "head: as primeiras."),
    ("E", "O diretório /home é a pasta pessoal do superusuário root.", "A do root é /root; /home guarda as dos usuários comuns."),
    ("C", "O pipe permite encaminhar a saída de um comando para a entrada de outro.", "Ex.: ls | grep txt."),
    ("E", "No Linux, as unidades de disco são identificadas por letras, como C: e D:.", "São montadas na árvore a partir da raiz /."),
], 20)

SOURCES = ["Filesystem Hierarchy Standard 3.0 (Linux Foundation); páginas de manual (man) do GNU coreutils.", SRC_A]
