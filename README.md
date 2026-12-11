# TejoLog Cyber Defense Lab — V1.0.1

![License](https://img.shields.io/badge/License-MIT-green)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![HTML5](https://img.shields.io/badge/HTML5-E34F26)
![CSS3](https://img.shields.io/badge/CSS3-1572B6)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D4)
![Version](https://img.shields.io/badge/Version-1.0.1-green)
![Status](https://img.shields.io/badge/Status-Functional-brightgreen)
![Environment](https://img.shields.io/badge/Environment-Educational-blue)
![Dependencies](https://img.shields.io/badge/External_Dependencies-None-brightgreen)

**Security & Stability Update — 11 December 2026**

[Changelog](CHANGELOG.md) · [Security policy](SECURITY.md) · [Recovery guide (PT)](RECUPERACAO.md)

## Overview

TejoLog Cyber Defense Lab is an educational cybersecurity
project designed to demonstrate the integration of intrusion
detection, intrusion prevention, firewall rules and file
integrity monitoring within a simulated enterprise network.

The application combines Python security engines with
an interactive web-based monitoring dashboard.

Users can interact with the laboratory, modify demonstration
files, reprocess simulated security events and observe
changes through the dashboard while the local server
remains operational.

An independent open-source educational project, developed
with AI assistance and practical technical validation.

The project is intended for students, cybersecurity
enthusiasts, developers and IT professionals interested
in understanding fundamental cyber defense mechanisms.

---

## Table of Contents

- [Objectives](#objectives)
- [Features](#features)
- [Technologies](#technologies)
- [Network Architecture](#network-architecture)
- [Security Scenarios](#security-scenarios)
- [Test Results](#test-results)
- [Requirements](#requirements)
- [Installation Guide](#installation-guide)
- [Getting Started](#getting-started)
- [Manual Execution](#manual-execution)
- [Dashboard User Guide](#dashboard-user-guide)
- [Real-Time File Integrity Monitoring](#real-time-file-integrity-monitoring)
- [IDS and IPS Practical Demonstration](#ids-and-ips-practical-demonstration)
- [Network Configuration Demonstration](#network-configuration-demonstration)
- [Troubleshooting](#troubleshooting)
- [Independent Environment Validation](#independent-environment-validation)
- [Project Structure](#project-structure)
- [Educational Purpose and Limitations](#educational-purpose-and-limitations)
- [Português — Guia de Utilização](#português--guia-de-utilização)
- [Future Improvements](#future-improvements)
- [Author](#author)
- [Version](#version)
- [License](#license)

---

## Objectives

The main objectives of this project are:

- Demonstrate fundamental cybersecurity defense mechanisms.
- Understand the differences between IDS and IPS.
- Explore network segmentation and firewall policies.
- Simulate security events within an enterprise infrastructure.
- Demonstrate file integrity verification using SHA-256.
- Understand the relationship between security engines,
  event logs, HTTP APIs and monitoring dashboards.
- Provide an interactive environment for cybersecurity education.
- Develop practical skills in Python, web development
  and security monitoring.

---

## Features

- Network Intrusion Detection System simulation (NIDS)
- Host Intrusion Detection System simulation (HIDS)
- Intrusion Prevention System simulation (IPS)
- Firewall policy simulation
- Default Deny policy representation
- SHA-256 file integrity monitoring
- Automatic dashboard refresh every 10 seconds
- Manual dashboard refresh
- Live verification of the monitored demonstration file
- Network segmentation visualization
- Interactive security dashboard
- IDS alert severity filtering
- Firewall action filtering
- IDS and IPS mode comparison
- Local HTTP API
- JSON and JSONL security logs
- Automated Windows startup
- Manual server startup
- No external Python package dependencies
- Local HTTP Host validation, security headers and inactivity timeout
- Structural JSON/JSONL validation on the API
- Fixed SHA-256 reference for the demonstration file and explicit integrity states
- Atomic per-file writes for generated results and integrity data
- Startup diagnostics, HTTP self-test and automated regression tests

---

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
| HTTP | Local API communication |
| PowerShell | Testing and validation |
| CMD | Automated startup |
| Git | Version control |
| GitHub | Source code distribution |

---

## Network Architecture

The simulated enterprise infrastructure includes:

- Internet
- ISP Router
- pfSense firewall representation
- DMZ: 172.16.10.0/24
- Administrative LAN: 192.168.1.0/24
- Warehouse LAN: 192.168.20.0/24
- Guest Wi-Fi: 10.10.0.0/24

### Logical Network Representation

```mermaid
flowchart TD
    A[Internet] --> B[ISP Router]
    B --> C[pfSense Firewall Representation]
    C --> D[DMZ - 172.16.10.0/24]
    C --> E[Administrative LAN - 192.168.1.0/24]
    C --> F[Warehouse LAN - 192.168.20.0/24]
    C --> G[Guest Wi-Fi - 10.10.0.0/24]

    D --> H[Web Server]
    D --> I[Email Server]
    D --> J[VPN Gateway]

    E --> K[Windows Workstations]
    E --> L[Windows Server]
    E --> M[Domain Controller]

    F --> N[Linux Terminals]
    F --> O[Label Printers]
    F --> P[IP Cameras]

    G --> Q[Guest Devices]
```

This architecture represents a fictional logistics company
with different network segments and security requirements.

---

## Security Scenarios

The laboratory processes simulated events representing:

- SSH brute force
- VPN brute force
- SQL injection attempts
- Cross-site scripting (XSS)
- Unauthorized communication between network segments

These scenarios are processed as educational data.

The laboratory does not execute real attacks or generate
malicious network traffic.

---

## Test Results

The following results were obtained using the original
demonstration scenarios distributed with the original version and revalidated for V1.0.1.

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

The results may change if users modify the original
simulation scenarios or detection rules.

### File Integrity Monitoring

The SHA-256 integrity engine performs real hash
verification against a local demonstration file.

The following tests were successfully performed:

- Original file integrity verification
- Unauthorized modification detection
- Integrity restoration
- Independent SHA-256 validation using PowerShell
- Missing monitored file, invalid or missing baseline, and read error handling
- Live recovery without restarting the server

The current integrity state is distinct from the stored demonstration history. The history is not a continuous audit log.

---

## Requirements

### Software Requirements

- Windows
- Python 3.11 or newer (3.14 recommended), accessible through `python` or `py -3`
- TCP port 8000 available on the local computer
- PowerShell
- Modern web browser

The original development environment used Python 3.14. The minimum accepted by the launcher is 3.11; not every Python release has been tested. Python tests and startup were also exercised on Linux with Python 3.13.5.

No additional Python packages are required.

The following tools are optional:

- Visual Studio Code
- Git
- GitHub account

A GitHub account is not required to download the
public repository.

### Internet Requirements

An Internet connection is required to download the
project and install Python, if necessary.

After installation, the laboratory operates locally
without requiring an Internet connection.

---

## Installation Guide

### Step 1 — Download the Project

Access the official repository:

https://github.com/vigilante8/TejoLog-Cyber-Defense-Lab

Click:

**Code > Download ZIP**

Extract the downloaded ZIP file into a folder on
your computer.

Alternatively, users with Git installed can clone
the repository:

```powershell
git clone https://github.com/vigilante8/TejoLog-Cyber-Defense-Lab.git
```

### Step 2 — Install Python

If Python is not installed, download it from the
official website:

https://www.python.org/downloads/windows/

Python 3.14 is recommended because it was used in
the original development environment.

During installation, if the installer presents the
following option, enable it:

**Add Python to PATH**

Complete the installation and open a new PowerShell
window.

### Step 3 — Verify Python Installation

Execute:

```powershell
python --version
```

The terminal should display the installed Python version.

If the command is not recognized, try:

```powershell
py -3 --version
```

If the `py` command works, it can be used instead of
`python` in the manual execution commands (use `py -3`).

For example:

```powershell
py -3 servidor.py
```

### Step 4 — Open the Project Folder

Navigate to the extracted project folder.

Right-click an empty area inside the folder and
select **Open in Terminal**, if available.

Alternatively, open PowerShell and navigate to the
project directory using the `cd` command.

Confirm that the project files are present:

```powershell
Get-ChildItem
```

The directory should contain files such as:

- servidor.py
- motor_ids.py
- motor_siv.py
- firewall.py
- index.html
- EXECUTAR_LAB.cmd
- iniciar_lab.py
- verificar_ambiente.py

---

## Getting Started

Extract the entire project first. Run only trusted, reviewed code and follow your system's security policy. Use one server instance at a time.

### Method 1 — Automatic Execution (Windows CMD)

Open the project folder and run `EXECUTAR_LAB.cmd`. It checks for a functional Python 3.11+ interpreter (`python`, then `py -3`), runs the startup diagnostics, starts the local server, checks its HTTP response and attempts to open the browser.

### Method 2 — Python Launcher (recommended manual alternative)

Open PowerShell in the extracted project folder:

```powershell
python iniciar_lab.py
```

If `python` is unavailable but the Python launcher works:

```powershell
py -3 iniciar_lab.py
```

Use `python iniciar_lab.py --teste-arranque` to verify startup and exit without opening a browser. Use `python iniciar_lab.py --sem-browser` to keep the server running without opening the browser automatically. These options also work with `py -3`.

### Method 3 — Direct Server Execution

On Windows, double-click `servidor.py` in File Explorer **if `.py` files are associated with a compatible Python interpreter**. If the file opens in an editor or nothing happens, use a terminal instead:

```powershell
python servidor.py
```

Or `py -3 servidor.py`. Open http://127.0.0.1:8000 manually. Keep the server window open; press Ctrl+C in the server terminal to stop it.

Direct server execution uses the same HTTP handler and dashboard, but skips the launcher's environment diagnostics, startup self-test and exclusive Windows port-binding setup. It does not open the browser automatically. Run `python verificar_ambiente.py` first when troubleshooting.

### Important Windows Security Notice

Windows security mechanisms such as Smart App Control may block the CMD script. This occurred on a second Windows computer; direct execution of `servidor.py` worked there with Python installed and configured, and the dashboard refreshed every 10 seconds.

Do not disable Windows security protections or bypass organizational policies. Use an approved manual method only after reviewing the source and confirming that execution is permitted. If Python execution is also blocked, stop and consult the security notification or your administrator.

All methods use http://127.0.0.1:8000. Do not expose the laboratory to other computers or the Internet.

---

## Manual Execution

All commands must be executed in PowerShell from
inside the project directory.

### Verify the Environment

```powershell
python verificar_ambiente.py
```

### Validate Network Configuration

```powershell
python testes/teste_rede.py
```

### Verify Existing File Integrity

```powershell
python motor_siv.py --verificar
```

### Start the Local Server

```powershell
python iniciar_lab.py
```

For direct execution, see Method 3 above.

Open the following address in your browser:

http://127.0.0.1:8000

The repository includes the original demonstration
data, logs and integrity baseline.

It is not necessary to regenerate these files before
opening the dashboard.

### Additional Security Engine Commands

Run the standalone IDS engine:

```powershell
python motor_ids.py
```

Run the firewall and IPS simulation:

```powershell
python firewall.py
```

Reset the integrity demonstration only when intended, after preserving evidence:

```powershell
python motor_siv.py --demo
```

Verify current file integrity:

```powershell
python motor_siv.py --verificar
```

> **Warning:** Running `motor_siv.py` without arguments
> or with `--demo` recreates the demonstration file and its integrity baseline and writes a new demonstration report.
>
> Use `--verificar` when checking the existing baseline.
> Do not regenerate the baseline during a file modification
> detection exercise. `--verificar` returns 0 for intact, 1 for altered/removed and 2 for invalid/missing baseline, read errors or invalid arguments. See [RECUPERACAO.md](RECUPERACAO.md).

---

## Dashboard User Guide

The dashboard provides several security monitoring sections.

| Section | Purpose |
|---|---|
| Overview | General security indicators |
| Network Topology | Enterprise network representation |
| IDS Alerts | Detection events and severity levels |
| Firewall / IPS | Simulated traffic filtering and prevention |
| File Integrity / SIV | Current SHA-256 integrity verification |
| Configuration | Detection rules and simulation scenarios |

The dashboard interface is presented in Portuguese.

### Automatic Refresh

The dashboard requests updated information from
the local API every 10 seconds.

Users can also use the manual refresh button.

The server must remain operational for the dashboard
to receive updated information.

### Local API Endpoints

| Endpoint | Purpose |
|---|---|
| `/api/status` | Server operational status |
| `/api/rede` | Network configuration |
| `/api/alertas` | IDS alerts |
| `/api/firewall` | Firewall and IPS results |
| `/api/siv` | Integrity demonstration history |
| `/api/siv/estado` | Current file integrity status |
| `/api/regras` | Detection rules |
| `/api/cenarios` | Simulation scenarios |

For example, the current integrity status can
be inspected directly through:

http://127.0.0.1:8000/api/siv/estado

The API returns information in JSON format.

---

## Real-Time File Integrity Monitoring

This practical demonstration allows users to observe
how the integrity monitoring system detects changes
to a local file while the server remains operational.

The integrity verification is real and uses SHA-256.

The dashboard displays the current integrity status
through periodic API requests.

### Step 1 — Start the Server

Open the first PowerShell terminal inside the
project directory.

Execute:

```powershell
python servidor.py
```

Open:

http://127.0.0.1:8000

Select the **Integridade SIV** section.

Keep this terminal and the browser open throughout
the demonstration.

### Step 2 — Open a Second Terminal

Open another PowerShell terminal inside the
same project directory.

The first terminal must continue running the server.

The second terminal will be used to modify and
restore the monitored file.

### Step 3 — Verify the Original Integrity

Execute:

```powershell
python motor_siv.py --verificar
```

Expected status:

```text
INTEGRO
```

The original SHA-256 hash should match the
current SHA-256 hash.

### Step 4 — Create a Backup

Create a temporary backup outside the project directory:

```powershell
$backup = Join-Path $env:TEMP ("TejoLog-config-" + [guid]::NewGuid().ToString() + ".bak")
Copy-Item .\integridade\config_demo.txt $backup
```

Keep the second PowerShell terminal open so that
the backup path remains available.

This backup allows the original file to be restored
without changing its encoding or line endings.

### Step 5 — Open the Monitored File

Execute:

```powershell
notepad .\integridade\config_demo.txt
```

The original content is:

```ini
EMPRESA=TejoLog
FIREWALL=ATIVO
POLITICA=DEFAULT_DENY
MONITORIZACAO=ATIVA
```

### Step 6 — Simulate an Unauthorized Modification

Change the following line:

```ini
MONITORIZACAO=ATIVA
```

To:

```ini
MONITORIZACAO=INATIVA
```

Save the file.

Do not restart the server.

Do not modify `baseline.json`.

Do not execute `motor_siv.py` without arguments.

### Step 7 — Observe the Dashboard

Return to the browser.

Wait for the next automatic refresh, normally within
10 seconds, or use the manual refresh button.

Expected current status:

```text
ALTERADO
```

The dashboard should display:

- A modified file integrity status.
- A different current SHA-256 hash.
- A mismatch between the original and current hashes.

The current state can also be inspected through:

http://127.0.0.1:8000/api/siv/estado

To independently confirm the detection in PowerShell:

```powershell
python motor_siv.py --verificar
```

The verification command checks the existing baseline
without recreating it.

### Step 8 — Restore the Original File

In the second PowerShell terminal, execute:

```powershell
Copy-Item $backup .\integridade\config_demo.txt -Force
```

Verify the restored file:

```powershell
python motor_siv.py --verificar
```

Return to the dashboard and wait for the next
automatic refresh.

Expected current status:

```text
INTEGRO
```

The original and current hashes should match again.

After successful restoration, the temporary backup
can be removed:

```powershell
Remove-Item $backup
```

### Expected Demonstration Results

| Stage | Integrity Status | Hash Comparison |
|---|---|---|
| Original file | INTEGRO | Match |
| Modified file | ALTERADO | Mismatch |
| Restored file | INTEGRO | Match |

### Integrity Monitoring Workflow

```mermaid
flowchart TD
    A[Original Demonstration File] --> B[Original SHA-256 Hash]
    B --> C[Stored Integrity Baseline]

    D[User Modifies File] --> E[Current SHA-256 Calculation]

    C --> F{Compare Hashes}
    E --> F

    F -->|Hashes Match| G[INTEGRO]
    F -->|Hashes Differ| H[ALTERADO]

    G --> I[Local HTTP API]
    H --> I

    I --> J[Security Dashboard]
    J --> K[Automatic Refresh Every 10 Seconds]
```

### Understanding the Results

SHA-256 generates a cryptographic hash based on
the exact bytes of a file.

Even a small modification changes the resulting hash.

Changes in spaces, encoding or line endings can
also produce a different hash.

The current integrity status is checked through
the API when the dashboard requests updated data.

The historical integrity demonstration results
are separate from the current status.

Running `motor_siv.py --verificar` does not append
a new entry to the historical demonstration report.

The laboratory demonstrates integrity verification,
not continuous operating system-level file surveillance.

---

## IDS and IPS Practical Demonstration

The laboratory allows users to compare intrusion
detection and intrusion prevention behavior.

### Demonstration 1 — Compare IDS and IPS Modes

1. Start the local server.
2. Open the dashboard.
3. Select the Firewall / IPS section.
4. Select IDS mode.
5. Observe the number of allowed and blocked events.
6. Select IPS mode.
7. Compare the results.

Expected results using the original scenarios:

| Metric | IDS Mode | IPS Mode |
|---|---:|---:|
| Total events | 22 | 22 |
| Allowed events | 13 | 11 |
| Firewall blocks | 9 | 9 |
| IPS blocks | 0 | 2 |

The IDS mode demonstrates detection and alerting
without additional IPS blocking.

The IPS mode demonstrates additional simulated
prevention decisions.

Switching modes in the dashboard displays the
corresponding simulation results.

It does not modify the Windows firewall or any
physical network device.

### Demonstration 2 — Reprocess Security Events

Keep the server running.

Open a second PowerShell terminal inside the
project directory.

Execute:

```powershell
python motor_ids.py
```

Then execute:

```powershell
python firewall.py
```

These commands reprocess the configured simulation
scenarios and regenerate their corresponding results.

Return to the dashboard and refresh the information.

If the original scenarios and rules have not changed,
the resulting security indicators should remain
equivalent to the original results.

### Demonstration 3 — Explore Simulation Scenarios

The simulation data is stored in:

```text
dados/cenarios.json
```

The detection rules are stored in:

```text
dados/regras.json
```

Advanced users can explore these files and modify
the educational simulation data.

Recommended procedure:

1. Create backup copies of the original JSON files.
2. Keep the local server running.
3. Open the simulation configuration files.
4. Modify an existing simulated event while preserving
   the original JSON structure.
5. Save the changes.
6. Validate the JSON syntax.
7. Reprocess the security engines.
8. Observe the updated dashboard.
9. Restore the original configuration when finished.
10. Reprocess the engines again to restore the
    original simulation results.

Validate the simulation scenarios:

```powershell
python -m json.tool dados/cenarios.json
```

Validate the detection rules:

```powershell
python -m json.tool dados/regras.json
```

Reprocess the results:

```powershell
python motor_ids.py
python firewall.py
```

The dashboard automatically retrieves updated
information, but it does not automatically execute
the IDS or firewall engines when their configuration
files are modified.

The engines must be executed again to regenerate
the corresponding simulation results.

All modifications must remain within the educational
simulation environment.

---

## Network Configuration Demonstration

The network topology displayed in the dashboard
is based on the following file:

```text
dados/rede.json
```

Users can explore how configuration data is reflected
in the graphical interface.

### Example

Keep the server running.

Open a second PowerShell terminal and create a
temporary backup:

```powershell
$redeBackup = Join-Path $env:TEMP ("TejoLog-rede-" + [guid]::NewGuid().ToString() + ".json")
Copy-Item .\dados\rede.json $redeBackup
```

Open the configuration file:

```powershell
notepad .\dados\rede.json
```

Locate the existing network segment name:

```json
"nome": "LAN administrativa"
```

Change it to:

```json
"nome": "LAN administrativa - DEMO"
```

Save the file.

Validate the JSON syntax:

```powershell
python -m json.tool dados/rede.json
```

Return to the Network Topology section of the dashboard.

Wait for the automatic refresh or refresh manually.

The updated network segment name should appear.

Restore the original configuration:

```powershell
Copy-Item $redeBackup .\dados\rede.json -Force
```

After confirming the restoration, remove the
temporary backup:

```powershell
Remove-Item $redeBackup
```

This demonstration modifies only the simulated
network representation.

It does not change the actual network configuration
of the computer.

---

## Troubleshooting

### Problem 1 — Python Is Not Recognized

Possible Windows message:

```text
Python was not found.
```

Possible causes:

- Python is not installed.
- Python was not added to PATH.
- PowerShell was opened before Python installation.
- Windows is resolving the command through a
  Microsoft Store application alias.

First, close and reopen PowerShell.

Execute:

```powershell
python --version
```

If necessary, try:

```powershell
py -3 --version
```

Locate the available executables:

```powershell
where.exe python
where.exe py
```

List Python installations using the launcher,
if supported:

```powershell
py -0p
```

If Python is installed but unavailable through PATH,
review the Python installation settings or the Windows
environment variables.

If Windows is using a Microsoft Store alias instead
of the installed Python executable, review:

**Settings > Apps > Advanced app settings >
App execution aliases**

If Python is not installed, download it from:

https://www.python.org/downloads/windows/

### Problem 2 — Windows Blocks EXECUTAR_LAB.cmd

The unsigned CMD script may be blocked by Windows security. Do not disable antivirus, Smart App Control or other protections. After reviewing the source, if execution is permitted, use `python iniciar_lab.py` (or `py -3 iniciar_lab.py`).

Alternatively, double-click `servidor.py` if the `.py` extension is associated with Python, or run `python servidor.py` in PowerShell. Open http://127.0.0.1:8000 manually. This direct method was confirmed on the second Windows computer. If Python execution is also blocked, stop and review the notification or contact your administrator.

### Problem 3 — Dashboard Does Not Open Automatically

Confirm that the server is running.

Open the following address manually:

http://127.0.0.1:8000

### Problem 4 — Dashboard Shows Server Unavailable

Confirm that the server terminal remains open.

If the server was stopped, execute:

```powershell
python servidor.py
```

Check the server status through:

http://127.0.0.1:8000/api/status

### Problem 5 — Port 8000 Is Already in Use

Check whether another process is listening
on port 8000:

```powershell
Get-NetTCPConnection -LocalPort 8000 -State Listen
```

If another instance of the TejoLog server is already
running, stop that instance using `CTRL+C` in its
corresponding terminal.

Do not terminate unknown processes without identifying
their purpose.

### Problem 6 — Dashboard Opened Directly from index.html

The dashboard requires communication with the
local HTTP API.

Do not open `index.html` directly from File Explorer.

Start the server:

```powershell
python servidor.py
```

Then access:

http://127.0.0.1:8000

### Problem 7 — Integrity Status Remains ALTERADO

The original file may not have been restored
with exactly the same bytes.

Restore the original backup created before
the modification.

Verify the integrity again:

```powershell
python motor_siv.py --verificar
```

Do not recreate the baseline simply to suppress
an integrity warning.

### Problem 8 — Dashboard Results Do Not Change

Confirm that:

- The local server is running.
- The modified file was saved.
- The correct project directory is being used.
- The JSON configuration is valid.
- The dashboard has refreshed.
- The corresponding security engine has been
  executed again, when required.

The file integrity status is verified through
the API, while IDS and firewall simulation results
must be regenerated by their respective engines.

---

## Independent Environment Validation

V1.0.1 was validated on the development Windows computer with Python 3.14.7. The direct `py -3` launcher invocation was also verified with Python 3.14.11. An isolated Linux copy was tested with Python 3.13.5. The original demonstration results were preserved.

| Validation | Result |
|---|---|
| Integrity unit tests | 10/10 passed |
| JSON/JSONL unit tests | 7/7 passed |
| Startup unit tests | 5/5 passed |
| HTTP route checks | 16/16 expected responses |
| Network configuration | 4 segments, 0 errors |
| HTTP inactivity timeout | Approximately 10 seconds |
| IDS/firewall/IPS regression | Original results preserved |
| Live SIV states | Six states validated, including recovery |
| Backup recovery | Original Git bundle and ZIP recovered and compared |

The candidate V1.0.1 ZIP was transferred to a second Windows computer. The author confirmed that the CMD was blocked, but direct execution of `servidor.py` started the server, displayed the intact dashboard and refreshed every 10 seconds. The full automated suite was not repeated on that computer. The original V1.0 had previously been tested after downloading from GitHub; the V1.0.1 candidate test was performed before publication.

### Run the tests locally

From the project directory, with no server running:

```powershell
python -m unittest discover -s testes -p "teste_*.py" -v
python testes/teste_rede.py
python iniciar_lab.py --teste-arranque
```

Use the unmodified demonstration data for these tests. The test suite checks expected original values; modified scenarios can produce different results. Tests that simulate errors use isolated data or temporary paths. See [RECUPERACAO.md](RECUPERACAO.md) for recovery guidance.

These checks are educational validation, not a comprehensive security audit or certification. The audit report and backup files are retained separately in the author's separate validation records, not distributed in the public repository.

---

## Project Structure

```text
TejoLog-Cyber-Defense-Lab/
|
+-- dados/
|   +-- cenarios.json
|   +-- rede.json
|   +-- regras.json
|
+-- integridade/
|   +-- baseline.json
|   +-- config_demo.txt
|
+-- logs/
|   +-- alertas_ids.jsonl
|   +-- firewall_resultados.json
|   +-- siv_resultados.json
|
+-- testes/
|   +-- teste_rede.py
|   +-- teste_integridade.py
|   +-- teste_validacao_json.py
|   +-- teste_arranque.py
|
+-- .gitattributes
+-- .gitignore
+-- app.js
+-- EXECUTAR_LAB.cmd
+-- firewall.py
+-- index.html
+-- LICENSE
+-- motor_ids.py
+-- motor_siv.py
+-- servidor.py
+-- style.css
+-- verificar_ambiente.py
+-- iniciar_lab.py
+-- validacao_json.py
+-- escrita_atomica.py
+-- RECUPERACAO.md
+-- SECURITY.md
+-- CHANGELOG.md
+-- README.md
```

### Main Components

| Component | Responsibility |
|---|---|
| motor_ids.py | Simulated intrusion detection |
| firewall.py | Firewall and IPS simulation |
| motor_siv.py | SHA-256 file integrity verification |
| servidor.py | Local HTTP server and API |
| app.js | Dashboard interaction and data updates |
| index.html | Dashboard structure |
| style.css | Dashboard visual design |
| EXECUTAR_LAB.cmd | Automated Windows startup |
| verificar_ambiente.py | Environment verification |
| iniciar_lab.py | Startup diagnostics and HTTP self-test |
| validacao_json.py | Structural validation of API data |
| escrita_atomica.py | Atomic per-file output writes |
| testes/ | Automated integrity, JSON, startup and network checks |
| teste_rede.py | Network configuration validation |
| baseline.json | Original integrity reference |
| config_demo.txt | Monitored demonstration file |

---

## Educational Purpose and Limitations

This project is an educational simulation.

It does not capture real network traffic, execute real
attacks or enforce firewall rules on physical networks.

pfSense, Suricata, Wazuh and AIDE are conceptual
references and are not installed as real services.

The local file integrity verification is real.

The SHA-256 verification applies to the demonstration
file configured in the laboratory.

The baseline is checked against a fixed SHA-256 reference in trusted code. This protects the demonstration against inconsistent data/baseline changes, not against an attacker who can modify the trusted code or execution environment. A valid timestamp is checked for format, not pinned to its original value.

The API validates JSON/JSONL structure; the standalone IDS and firewall engines still read input JSON directly. Atomic replacement is per file, not a multi-file transaction or a guarantee against power loss. The HTTP inactivity timeout is not comprehensive denial-of-service protection. See [SECURITY.md](SECURITY.md).

The dashboard updates its information periodically
through the local API.

The IDS and IPS engines process simulated events
rather than live network traffic.

The web server operates locally at 127.0.0.1.

The application is intended for local educational use
and should not be exposed directly to the Internet.

No administrative privileges are normally required
to operate the laboratory.

This application is not intended to replace
production-grade cybersecurity solutions.

---

## Português — Guia de Utilização

### Apresentação do Projeto

O TejoLog Cyber Defense Lab é um laboratório de código aberto
de cibersegurança desenvolvido para demonstrar a
integração entre sistemas IDS, IPS, firewalls e
verificação de integridade de ficheiros.

O projeto utiliza Python, HTML, CSS e JavaScript,
permitindo visualizar eventos simulados de segurança
através de um painel interativo.

É um projeto independente de aprendizagem em cibersegurança,
com desenvolvimento assistido por inteligência artificial
e validação técnica prática.

O laboratório permite compreender conceitos de
deteção, prevenção, segmentação de redes, análise
de eventos e monitorização de integridade.

### 1. Descarregar o Laboratório

Aceder ao repositório:

https://github.com/vigilante8/TejoLog-Cyber-Defense-Lab

Selecionar:

**Code > Download ZIP**

Extrair o ficheiro ZIP para uma pasta no computador.

Não é necessário possuir uma conta GitHub, instalar
o Git ou utilizar o Visual Studio Code.

### 2. Instalar o Python

Caso o Python não esteja instalado, aceder a:

https://www.python.org/downloads/windows/

É necessário Python 3.11 ou superior. Recomenda-se a versão 3.14, utilizada no ambiente de desenvolvimento. Nem todas as versões foram testadas.

Durante a instalação, caso seja apresentada a opção
**Add Python to PATH**, deverá ser selecionada.

Após a instalação, abrir uma nova janela do PowerShell.

Executar:

```powershell
python --version
```

Caso o comando não seja reconhecido, experimentar:

```powershell
py -3 --version
```

Se o comando `py` funcionar, poderá ser utilizado
em substituição do comando `python`, usando `py -3`.

### 3. Executar Automaticamente

Extrair todos os ficheiros e executar `EXECUTAR_LAB.cmd` na pasta do projeto. O script verifica o interpretador Python, executa o diagnóstico e o teste HTTP de arranque e tenta abrir o navegador.

### 4. Executar Manualmente

Se o CMD for bloqueado pelo Windows, não desativar o antivírus, o Smart App Control nem outras proteções. Após rever o código e confirmar que a execução é permitida, abrir o PowerShell na pasta do projeto.

**Método recomendado — lançador Python:**

```powershell
python iniciar_lab.py
```

Ou `py -3 iniciar_lab.py`. Para testar o arranque e terminar automaticamente, usar `python iniciar_lab.py --teste-arranque`. Para manter o servidor ativo sem abrir o navegador, usar `python iniciar_lab.py --sem-browser`.

**Método direto — servidor.py:**

Com o Python 3.11+ instalado e a extensão `.py` associada ao interpretador, fazer duplo clique em `servidor.py`. Caso abra num editor ou não funcione, executar no PowerShell:

```powershell
python servidor.py
```

Ou `py -3 servidor.py`. Abrir manualmente http://127.0.0.1:8000. Manter a janela do servidor aberta; terminar com Ctrl+C no terminal do servidor.

Este método foi confirmado num segundo computador Windows, onde o CMD foi bloqueado. O painel ficou operacional, com integridade confirmada e atualização a cada 10 segundos. O arranque direto não executa o diagnóstico, o autoteste HTTP nem a configuração de ligação exclusiva da porta do lançador. Se a execução Python também for bloqueada, consultar a notificação ou o administrador, sem contornar as proteções.

**Diagnóstico e verificações opcionais antes de iniciar:**

```powershell
python verificar_ambiente.py
python testes/teste_rede.py
python motor_siv.py --verificar
```

A porta 8000 deve estar disponível. Não é necessário regenerar os dados de demonstração para abrir o painel.

### 5. Conhecer o Painel de Monitorização

O painel apresenta as seguintes áreas:

- Visão geral.
- Topologia de rede.
- Alertas IDS.
- Firewall e IPS.
- Integridade SIV.
- Configuração.

O painel consulta automaticamente a API a cada
10 segundos.

Também é possível atualizar os dados manualmente.

### 6. Demonstrar a Monitorização de Integridade

Esta demonstração permite observar a deteção de
uma alteração num ficheiro com o servidor ligado.

**Passo 1 — Manter o servidor em funcionamento.**

No primeiro terminal:

```powershell
python servidor.py
```

Se o servidor já estiver ligado, não é necessário
iniciá-lo novamente.

Abrir o painel e selecionar **Integridade SIV**.

**Passo 2 — Abrir um segundo terminal PowerShell.**

O segundo terminal deverá estar localizado dentro
da mesma pasta do projeto.

**Passo 3 — Confirmar a integridade original.**

```powershell
python motor_siv.py --verificar
```

O resultado esperado é:

```text
INTEGRO
```

**Passo 4 — Criar uma cópia de segurança.**

```powershell
$backup = Join-Path $env:TEMP ("TejoLog-config-" + [guid]::NewGuid().ToString() + ".bak")
Copy-Item .\integridade\config_demo.txt $backup
```

**Passo 5 — Abrir o ficheiro monitorizado.**

```powershell
notepad .\integridade\config_demo.txt
```

Conteúdo original:

```ini
EMPRESA=TejoLog
FIREWALL=ATIVO
POLITICA=DEFAULT_DENY
MONITORIZACAO=ATIVA
```

Alterar a última linha para:

```ini
MONITORIZACAO=INATIVA
```

Guardar o ficheiro.

**Passo 6 — Observar a alteração no painel.**

Regressar ao navegador.

Aguardar a próxima atualização automática,
normalmente dentro de 10 segundos.

Também é possível utilizar o botão de atualização
manual do painel.

O estado esperado é:

```text
ALTERADO
```

O hash SHA-256 atual deverá ser diferente do
hash original.

É possível confirmar a alteração através do
segundo terminal:

```powershell
python motor_siv.py --verificar
```

**Passo 7 — Restaurar o ficheiro original.**

```powershell
Copy-Item $backup .\integridade\config_demo.txt -Force
```

Verificar novamente:

```powershell
python motor_siv.py --verificar
```

Após a atualização do painel, o estado esperado é:

```text
INTEGRO
```

Depois de confirmar o restauro, eliminar a cópia
temporária:

```powershell
Remove-Item $backup
```

Durante todo este procedimento, o servidor
permanece ligado.

Não é necessário reiniciar o servidor para
observar as alterações.

### 7. Compreender a Demonstração

| Situação | Estado esperado |
|---|---|
| Ficheiro original | INTEGRO |
| Ficheiro modificado | ALTERADO |
| Ficheiro restaurado | INTEGRO |

O sistema calcula o hash SHA-256 do ficheiro atual
e compara-o com o hash original armazenado
no ficheiro `baseline.json`.

Quando os hashes são diferentes, é identificada
uma alteração de integridade.

A verificação do estado atual é efetuada através
da API durante as consultas do painel.

O histórico dos testes de demonstração é independente
do estado atual apresentado.

### 8. Atenção ao Ficheiro de Referência

Durante a demonstração, não executar:

```powershell
python motor_siv.py
```

Este comando, quando executado sem argumentos ou com `--demo`, recria o ficheiro de demonstração e a referência de integridade e escreve um novo relatório. Preservar as evidências antes de repor a demonstração.

Para verificar a integridade existente, utilizar:

```powershell
python motor_siv.py --verificar
```

Não modificar manualmente o ficheiro:

```text
integridade/baseline.json
```

### 9. Demonstrar a Diferença entre IDS e IPS

Com o servidor ligado:

1. Aceder à secção Firewall / IPS.
2. Selecionar o modo IDS.
3. Observar os eventos permitidos e bloqueados.
4. Selecionar o modo IPS.
5. Comparar os resultados.

Resultados dos cenários originais:

| Indicador | IDS | IPS |
|---|---:|---:|
| Eventos processados | 22 | 22 |
| Eventos permitidos | 13 | 11 |
| Bloqueios pela firewall | 9 | 9 |
| Bloqueios adicionais pelo IPS | 0 | 2 |

O IDS representa a deteção de eventos suspeitos.

O IPS representa a deteção associada a decisões
adicionais de prevenção simulada.

### 10. Reprocessar os Eventos de Segurança

Manter o servidor ligado e abrir um segundo
terminal PowerShell dentro da pasta do projeto.

Executar:

```powershell
python motor_ids.py
```

Depois:

```powershell
python firewall.py
```

Regressar ao painel e atualizar os dados.

Os motores processam novamente os cenários
configurados e regeneram os resultados.

Caso os cenários permaneçam iguais, os resultados
deverão manter-se equivalentes aos originais.

### 11. Alterar os Cenários de Simulação

Os cenários encontram-se no ficheiro:

```text
dados/cenarios.json
```

As regras de deteção encontram-se no ficheiro:

```text
dados/regras.json
```

Os utilizadores podem explorar e modificar os
dados simulados para fins de aprendizagem.

Antes de realizar alterações, criar cópias de
segurança dos ficheiros originais.

Após modificar os dados, validar a sintaxe JSON:

```powershell
python -m json.tool dados/cenarios.json
python -m json.tool dados/regras.json
```

Executar novamente os motores:

```powershell
python motor_ids.py
python firewall.py
```

Aguardar a atualização do painel.

O servidor não precisa de ser reiniciado.

No entanto, os motores IDS e Firewall precisam
de ser executados novamente para gerar resultados
com base nos cenários modificados.

Após a demonstração, restaurar os ficheiros
originais e executar novamente os motores.

### 12. Alterar a Topologia de Rede

A configuração da topologia encontra-se em:

```text
dados/rede.json
```

Com o servidor ligado, criar uma cópia temporária:

```powershell
$redeBackup = Join-Path $env:TEMP ("TejoLog-rede-" + [guid]::NewGuid().ToString() + ".json")
Copy-Item .\dados\rede.json $redeBackup
```

Abrir o ficheiro:

```powershell
notepad .\dados\rede.json
```

Localizar:

```json
"nome": "LAN administrativa"
```

Alterar para:

```json
"nome": "LAN administrativa - DEMO"
```

Guardar o ficheiro e validar:

```powershell
python -m json.tool dados/rede.json
```

Regressar à secção Topologia de rede do painel
e aguardar a atualização.

Para restaurar a configuração original:

```powershell
Copy-Item $redeBackup .\dados\rede.json -Force
```

Após confirmar o restauro:

```powershell
Remove-Item $redeBackup
```

Esta alteração afeta apenas a representação
da rede simulada.

Não altera a configuração real da rede
do computador.

### 13. Resolver Problemas de Execução

| Problema | Solução |
|---|---|
| Python não encontrado | Instalar o Python e verificar o PATH |
| Comando python indisponível | Experimentar o comando py |
| CMD bloqueado pelo Windows | `python iniciar_lab.py` ou execução direta de `servidor.py`, se permitida |
| Duplo clique abre o editor | Confirmar a associação `.py` ao Python ou executar pelo terminal |
| Painel não abre | Verificar o servidor e abrir o endereço local |
| Servidor indisponível | Confirmar que o terminal permanece aberto |
| Porta 8000 ocupada | Identificar o processo que utiliza a porta |
| Integridade alterada | Restaurar a cópia original do ficheiro |
| Resultados IDS desatualizados | Executar novamente os motores |
| Configuração inválida | Validar a sintaxe dos ficheiros JSON |

Não é necessário desativar o antivírus ou as
proteções do Windows para utilizar o método
manual validado.

### 14. Encerrar o Laboratório

Para terminar a execução, regressar ao terminal
onde o servidor está em funcionamento.

Pressionar:

```text
CTRL+C
```

O servidor será encerrado.

O painel deixará de receber informação da API.

### 15. Finalidade Educativa

Este laboratório foi desenvolvido exclusivamente
para fins educativos e de demonstração.

Não realiza ataques reais, não interceta tráfego
de rede real e não substitui soluções profissionais
de cibersegurança.

A verificação de integridade SHA-256 do ficheiro
local é real. A referência fixa no código pressupõe que este permanece confiável. A validação estrutural dos dados está integrada na API, não em todos os motores.

**Validação V1.0.1:** 22 testes unitários, 16 rotas HTTP, quatro segmentos de rede sem erros, seis estados SIV, regressão dos motores e recuperação do backup original. O segundo computador confirmou o arranque direto e o painel, não a repetição integral da auditoria. Consultar [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md) e [RECUPERACAO.md](RECUPERACAO.md).

---

## Future Improvements

- Integration with professional IDS platforms
- Real log ingestion in controlled environments
- Container-based deployment
- Extended security analytics
- Additional detection rules
- Extended automated test coverage and continuous integration
- Further Windows startup compatibility and packaging
- Portable Windows edition with an integrated
  Python runtime
- Standalone application packaging
- Evaluation of software code-signing options
- Interactive scenario management
- Dashboard-based simulation controls
- Extended integrity monitoring
- Persistent integrity event history
- Security report export
- Improved project documentation
- Multilingual dashboard support
- Additional operating system compatibility
- Comprehensive source code security review

These improvements represent planned or potential
development directions and are not implemented
features of version 1.0.1.

---

## Author

**Erick_Bras**

Computer Engineering | Full Stack Development |
Cybersecurity | Data Analytics | Artificial Intelligence |
IT Infrastructure & Automation

GitHub: https://github.com/vigilante8

### Open Source Project

The project combines cybersecurity learning, software
development, AI-assisted development and practical technical
validation. Contributions, feedback and suggestions for
educational improvements are welcome through the GitHub repository.

[Follow the project on GitHub](https://github.com/vigilante8/TejoLog-Cyber-Defense-Lab).

---

## Version

**V1.0.1 — Security & Stability Update — December 2026**

| Version | Description |
|---|---|
| V1.0.0 | Original functional version (previously displayed as V1.0) |
| V1.0.1 | HTTP hardening, integrity, startup stability, tests and documentation |

See [CHANGELOG.md](CHANGELOG.md) for the changes and [SECURITY.md](SECURITY.md) for the scope and limitations.

---

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 Erick_Bras

---

**TejoLog Cyber Defense Lab**

*Cybersecurity Education · Software Development ·
Security Monitoring · Practical Learning*