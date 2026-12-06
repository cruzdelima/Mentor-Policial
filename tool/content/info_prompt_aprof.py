# -- coding: utf-8 --
"""Informática · Windows 11: Prompt de Comando — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:windows-11-prompt-de-comando"

TOPIC_BM = "CBMPE26_TEN:windows-11-prompt-de-comando"

MATERIAL = material(
    "info-prompt-02", "INFO", TOPIC, "aprofundado",
    "Windows 11: Prompt de Comando", "Informática · Sistemas operacionais",
    "informatica_prompt_aprofundado", "Informatica_Windows_Prompt_Comando_APROFUNDADO.pdf",
    "Informática  ·  Windows 11",
    ["Windows 11:", "Prompt de Comando"],
    ["Como abrir o Prompt, navegação entre pastas, comandos de arquivos, comandos de rede e de sistema, curingas,",
     "redirecionamento e ferramentas abertas pelo Executar, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos", "cmd, Terminal, PowerShell e modo administrador"),
     ("02", "Navegação", "dir, cd, unidades e caminhos"),
     ("03", "Arquivos e pastas", "md, rd, copy, xcopy, robocopy, move, ren, del, type, attrib"),
     ("04", "Rede", "ipconfig, ping, tracert, netstat, nslookup"),
     ("05", "Sistema", "tasklist, taskkill, shutdown, sfc, chkdsk, systeminfo"),
     ("06", "Curingas e redirecionamento", "*, ?, >, >>, | e &&"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Windows 11: Prompt de Comando — Informática",
    "Base: documentação oficial da Microsoft (comandos do Windows).", 75)

MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("Como estudar este material",
         "A banca pergunta **o que cada comando faz** e **qual opção** muda o seu comportamento: **dir /a** mostra ocultos, **ipconfig /all** traz o endereço "
         "físico (MAC), **ping -t** repete até ser interrompido, **shutdown /r** reinicia, **del** **não** envia para a Lixeira. Abra o Prompt no seu computador e "
         "**digite cada comando**: é a forma mais rápida de fixar."),

    h2("1. Conceitos"),
    bl("O **Prompt de Comando** (**cmd.exe**) é o interpretador de comandos do Windows, herdeiro do MS-DOS. No Windows 11, ele costuma abrir dentro do "
       "**Terminal do Windows**, que reúne em abas o Prompt, o **PowerShell** e outros shells.",
       "Formas de abrir: **Windows + R** e digitar **cmd**; pesquisar “cmd” no menu Iniciar; **Windows + X** e escolher **Terminal** ou **Terminal "
       "(Administrador)**.",
       "Comandos que alteram o sistema (como **sfc /scannow**) exigem o Prompt **como administrador**.",
       "Os comandos **não diferenciam maiúsculas de minúsculas**: **DIR** e **dir** são iguais.",
       "Ajuda: **help** lista os comandos; **comando /?** mostra a sintaxe e as opções (ex.: **copy /?**).",
       "Atalhos úteis: **seta para cima** repete comandos anteriores; **F7** mostra o histórico; **Tab** completa nomes de arquivos e pastas; **Ctrl + C** "
       "interrompe o comando em execução; **cls** limpa a tela; **exit** fecha a janela."),

    h2("2. Navegação"),
    tb(["Comando", "Função"], [0.25, 0.75], [
        ("**dir**", "Lista arquivos e pastas da pasta atual. **/a** inclui **ocultos** e de sistema; **/s** inclui **subpastas**; **/w** formato **largo**; **/p** pausa a cada tela"),
        ("**cd** (ou **chdir**)", "Mostra ou muda a pasta atual. **cd ..** sobe **um nível**; **cd \\** vai para a **raiz** da unidade"),
        ("**D:**", "Muda para a **unidade D:**. Para mudar de unidade e de pasta ao mesmo tempo: **cd /d D:\\Dados**"),
        ("**tree**", "Mostra a estrutura de pastas em forma de **árvore**"),
    ]),
    bl("**Caminho absoluto** começa pela unidade (**C:\\Users\\Ana\\Documentos**); **relativo** parte da pasta atual (**Documentos\\Provas**).",
       "Nomes com **espaço** devem ficar **entre aspas**: **cd \"Meus Arquivos\"**."),

    h2("3. Arquivos e pastas"),
    tb(["Comando", "Função"], [0.25, 0.75], [
        ("**md** (ou **mkdir**)", "Cria pasta"),
        ("**rd** (ou **rmdir**)", "Remove pasta **vazia**. **rd /s** remove a pasta **com todo o conteúdo**; **/q** não pede confirmação"),
        ("**copy**", "Copia arquivos (não copia subpastas)"),
        ("**xcopy**", "Copia arquivos **e árvores de pastas** (**/s** subpastas não vazias; **/e** inclusive vazias)"),
        ("**robocopy**", "Cópia **robusta** de pastas, com retomada e espelhamento (**/mir**); indicada para grandes volumes e backups"),
        ("**move**", "Move arquivos ou renomeia pastas"),
        ("**ren** (ou **rename**)", "Renomeia arquivos ou pastas"),
        ("**del** (ou **erase**)", "Exclui arquivos **sem passar pela Lixeira**. **/p** pede confirmação; **/s** inclui subpastas; **/q** modo silencioso; **/f** força a exclusão de arquivos somente leitura"),
        ("**type**", "Exibe o **conteúdo** de um arquivo de texto"),
        ("**attrib**", "Mostra ou altera **atributos**: **+h** oculto, **+r** somente leitura, **+s** sistema (o sinal **-** remove)"),
    ]),
    trap("Pegadinha: del e Lixeira",
         "Arquivos apagados com **del** ou **rd** **não vão para a Lixeira**: são removidos diretamente. A Lixeira é um recurso do **Explorador de Arquivos**."),

    h2("4. Comandos de rede"),
    tb(["Comando", "Função"], [0.25, 0.75], [
        ("**ipconfig**", "Mostra IP, máscara e gateway. **/all** inclui **endereço físico (MAC)**, DNS e DHCP; **/release** e **/renew** liberam e renovam o IP; "
         "**/flushdns** limpa o **cache DNS**"),
        ("**ping**", "Testa se um host responde (protocolo **ICMP**). No Windows, envia **4 pacotes** por padrão; **-t** envia até **Ctrl + C**; **-n** define a quantidade"),
        ("**tracert**", "Mostra a **rota** (os saltos/roteadores) até o destino"),
        ("**netstat**", "Lista **conexões** e **portas** abertas (**-a** todas; **-n** em números; **-o** com o PID do processo)"),
        ("**nslookup**", "Consulta o **DNS**: descobre o IP de um nome e vice-versa"),
        ("**hostname**, **getmac**", "Nome do computador; endereços MAC das placas"),
    ]),

    h2("5. Comandos de sistema"),
    tb(["Comando", "Função"], [0.25, 0.75], [
        ("**tasklist**", "Lista os **processos** em execução (equivale ao Gerenciador de Tarefas)"),
        ("**taskkill**", "Encerra processos: **/PID 1234** ou **/IM notepad.exe**; **/F** força"),
        ("**shutdown**", "**/s** **desliga**; **/r** **reinicia**; **/l** faz **logoff**; **/t 60** define o tempo em segundos; **/a** **cancela** o desligamento agendado"),
        ("**sfc /scannow**", "Verifica e **repara arquivos protegidos do sistema** (exige administrador)"),
        ("**chkdsk**", "Verifica o **disco**; **/f** corrige erros; **/r** localiza setores defeituosos"),
        ("**systeminfo**", "Mostra configuração do sistema: versão do Windows, memória, atualizações"),
        ("**ver**, **whoami**", "Versão do Windows; usuário conectado"),
    ]),
    tb(["Pelo Executar (Windows + R)", "Abre"], [0.35, 0.65], [
        ("**control**", "**Painel de Controle**"),
        ("**taskmgr**", "Gerenciador de Tarefas"),
        ("**msconfig**", "Configuração do Sistema (inicialização)"),
        ("**regedit**", "Editor do Registro"),
        ("**services.msc**, **devmgmt.msc**, **diskmgmt.msc**", "Serviços, Gerenciador de Dispositivos, Gerenciamento de Disco"),
    ]),

    h2("6. Curingas e redirecionamento"),
    tb(["Símbolo", "Significado", "Exemplo"], [0.2, 0.42, 0.38], [
        ("asterisco: *", "Qualquer sequência de caracteres (inclusive nenhum)", "**del *.tmp** apaga todos os .tmp"),
        ("interrogação: ?", "**Um** caractere qualquer", "**dir prova?.pdf** acha prova1.pdf, provaA.pdf"),
        ("**>**", "Envia a saída para um arquivo, **sobrescrevendo**", "**dir > lista.txt**"),
        ("**>>**", "Envia a saída **acrescentando** ao fim do arquivo", "**ipconfig >> rede.txt**"),
        ("**|** (pipe)", "Envia a saída de um comando como **entrada** de outro", "**tasklist | find \"chrome\"**"),
        ("**&&**", "Executa o segundo comando **só se o primeiro der certo**", "**md Nova && cd Nova**"),
    ]),

    h2("7. Como o Cebraspe cobra"),
    bl("**cd ..** sobe um nível; **cd \\** vai à raiz.",
       "**rd** sem **/s** só apaga pasta **vazia**.",
       "**del** **não** usa a Lixeira.",
       "**ipconfig /all** mostra o **MAC**; **/flushdns** limpa o cache DNS.",
       "**ping** usa **ICMP**; **tracert** mostra a **rota**.",
       "**>** sobrescreve; **>>** acrescenta.",
       "**shutdown /a** **cancela** o desligamento agendado."),
]

QUIZ = quiz([
    ("C", "No Prompt de Comando do Windows 11, o comando cd .. torna ativa a pasta de nível imediatamente superior.", "Sobe um nível."),
    ("E", "No Prompt de Comando, o comando dir exibe, por padrão, os arquivos ocultos e de sistema.", "Só com a opção /a."),
    ("C", "O comando dir /s lista o conteúdo da pasta atual e de todas as suas subpastas.", "Opção /s."),
    ("E", "O comando rd, sem opções, remove a pasta e todo o seu conteúdo.", "Sem /s, só remove pasta vazia."),
    ("C", "Arquivos excluídos com o comando del no Prompt de Comando não são enviados para a Lixeira.", "São removidos diretamente."),
    ("E", "O comando copy é o mais indicado para copiar uma pasta com toda a sua árvore de subpastas.", "Para árvores: xcopy ou robocopy."),
    ("C", "O comando type exibe o conteúdo de um arquivo de texto na tela.", "Ex.: type leia.txt."),
    ("E", "O comando attrib +r arquivo.txt torna o arquivo oculto.", "+r é somente leitura; oculto é +h."),
    ("C", "O comando ipconfig /all exibe, entre outras informações, o endereço físico (MAC) dos adaptadores de rede.", "Opção /all."),
    ("E", "O comando ipconfig /renew limpa o cache de resolução de nomes DNS.", "Isso é /flushdns; /renew renova o IP."),
    ("C", "No Windows, o comando ping envia, por padrão, quatro solicitações de eco ao destino.", "Padrão: 4."),
    ("E", "O comando ping utiliza o protocolo UDP para testar a conectividade.", "Usa ICMP."),
    ("C", "O comando tracert exibe a rota percorrida pelos pacotes até o destino.", "Mostra os saltos."),
    ("E", "O comando nslookup lista os processos em execução no computador.", "Isso é tasklist; nslookup consulta o DNS."),
    ("C", "O comando shutdown /r /t 0 reinicia o computador imediatamente.", "/r reinicia; /t 0 sem espera."),
    ("E", "O comando shutdown /a agenda o desligamento automático do computador.", "Cancela o desligamento agendado."),
    ("C", "O comando sfc /scannow verifica a integridade dos arquivos protegidos do sistema e deve ser executado com privilégios de administrador.", "System File Checker."),
    ("E", "No Prompt de Comando, o curinga ? substitui qualquer sequência de caracteres.", "Substitui um caractere; a sequência é o *."),
    ("C", "O comando dir > lista.txt grava a listagem da pasta no arquivo lista.txt, substituindo o conteúdo anterior.", "> sobrescreve."),
    ("E", "No Prompt de Comando, os comandos diferenciam letras maiúsculas de minúsculas.", "Não diferenciam."),
], 20)

SOURCES = ["Microsoft Learn: Windows commands (referência dos comandos do cmd).", SRC_A]
