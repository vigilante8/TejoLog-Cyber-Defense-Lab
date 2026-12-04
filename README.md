
# TejoLog Cyber Defense Lab — V1.0

![License](https://img.shields.io/badge/License-MIT-green)
![Python](https://img.shields.io/badge/Python-3-3776AB)
![HTML5](https://img.shields.io/badge/HTML5-E34F26)
![CSS3](https://img.shields.io/badge/CSS3-1572B6)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D4)
![Version](https://img.shields.io/badge/Version-1.0-green)

## Overview

TejoLog Cyber Defense Lab is an educational cybersecurity
project designed to demonstrate the integration of intrusion
detection, intrusion prevention, firewall rules and file
integrity monitoring within a simulated enterprise network.

The application combines Python security engines with
an interactive web-based monitoring dashboard.

Developed as part of cybersecurity training at IEFP,
Portugal, with AI-assisted development and practical
validation.

## Features

- Network Intrusion Detection System simulation (NIDS)
- Host Intrusion Detection System simulation (HIDS)
- Intrusion Prevention System simulation (IPS)
- Firewall policy simulation
- SHA-256 file integrity monitoring
- Network segmentation visualization
- Interactive security dashboard
- Local HTTP API
- JSON and JSONL security logs
- Automated Windows startup

## Technologies

| Technology | Purpose |
|---|---|
| Python | Security engines and backend |
| HTML5 | Dashboard structure |
| CSS3 | User interface design |
| JavaScript | Dashboard interaction |
| JSON | Configuration and data |
| JSONL | Security event logging |
| SHA-256 | File integrity verification |
| PowerShell | Testing and validation |
| CMD | Automated startup |

## Network Architecture

The simulated enterprise infrastructure includes:

- Internet
- ISP Router
- pfSense firewall representation
- DMZ: 172.16.10.0/24
- Administrative LAN: 192.168.1.0/24
- Warehouse LAN: 192.168.20.0/24
- Guest Wi-Fi: 10.10.0.0/24

## Security Scenarios

The laboratory processes simulated events representing:

- SSH brute force
- VPN brute force
- SQL injection attempts
- Cross-site scripting (XSS)
- Unauthorized communication between network segments

## Test Results

| Metric | Result |
|---|---:|
| Simulated network events | 22 |
| Standalone IDS alerts | 5 |
| High severity alerts | 4 |
| Medium severity alerts | 1 |
| Firewall blocks | 9 |
| Additional IPS blocks | 2 |
| Total blocks in IPS mode | 11 |

### IDS versus IPS

| Mode | Allowed | Firewall blocks | IPS blocks |
|---|---:|---:|---:|
| IDS | 13 | 9 | 0 |
| IPS | 11 | 9 | 2 |

The integrated simulation generates three IDS alerts
after firewall filtering.

### File Integrity Monitoring

The SHA-256 integrity engine performs real hash
verification against a local demonstration file.

The following tests were successfully performed:

- Original file integrity verification
- Unauthorized modification detection
- Integrity restoration
- Independent SHA-256 validation using PowerShell

## Requirements

- Windows
- Python 3 installed and available in PATH
- PowerShell
- Modern web browser

No additional Python packages are required.

## Getting Started

1. Download or clone this repository.
2. Open the project folder.
3. Run EXECUTAR_LAB.cmd.
4. Wait for the local server to start.
5. The dashboard will open automatically.

Local address:

http://127.0.0.1:8000

Keep the server terminal open during operation.

Press CTRL+C in the server terminal to stop it.

## Manual Execution

Verify the environment:

    python verificar_ambiente.py

Validate network configuration:

    python testes/teste_rede.py

Run the IDS engine:

    python motor_ids.py

Run the firewall and IPS simulation:

    python firewall.py

Initialize the integrity demonstration:

    python motor_siv.py

Verify current file integrity:

    python motor_siv.py --verificar

Start the local server:

    python servidor.py

Note: Running the integrity demonstration without
arguments recreates the demonstration baseline.
Use --verificar to check the existing baseline.

## Project Structure

    TejoLog-Cyber-Defense-Lab/
    |
    +-- dados/
    +-- integridade/
    +-- logs/
    +-- testes/
    |
    +-- app.js
    +-- EXECUTAR_LAB.cmd
    +-- firewall.py
    +-- index.html
    +-- motor_ids.py
    +-- motor_siv.py
    +-- servidor.py
    +-- style.css
    +-- verificar_ambiente.py
    +-- README.md

## Educational Purpose and Limitations

This project is an educational simulation.

It does not capture real network traffic, execute real
attacks or enforce firewall rules on physical networks.

pfSense, Suricata, Wazuh and AIDE are conceptual
references and are not installed as real services.

The local file integrity verification is real.

The web server operates locally at 127.0.0.1.

This application is not intended to replace
production-grade cybersecurity solutions.

## Portugues — Apresentacao do Projeto

O TejoLog Cyber Defense Lab e um laboratorio academico
de ciberseguranca desenvolvido para demonstrar a
integracao entre sistemas IDS, IPS, firewalls e
verificacao de integridade de ficheiros.

O projeto utiliza Python, HTML, CSS e JavaScript,
permitindo visualizar eventos simulados de seguranca
atraves de um painel interativo.

Foi desenvolvido no contexto da formacao em
ciberseguranca do IEFP, em Portugal.

## Future Improvements

- Integration with professional IDS platforms
- Real log ingestion in controlled environments
- Container-based deployment
- Extended security analytics
- Additional detection rules
- Automated software testing

## Author

**Erick_Bras**

Computer Engineering | Full Stack Development |
Cybersecurity | Data Analytics | Artificial Intelligence |
IT Infrastructure & Automation

GitHub: https://github.com/vigilante8

## Version

V1.0 — December 2026

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.
