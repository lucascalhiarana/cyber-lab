# Cybersecurity Lab

Language: [Português](./README.md) | [English](./README.en.md)

A personal learning portfolio documenting my transition into IT and my ongoing development in cybersecurity.

My immediate goal is to build practical experience in IT support and operations. Over time, I plan to deepen my focus on defensive security, including Blue Team and Security Operations Center (SOC) fundamentals.

This repository brings together hands-on labs, technical notes, educational Python projects, and simulated case studies. The projects are for learning and portfolio demonstration; they are not production security products or independently audited assessments.

## Selected Projects

### Blue Team, Logs, and Network Analysis

- [Python Log Analyzer](./security-tools/Python-log-analyzer/README.md) — analyzes sample Linux authentication logs, summarizes failed logins by source IP, and flags activity using a configurable threshold. This is a basic educational rule, not a SIEM or complete detection system.
- [Python Network Traffic Analyzer](./security-tools/python-network-traffic-analyzer/README.md) — reads simulated PCAP files and summarizes protocols, addresses, ports, and DNS queries.
- [Linux Logs and System Monitoring Lab](./linux/labs/linux-logs-and-monitoring.md) — practices Linux log discovery, SSH authentication event review, `journalctl` filtering, and service monitoring.
- [Linux Users, Groups, and Permissions Lab](./linux/labs/users-and-permissions.md) — practices user and group administration, file permissions, SGID, and permission troubleshooting.
- [ICMP and Wireshark Notes](./networking/redesnotas.md) — documents ICMP, `ping`, `tracert`, TTL, and packet inspection with Wireshark.

### Security Tools and Controlled Labs

- [HeaderGuard](./security-tools/Header-Guard/README.md) — a Python command-line tool that checks six HTTP security headers and provides heuristic findings. It is an initial triage aid, not a full website security assessment.
- [Hash Identifier](./security-tools/Identificador-Hash/README.md) — an educational tool that suggests possible hash formats from recognizable prefixes and string lengths. Length-based matches are candidates because multiple algorithms can share a length.
- [Controlled Authentication Testing Lab](./DIO/simulacao-ataques-forca-bruta-dio/README.md) — documents authentication testing in an isolated VirtualBox lab with Kali Linux and Metasploitable 2, alongside [defensive mitigation notes](./DIO/simulacao-ataques-forca-bruta-dio/mitigacao.md).
- [Malware and Defense Study](./DIO/estudo-malware-e-defesa-dio/README.md) — a conceptual study of ransomware and keylogger risks, focused on impact, prevention, and defense. Executable malware code is not included.

### Security Case Studies

These exercises use simulated organizations and scenarios. They distinguish stated evidence from assumptions and open questions.

- [Orion Health Services Ransomware Incident](./case-studies/orion-health-ransomware/README.md) — reviews response priorities and evidence gaps in a simulated incident.
- [RetailNova Cybersecurity Risk Assessment](./case-studies/retailnova-risk-assesment/README.md) — practices risk identification, scoring, treatment, and documentation of missing evidence.

## Repository Structure

| Folder | Contents |
|---|---|
| [linux/](./linux/) | Linux labs, command references, and administration exercises |
| [networking/](./networking/) | Networking notes and packet-analysis exercises |
| [security-tools/](./security-tools/) | Educational Python security and analysis projects |
| [DIO/](./DIO/) | Projects completed as part of DIO learning activities |
| [case-studies/](./case-studies/) | Simulated incident-response and risk-assessment exercises |
| [python/](./python/) | Python learning exercises |

## Skills I Am Practicing

- **IT support foundations:** user-focused communication, troubleshooting, and documenting steps.
- **Linux:** command-line use, users and groups, permissions, and system monitoring.
- **Networking:** TCP/IP fundamentals, ICMP, Wireshark, and basic PCAP review.
- **Python:** small command-line tools, file handling, and introductory log and network analysis.
- **Defensive security:** authentication concepts, basic event review, security fundamentals, and mitigation practices.
- **Lab tools:** VirtualBox, Wireshark, Nmap, Hydra, Medusa, and enum4linux in specific educational exercises.

These skills are at different stages of development and are practiced through the projects linked above.

## Next Learning Goals

- Continue practicing Linux administration and log review.
- Develop foundational incident investigation and detection skills.
- Build familiarity with SIEM concepts and platforms through guided labs.
- Continue developing Python projects for defensive security learning.
- Study security frameworks and map observations to relevant techniques and controls.

## Responsible Use

Security testing is limited to isolated lab environments and systems for which I have explicit authorization. Example data is for educational use. Do not use these exercises against accounts, devices, networks, or services without permission.

## Connect

- [LinkedIn](https://www.linkedin.com/in/lucascalhiarana/)
- [GitHub Profile](https://github.com/lucascalhiarana)

Some project documentation is in English and some is in Portuguese.
