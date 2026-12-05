# -- coding: utf-8 --
"""Informática · Firewall, antivírus, backup e mecanismos de segurança — RESUMO (revisão)."""
from common import *
from info_protecao_aprof import TOPIC

MATERIAL = material(
    "info-protecao-01", "INFO", TOPIC, "resumo",
    "Firewall, antivírus, backup e mecanismos de segurança", "Informática · Segurança da informação",
    "informatica_protecao", "Informatica_Firewall_Antivirus_Backup_RESUMO.pdf",
    "Informática  ·  Segurança da informação",
    ["Firewall, antivírus", "e backup"], RES_SUB,
    RES_ITEMS("firewall, IDS e IPS, antimalware e backup"),
    "Tópico do edital: Firewall, antivírus e backup — Informática",
    "Base: CERT.br; NIST SP 800-41 e 800-94.", 25)

THEORY = [
    exam("O que a banca cobra", "**Limites do firewall**, **IDS x IPS**, **tipos de backup** e **antivírus**."),
    tb(["Tema", "Regra"], [0.24, 0.76], [
        ("**Firewall**", "Filtra tráfego por regras; não remove malware; não impede executar anexo"),
        ("**Tipos**", "Pacotes (cabeçalho); stateful (estado); aplicação/proxy (conteúdo); NGFW; pessoal; WAF"),
        ("**DMZ**", "Servidores públicos isolados da rede interna"),
        ("**IDS x IPS**", "IDS detecta e alerta (passivo); IPS detecta e bloqueia (ativo)"),
        ("**Antimalware**", "Assinatura (conhecidos, base atualizada); heurística (desconhecidos); comportamento; quarentena isola"),
        ("**Completo**", "Tudo; desmarca"),
        ("**Incremental**", "Desde o último backup; desmarca; restaura com completo + todos"),
        ("**Diferencial**", "Desde o último completo; não desmarca; restaura com completo + último"),
        ("**Boas práticas**", "3-2-1; cópia offline contra ransomware; testar restauração; RAID não é backup"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Firewall **não é** antivírus.",
       "IDS **alerta**; IPS **bloqueia**.",
       "DMZ: **servidores públicos**.",
       "Incremental: **todos** na restauração.",
       "Diferencial: **último** na restauração.",
       "Diferencial **não desmarca**.",
       "Assinatura: **base atualizada**.",
       "Ransomware: **cópia offline**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROTEÇÃO",
    "rootSub": "Firewall, antivírus, backup",
    "left": [
        {"label": "Firewall", "items": ["Regras", "Stateful", "Não é antivírus"]},
        {"label": "Rede", "items": ["DMZ", "Proxy", "VPN"]},
        {"label": "Intrusão", "items": ["IDS: alerta", "IPS: bloqueia", "Honeypot: isca"]},
        {"label": "Antimalware", "items": ["Assinatura", "Heurística", "Quarentena"]},
    ],
    "right": [
        {"label": "Completo", "items": ["Copia tudo", "Desmarca", "Base da rotina"]},
        {"label": "Incremental", "items": ["Desde o último", "Desmarca", "Restaura todos"]},
        {"label": "Diferencial", "items": ["Desde o completo", "Não desmarca", "Restaura o último"]},
        {"label": "Boas práticas", "items": ["Regra 3-2-1", "Cópia offline", "Testar restauração"]},
    ],
}

QUIZ = quiz([
    ("C", "O IPS é capaz de bloquear automaticamente o tráfego identificado como malicioso.", "Prevenção ativa."),
    ("E", "O firewall dispensa o uso de antivírus, pois bloqueia qualquer código malicioso.", "Funções diferentes."),
    ("C", "O backup diferencial não desmarca o atributo de arquivamento.", "Por isso acumula."),
    ("E", "O backup incremental copia todos os arquivos, independentemente de alteração.", "Só os alterados desde o último backup."),
    ("C", "A detecção heurística pode identificar variantes de malware ainda não catalogadas.", "Características típicas."),
    ("E", "A DMZ é o segmento onde ficam os computadores dos usuários internos.", "Ficam os servidores acessíveis de fora."),
    ("C", "Com backups diferenciais, a restauração exige o último completo e o último diferencial.", "Só dois conjuntos."),
    ("E", "RAID e backup são mecanismos equivalentes e intercambiáveis.", "RAID não protege contra exclusão."),
    ("C", "O firewall stateful acompanha o estado das conexões estabelecidas.", "Inspeção de estado."),
    ("E", "O IDS bloqueia as conexões maliciosas antes que alcancem a rede.", "IDS alerta; quem bloqueia é o IPS."),
], 10)

SOURCES = ["CERT.br; NIST SP 800-41 e 800-94.", SRC_R]
