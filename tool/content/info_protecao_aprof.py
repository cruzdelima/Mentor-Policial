# -- coding: utf-8 --
"""Informática · Firewall, antivírus, backup e mecanismos de segurança — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-13"

MATERIAL = material(
    "info-protecao-02", "INFO", TOPIC, "aprofundado",
    "Firewall, antivírus, backup e mecanismos de segurança", "Informática · Segurança da informação",
    "informatica_protecao_aprofundado", "Informatica_Firewall_Antivirus_Backup_APROFUNDADO.pdf",
    "Informática  ·  Segurança da informação",
    ["Firewall, antivírus", "e backup"],
    ["Firewall e DMZ, IDS e IPS, proxy, antimalware, tipos de backup e restauração, regra 3-2-1,",
     "atualizações e boas práticas, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Firewall", "filtro de pacotes, stateful, aplicação, pessoal e DMZ"),
     ("02", "Detecção e intermediação", "IDS, IPS, proxy, honeypot e VPN"),
     ("03", "Antimalware", "assinaturas, heurística, comportamento e quarentena"),
     ("04", "Backup", "completo, incremental, diferencial e a restauração"),
     ("05", "Boas práticas", "atualizações, contas, senhas e proteção contra ransomware"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Procedimentos de segurança: firewall, antivírus, backup e mecanismos de proteção — Informática",
    "Base: Cartilha de Segurança para Internet (CERT.br); NIST SP 800-41 (firewalls) e SP 800-94 (IDS/IPS).", 120)

THEORY = [
    exam("Como estudar este material",
         "Três temas certos em prova: (1) o que o **firewall** faz e o que ele **não** faz; (2) **IDS x IPS**; (3) **backup incremental x "
         "diferencial**, com a pergunta de quantos conjuntos são necessários para restaurar. Para o backup, desenhe a semana em uma linha do tempo."),

    h2("1. Firewall"),
    p("**Firewall** é o mecanismo (software, equipamento ou ambos) que **controla o tráfego** entre redes ou entre o computador e a rede, **permitindo "
      "ou bloqueando** conexões conforme **regras** (política). Funciona como a portaria de um prédio: confere quem entra e quem sai."),
    tb(["Tipo", "Como decide"], [0.26, 0.74], [
        ("**Filtro de pacotes** (stateless)", "Analisa cada pacote **isoladamente** pelo cabeçalho: IP de origem e destino, porta e protocolo"),
        ("**Stateful** (inspeção de estado)", "Acompanha o **estado das conexões**: aceita a resposta de uma conexão iniciada de dentro"),
        ("**De aplicação** (proxy firewall)", "Analisa o **conteúdo** do protocolo de aplicação (HTTP, e-mail); intermedia a conexão"),
        ("**Nova geração** (NGFW)", "Soma inspeção profunda de pacotes, identificação de aplicações, IPS e filtragem de conteúdo"),
        ("**Pessoal**", "Instalado no próprio computador (como o Firewall do Windows)"),
        ("**WAF**", "Firewall de aplicação web: protege sites contra ataques como injeção de SQL"),
    ]),
    bl("O firewall **não** é antivírus: **não** remove malware nem impede que o usuário execute um anexo infectado ou caia em phishing.",
       "**Não** protege contra ataques que **não passam** por ele (por exemplo, um pen drive infectado ou um ataque interno na mesma rede).",
       "**DMZ** (zona desmilitarizada): segmento de rede **intermediário** entre a internet e a rede interna, onde ficam os servidores que precisam ser "
       "acessados de fora (web, e-mail). Se forem invadidos, a rede interna continua protegida.",
       "A boa prática é “**negar tudo** e liberar só o necessário”."),

    h2("2. Detecção, prevenção e intermediação"),
    tb(["Mecanismo", "Função"], [0.22, 0.78], [
        ("**IDS**", "Sistema de **detecção** de intrusão: monitora e **alerta** sobre atividades suspeitas (passivo). Pode ser de rede (NIDS) ou de host (HIDS)"),
        ("**IPS**", "Sistema de **prevenção** de intrusão: detecta e **bloqueia** automaticamente (ativo), posicionado no caminho do tráfego"),
        ("**Proxy**", "Intermediário entre os usuários e a internet: controla o acesso a sites, registra navegação e pode fazer cache"),
        ("**Honeypot**", "Sistema-**isca**, propositalmente vulnerável, para atrair e estudar atacantes"),
        ("**VPN**", "Túnel criptografado sobre rede pública para acesso seguro à rede interna"),
        ("**Antispam**", "Filtra mensagens indesejadas e muitas tentativas de phishing"),
    ]),
    p("IDS e IPS identificam ataques por **assinatura** (padrões conhecidos) ou por **anomalia** (desvio do comportamento normal, que pode gerar "
      "**falsos positivos**)."),

    h2("3. Antimalware (antivírus)"),
    bl("Detecção por **assinatura**: compara arquivos com uma base de códigos maliciosos conhecidos; exige **atualização** constante da base e não detecta "
       "pragas novas.",
       "Detecção **heurística**: procura características e trechos típicos de malware, o que permite pegar **variantes desconhecidas**.",
       "Detecção por **comportamento**: observa ações suspeitas em execução (como criptografar muitos arquivos de uma vez).",
       "**Sandbox**: executa o arquivo suspeito em ambiente isolado para observar o que faz.",
       "**Quarentena**: isola o arquivo suspeito, sem apagá-lo, impedindo que seja executado.",
       "Verificação **em tempo real** (ao abrir, baixar ou executar) e **sob demanda** (agendada ou manual).",
       "Recomenda-se **um só** antivírus com proteção em tempo real: dois ao mesmo tempo podem conflitar."),

    h2("4. Backup"),
    p("**Backup** é a cópia de segurança dos dados, para recuperação em caso de perda, falha, exclusão acidental ou ransomware. O Windows marca os "
      "arquivos alterados com o **atributo de arquivamento** (bit de arquivo); os tipos de backup diferem em quais arquivos copiam e se **desmarcam** "
      "esse atributo."),
    tb(["Tipo", "O que copia", "Desmarca?", "Restauração"], [0.16, 0.4, 0.14, 0.3], [
        ("**Completo** (normal)", "**Todos** os arquivos selecionados", "**Sim**", "Só o último completo"),
        ("**Incremental**", "Os alterados desde o **último backup** (completo ou incremental)", "**Sim**", "Último completo + **todos** os incrementais"),
        ("**Diferencial**", "Os alterados desde o **último completo**", "**Não**", "Último completo + **último** diferencial"),
        ("**Cópia**", "Todos os selecionados", "Não", "Não interfere na rotina"),
        ("**Diário**", "Os alterados **no dia**", "Não", "Complementar"),
    ]),
    p("Exemplo: completo no **domingo** e falha na **quinta**. Com **incrementais** diários (seg a qua), restauram-se o completo + 3 incrementais "
      "(backup rápido, restauração mais trabalhosa). Com **diferenciais**, o completo + o diferencial de **quarta** (backup cada dia maior, "
      "restauração mais simples)."),
    bl("**Regra 3-2-1**: **3** cópias dos dados, em **2** mídias diferentes, sendo **1** fora do local (off-site, como a nuvem).",
       "Contra **ransomware**, mantenha uma cópia **desconectada** (offline) ou imutável: o malware criptografa também os discos ligados ao computador.",
       "**Teste a restauração** periodicamente: backup que não restaura não é backup.",
       "Guarde os backups em local seguro e, se possível, **criptografados**.",
       "**RAID** e espelhamento aumentam a disponibilidade, mas **não substituem** o backup (uma exclusão é replicada nos discos)."),

    h2("5. Boas práticas"),
    bl("**Atualizações** (patches) do sistema e dos programas corrigem vulnerabilidades: ative a atualização automática.",
       "Use conta **sem privilégios de administrador** no dia a dia.",
       "Senhas fortes e únicas, gerenciador de senhas e **verificação em duas etapas**.",
       "Desconfie de anexos e links; confira o endereço do site; baixe programas de fontes oficiais.",
       "**Hardening**: desativar serviços e portas desnecessários, reduzindo a superfície de ataque.",
       "Criptografe dispositivos móveis e mídias removíveis (BitLocker, criptografia do celular)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Firewall filtra tráfego por regras; não é antivírus e não impede a execução de anexos.",
       "IDS alerta; IPS bloqueia.",
       "Incremental desmarca e restaura com todos; diferencial não desmarca e restaura com o último.",
       "Antivírus por assinatura precisa de base atualizada; heurística pega o desconhecido.",
       "Backup offline contra ransomware; regra 3-2-1."),
]

QUIZ = quiz([
    ("C", "O firewall controla o tráfego entre redes com base em regras previamente definidas.", "Permite ou bloqueia."),
    ("E", "O firewall pessoal remove automaticamente vírus presentes nos arquivos do computador.", "Não é antivírus."),
    ("C", "O IDS monitora o tráfego e emite alertas sobre atividades suspeitas, sem necessariamente bloqueá-las.", "Detecção."),
    ("E", "O IPS limita-se a registrar as intrusões, sem capacidade de bloqueio.", "O IPS bloqueia; quem só alerta é o IDS."),
    ("C", "A DMZ abriga servidores acessíveis pela internet, separando-os da rede interna.", "Zona intermediária."),
    ("E", "O backup diferencial copia apenas os arquivos alterados desde o último backup incremental.", "Desde o último completo."),
    ("C", "O backup incremental copia os arquivos alterados desde o último backup, seja completo ou incremental.", "E desmarca o atributo."),
    ("E", "Na restauração de uma rotina com backups diferenciais, são necessários o último completo e todos os diferenciais.",
     "Basta o último diferencial."),
    ("C", "Na restauração de uma rotina com backups incrementais, são necessários o último completo e todos os incrementais posteriores.", "Em ordem."),
    ("E", "O antivírus baseado exclusivamente em assinaturas detecta com eficiência pragas ainda desconhecidas.", "Para o desconhecido: heurística."),
    ("C", "A quarentena isola o arquivo suspeito sem excluí-lo.", "Impede a execução."),
    ("E", "O backup completo não altera o atributo de arquivamento dos arquivos copiados.", "Desmarca o atributo."),
    ("C", "Manter uma cópia de backup desconectada do computador é medida eficaz contra ransomware.", "Offline ou imutável."),
    ("E", "O espelhamento de discos (RAID 1) torna desnecessária a realização de backups.", "Exclusões são replicadas."),
    ("C", "A regra 3-2-1 recomenda três cópias, em duas mídias diferentes, sendo uma fora do local.", "Off-site."),
    ("E", "O honeypot é um sistema de produção protegido ao máximo para impedir qualquer acesso de atacantes.", "É isca, propositalmente vulnerável."),
    ("C", "O filtro de pacotes analisa informações do cabeçalho, como endereços IP e portas.", "Stateless."),
    ("E", "O firewall impede que o usuário execute um anexo infectado recebido por e-mail.", "Não age sobre o arquivo executado pelo usuário."),
    ("C", "Os backups diferenciais tendem a crescer a cada dia, até o próximo backup completo.", "Acumulam as alterações."),
    ("E", "Recomenda-se instalar dois antivírus com proteção em tempo real simultânea para dobrar a proteção.", "Podem conflitar."),
], 20)

SOURCES = ["CERT.br, Cartilha de Segurança para Internet (fascículos Mecanismos de segurança e Backup); NIST SP 800-41 e SP 800-94.", SRC_A]
