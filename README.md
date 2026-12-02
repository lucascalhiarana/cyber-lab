# Cybersecurity Lab

Idiomas: [Português](./README.md) | [English](./README.en.md)

Portfólio pessoal de estudos que documenta minha transição para a área de TI e meu desenvolvimento em cibersegurança.

Meu objetivo imediato é desenvolver competências práticas e ganhar experiência em suporte e operações de TI. No médio prazo, quero aprofundar meus estudos em segurança defensiva, especialmente fundamentos de Blue Team e operações de SOC (Centro de Operações de Segurança).

Este repositório reúne laboratórios práticos, notas técnicas, projetos educacionais em Python e estudos de caso simulados. Os projetos são voltados ao aprendizado e à apresentação de portfólio; não são produtos de segurança para produção nem avaliações auditadas de forma independente.

## Projetos em destaque

### Blue Team, logs e análise de redes

- [Analisador de logs em Python](./security-tools/Python-log-analyzer/README.md) — analisa logs Linux de autenticação de exemplo, resume falhas por endereço IP de origem e sinaliza atividade com um limite configurável. É uma regra educacional básica, não um SIEM nem um sistema completo de detecção.
- [Analisador de tráfego de rede em Python](./security-tools/python-network-traffic-analyzer/README.md) — lê arquivos PCAP simulados e resume protocolos, endereços, portas e consultas DNS.
- [Laboratório de logs e monitoramento Linux](./linux/labs/linux-logs-and-monitoring.md) — pratica a localização de logs, a revisão de eventos de autenticação SSH, filtros com `journalctl` e o monitoramento de serviços.
- [Laboratório de usuários, grupos e permissões Linux](./linux/labs/users-and-permissions.md) — pratica administração de usuários e grupos, permissões de arquivos, SGID e investigação de problemas de acesso.
- [Notas de ICMP e Wireshark](./networking/redesnotas.md) — documenta ICMP, `ping`, `tracert`, TTL e inspeção de pacotes com Wireshark.

### Ferramentas de segurança e laboratórios controlados

- [HeaderGuard](./security-tools/Header-Guard/README.md) — ferramenta de linha de comando em Python que verifica seis cabeçalhos de segurança HTTP e apresenta resultados heurísticos. É um recurso inicial de triagem, não uma avaliação completa de segurança de sites.
- [Identificador de hashes](./security-tools/Identificador-Hash/README.md) — ferramenta educacional que sugere possíveis formatos de hash a partir de prefixos reconhecíveis e comprimentos. Correspondências baseadas apenas no tamanho são possibilidades, pois algoritmos diferentes podem ter o mesmo comprimento.
- [Laboratório controlado de testes de autenticação](./DIO/simulacao-ataques-forca-bruta-dio/README.md) — documenta testes de autenticação em um laboratório isolado no VirtualBox, com Kali Linux e Metasploitable 2, e inclui [notas de mitigação defensiva](./DIO/simulacao-ataques-forca-bruta-dio/mitigacao.md).
- [Estudo de malware e defesa](./DIO/estudo-malware-e-defesa-dio/README.md) — estudo conceitual dos riscos de ransomware e keyloggers, com foco em impactos, prevenção e defesa. Não inclui código executável de malware.

### Estudos de caso de segurança

Estes exercícios usam organizações e cenários simulados. Eles distinguem as evidências apresentadas das suposições e das perguntas ainda em aberto.

- [Incidente simulado de ransomware na Orion Health Services](./case-studies/orion-health-ransomware/README.md) — revisa prioridades de resposta e lacunas de evidência em um incidente simulado.
- [Avaliação de riscos de cibersegurança da RetailNova](./case-studies/retailnova-risk-assesment/README.md) — pratica identificação e classificação de riscos, tratamentos e registro de informações ausentes.

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| [linux/](./linux/) | Laboratórios, referências de comandos e exercícios de administração Linux |
| [networking/](./networking/) | Notas de redes e exercícios de análise de pacotes |
| [security-tools/](./security-tools/) | Projetos educacionais de segurança e análise em Python |
| [DIO/](./DIO/) | Projetos realizados em atividades de aprendizado da DIO |
| [case-studies/](./case-studies/) | Exercícios simulados de resposta a incidentes e avaliação de riscos |
| [python/](./python/) | Exercícios de aprendizado de Python |

## Competências em desenvolvimento

- **Fundamentos de suporte de TI:** comunicação com usuários, solução de problemas e documentação de etapas.
- **Linux:** linha de comando, usuários e grupos, permissões e monitoramento do sistema.
- **Redes:** fundamentos de TCP/IP, ICMP, Wireshark e análise básica de PCAP.
- **Python:** pequenos programas de linha de comando, manipulação de arquivos e análise introdutória de logs e redes.
- **Segurança defensiva:** conceitos de autenticação, revisão básica de eventos, fundamentos de segurança e práticas de mitigação.
- **Ferramentas de laboratório:** VirtualBox, Wireshark, Nmap, Hydra, Medusa e enum4linux, usadas em exercícios educacionais específicos.

Essas competências estão em diferentes etapas de desenvolvimento e são praticadas nos projetos indicados acima.

## Próximos objetivos de estudo

- Continuar praticando administração Linux e revisão de logs.
- Desenvolver fundamentos de investigação de incidentes e detecção.
- Conhecer conceitos e plataformas SIEM por meio de laboratórios guiados.
- Continuar desenvolvendo projetos em Python para estudo de segurança defensiva.
- Estudar frameworks de segurança e relacionar observações a técnicas e controles relevantes.

## Uso responsável

Os testes de segurança são limitados a laboratórios isolados e sistemas para os quais tenho autorização explícita. Os dados de exemplo são educacionais. Não use estes exercícios contra contas, dispositivos, redes ou serviços sem permissão.

## Contato

- [LinkedIn](https://www.linkedin.com/in/lucascalhiarana/)
- [Perfil no GitHub](https://github.com/lucascalhiarana)

Algumas documentações de projetos estão em português e outras em inglês.
