# Changelog / Histórico de versões

Notable changes are recorded here. / Registo das principais alterações.

## [1.0.1] — 2026-12-11 — Security & Stability Update

### Added / Adicionado

- HTTP Host validation (including rejection of missing and duplicate Host headers), CSP, clickjacking protection, referrer policy and inactivity timeout.
- Structural JSON/JSONL validation for API data and controlled errors.
- Fixed SHA-256 reference for the demonstration file, explicit integrity failure states and exit codes.
- Atomic per-file writes, Python launcher with HTTP self-test, startup tests and environment diagnostics.
- Automated tests for integrity, JSON validation and startup; recovery guide and security policy.

### Changed / Alterado

- Windows CMD checks a working Python 3.11+ interpreter and attempts `py -3` when needed.
- Dashboard displays integrity failure states; network validation returns a nonzero exit code for detected errors.
- README documents three startup methods, including direct `servidor.py` execution, and clarifies demo reset versus verification.
- Version identifiers updated in the dashboard, API and engine banners.

### Validation / Validação

- 22 automated tests passed on Windows; the suite was also exercised on an isolated Linux copy.
- 16 HTTP route checks, 4 network segments without errors, 6 live SIV states and original backup recovery verified.
- Original simulation results preserved: 22 events, 5 standalone IDS alerts, 9 firewall blocks and 2 additional IPS blocks.
- Second Windows computer: CMD blocked; direct Python server execution and 10-second dashboard refresh confirmed by the author. Full test suite not repeated on that computer.

### Known limitations / Limitações

- Local educational use only. No real network enforcement or production security certification.
- API structural validation does not cover every standalone engine input. The fixed integrity reference assumes trusted code. Atomic writes are per file.
- Windows CMD may be blocked; use an approved manual method without disabling security protections.

## [1.0.0] — 2026-12 — Initial functional version

- Simulated IDS, firewall and IPS, SHA-256 demonstration file verification, local HTTP API and interactive dashboard.
- Synthetic demonstration scenarios, network topology and initial installation guide.
- Previously displayed as V1.0; retained as the original stable reference.
