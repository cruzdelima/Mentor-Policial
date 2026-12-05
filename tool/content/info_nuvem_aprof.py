# -- coding: utf-8 --
"""Informática · Computação em nuvem — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-10"

MATERIAL = material(
    "info-nuvem-02", "INFO", TOPIC, "aprofundado",
    "Computação em nuvem", "Informática · Redes e internet",
    "informatica_nuvem_aprofundado", "Informatica_Computacao_Nuvem_APROFUNDADO.pdf",
    "Informática  ·  Redes e internet",
    ["Computação", "em nuvem"],
    ["Características essenciais, modelos de serviço (IaaS, PaaS, SaaS), modelos de implantação,",
     "armazenamento e sincronização, vantagens e riscos, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito", "a definição do NIST e as 5 características essenciais"),
     ("02", "Modelos de serviço", "IaaS, PaaS e SaaS: quem gerencia o quê"),
     ("03", "Modelos de implantação", "pública, privada, comunitária e híbrida"),
     ("04", "Na prática", "armazenamento, sincronização, virtualização e contêineres"),
     ("05", "Vantagens e riscos", "custos, disponibilidade, segurança e responsabilidade compartilhada"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Computação na nuvem (cloud computing) — Informática",
    "Base: NIST SP 800-145 (The NIST Definition of Cloud Computing).", 100)

THEORY = [
    exam("Como estudar este material",
         "As bancas seguem a definição do **NIST** (instituto de padrões dos EUA). Decore as **5 características essenciais**, os **3 modelos de "
         "serviço** com um exemplo de cada e os **4 modelos de implantação**. O item típico pergunta em que modelo se encaixa um serviço "
         "(o Gmail é SaaS; uma máquina virtual alugada é IaaS)."),

    h2("1. Conceito"),
    p("Computação em nuvem é um modelo que permite acesso **ubíquo, conveniente e sob demanda**, pela rede, a um conjunto **compartilhado** de "
      "recursos computacionais configuráveis (redes, servidores, armazenamento, aplicações e serviços), que podem ser **rapidamente provisionados e "
      "liberados** com mínimo esforço de gerenciamento ou interação com o provedor (NIST)."),
    tb(["Característica essencial", "Significado"], [0.32, 0.68], [
        ("**Autosserviço sob demanda**", "O cliente contrata e ajusta recursos sozinho, sem interação humana com o provedor"),
        ("**Amplo acesso pela rede**", "Acesso pela rede, de dispositivos variados (computador, celular, tablet)"),
        ("**Agrupamento de recursos** (pooling)", "Recursos do provedor atendem vários clientes (**multilocatário**); o cliente, em geral, não sabe a "
         "localização exata, mas pode escolher a região"),
        ("**Elasticidade rápida**", "Recursos **aumentam ou diminuem** conforme a demanda, até automaticamente; parecem ilimitados ao cliente"),
        ("**Serviço medido**", "O uso é **monitorado e medido**: paga-se pelo que se usa (**pay-as-you-go**)"),
    ]),

    h2("2. Modelos de serviço"),
    tb(["Modelo", "O que o provedor entrega", "Exemplos"], [0.16, 0.5, 0.34], [
        ("**IaaS**", "**Infraestrutura**: máquinas virtuais, armazenamento, redes. O cliente instala e gerencia o **sistema operacional** e as aplicações",
         "Amazon EC2, Azure Virtual Machines, Google Compute Engine"),
        ("**PaaS**", "**Plataforma** para desenvolver e implantar aplicações: o provedor cuida do SO, do ambiente de execução e do banco; o cliente cuida "
         "do **código** e dos dados", "Google App Engine, Azure App Service, Heroku"),
        ("**SaaS**", "**Software** pronto, usado pelo navegador ou aplicativo; o provedor gerencia tudo", "Gmail, Microsoft 365, Google Docs, Dropbox, "
         "Salesforce"),
    ]),
    p("Quanto mais se sobe de IaaS para SaaS, **menos** o cliente gerencia e **menos** controle tem. Há outras siglas de mercado: **DaaS** (desktop), "
      "**FaaS** ou **serverless** (funções executadas sob demanda), **BaaS** (backup) e **STaaS** (armazenamento)."),

    h2("3. Modelos de implantação"),
    tb(["Modelo", "Características"], [0.2, 0.8], [
        ("**Pública**", "Infraestrutura do **provedor**, aberta ao público em geral; recursos compartilhados entre clientes"),
        ("**Privada**", "Uso **exclusivo** de uma organização; pode ficar nas instalações dela (on-premises) ou em terceiro"),
        ("**Comunitária**", "Compartilhada por organizações com **interesses comuns** (missão, requisitos de segurança), como órgãos de governo"),
        ("**Híbrida**", "Combinação de duas ou mais nuvens (por exemplo, privada e pública) ligadas por tecnologia que permite a portabilidade de dados "
         "e aplicações; ex.: usar a pública nos picos de demanda (cloud bursting)"),
    ]),

    h2("4. Na prática"),
    bl("**Armazenamento em nuvem**: OneDrive, Google Drive, Dropbox, iCloud. Permite **sincronizar** arquivos entre dispositivos e **compartilhar** por "
       "link, com permissões (visualizar, comentar, editar).",
       "**Sincronização não é backup**: se o arquivo for apagado ou criptografado por ransomware em um dispositivo, a alteração pode ser replicada "
       "para a nuvem. Muitos serviços têm **lixeira** e **histórico de versões**, que ajudam na recuperação.",
       "**Edição colaborativa** em tempo real (Google Docs, Microsoft 365).",
       "**Virtualização**: um servidor físico executa várias **máquinas virtuais** isoladas, controladas pelo **hipervisor**. É a base técnica da nuvem.",
       "**Contêineres** (Docker, Kubernetes): isolam aplicações compartilhando o mesmo kernel; mais leves que máquinas virtuais.",
       "**Computação de borda** (edge): processamento perto de onde os dados são gerados, para reduzir latência."),

    h2("5. Vantagens e riscos"),
    tb(["Vantagens", "Riscos e cuidados"], [0.5, 0.5], [
        ("Troca de investimento em equipamentos (**CAPEX**) por despesa operacional (**OPEX**)", "**Dependência da conexão** com a internet"),
        ("Escalabilidade e elasticidade", "**Aprisionamento** ao fornecedor (lock-in)"),
        ("Alta disponibilidade e redundância geográfica", "Privacidade, **localização dos dados** e conformidade (LGPD)"),
        ("Acesso de qualquer lugar e atualização automática", "Custos que crescem sem controle"),
    ]),
    p("**Responsabilidade compartilhada**: o provedor protege a infraestrutura da nuvem; o cliente continua responsável pelo que coloca nela "
      "(dados, contas, senhas, configurações de acesso). Quanto mais perto do SaaS, mais responsabilidade fica com o provedor, mas **os dados e os "
      "acessos são sempre do cliente**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Classificar o serviço em IaaS, PaaS ou SaaS.",
       "Reconhecer as características do NIST (elasticidade, serviço medido, autosserviço).",
       "Diferenciar nuvem pública, privada, comunitária e híbrida.",
       "Sincronização x backup; dependência de internet; responsabilidade do cliente sobre os dados."),
]

QUIZ = quiz([
    ("C", "A elasticidade rápida permite aumentar ou reduzir os recursos contratados conforme a demanda.", "Característica do NIST."),
    ("E", "No modelo SaaS, o cliente é responsável por instalar e atualizar o sistema operacional dos servidores.", "No SaaS, o provedor gerencia tudo."),
    ("C", "O aluguel de máquinas virtuais, em que o cliente gerencia o sistema operacional, é exemplo de IaaS.", "Infraestrutura."),
    ("E", "O Gmail é exemplo de plataforma como serviço (PaaS).", "É software como serviço (SaaS)."),
    ("C", "No PaaS, o cliente desenvolve e implanta suas aplicações sem gerenciar a infraestrutura subjacente.", "Plataforma."),
    ("E", "A nuvem comunitária é aquela aberta ao público em geral.", "Isso é a pública; comunitária atende organizações com interesses comuns."),
    ("C", "A nuvem híbrida combina duas ou mais nuvens distintas, como uma privada e uma pública.", "Com portabilidade."),
    ("E", "O serviço medido impede a cobrança proporcional ao uso dos recursos.", "Permite justamente pagar pelo uso."),
    ("C", "O agrupamento de recursos permite que o provedor atenda vários clientes com os mesmos recursos físicos.", "Multilocatário."),
    ("E", "A nuvem privada deve, obrigatoriamente, estar fisicamente instalada nas dependências da organização.", "Pode estar em terceiro."),
    ("C", "Serviços de armazenamento em nuvem permitem sincronizar arquivos entre diferentes dispositivos do usuário.", "OneDrive, Google Drive."),
    ("E", "A sincronização com a nuvem equivale a um backup, pois impede a propagação de exclusões feitas no dispositivo.", "A exclusão pode ser replicada."),
    ("C", "O autosserviço sob demanda permite ao cliente provisionar recursos sem interação humana com o provedor.", "Painel ou API."),
    ("E", "Na computação em nuvem, a segurança dos dados do cliente é responsabilidade exclusiva do provedor.", "Responsabilidade compartilhada."),
    ("C", "A virtualização é uma das tecnologias que viabilizam a computação em nuvem.", "Hipervisor e máquinas virtuais."),
    ("E", "A computação em nuvem dispensa conexão de rede para acesso aos recursos.", "Amplo acesso pela rede é característica essencial."),
    ("C", "A adoção da nuvem permite substituir investimento em equipamentos por despesa proporcional ao uso.", "CAPEX por OPEX."),
    ("E", "O amplo acesso pela rede restringe o uso da nuvem a computadores de mesa.", "Dispositivos variados."),
    ("C", "O Microsoft 365, utilizado pelo navegador, é exemplo de software como serviço.", "SaaS."),
    ("E", "Contêineres são máquinas virtuais completas, cada uma com seu próprio kernel.", "Compartilham o kernel do hospedeiro."),
], 20)

SOURCES = ["NIST, Special Publication 800-145, The NIST Definition of Cloud Computing (2011).", SRC_A]
