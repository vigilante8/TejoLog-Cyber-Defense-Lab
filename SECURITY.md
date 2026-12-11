# Security Policy / Política de Segurança

## Supported versions / Versões

| Version | Status |
|---|---|
| 1.0.1 | Current educational release / versão educativa atual |
| 1.0.0 | Historical reference / referência histórica |

This is a learning project maintained on a best-effort basis, not a commercial support commitment. No security response SLA is promised.

## Scope and safe use

- Local educational laboratory; HTTP binds to `127.0.0.1:8000`. Do not expose it to external networks or the Internet.
- IDS, IPS and firewall decisions use synthetic events; no real traffic capture, attacks or network enforcement are performed.
- SHA-256 verification is real but limited to the demonstration file. The reference in the trusted code must remain trustworthy.
- Use only authorized, isolated test data. Never include real credentials, personal information or production logs in the repository.
- Keep Python and the operating system updated. Do not disable security protections or bypass organizational policies to run the project.

## Implemented safeguards (1.0.1)

- Explicit HTTP routes, Host validation, security response headers and a 10-second socket inactivity timeout.
- Structural JSON/JSONL validation for API data, with controlled error responses.
- Fixed reference hash, explicit integrity states and nonzero exit codes on integrity failures.
- Atomic per-file writes and startup diagnostics with a local HTTP self-test.

## Known limitations

- Host validation and HTTP headers reduce specific risks but are not a complete security boundary. The inactivity timeout does not prevent all denial-of-service conditions.
- The API has no production authentication or TLS. It is designed only for loopback use.
- The integrity reference does not protect against modification of the trusted code, interpreter or execution environment. The baseline timestamp is format-validated, not independently authenticated.
- Standalone IDS and firewall engines still read input JSON directly; structural validation is implemented at the API boundary.
- Atomic writes apply to individual files, not a transaction spanning multiple files or a guarantee against power loss.
- Windows may block the CMD script. Use an approved Python startup method documented in the README; direct server startup skips the launcher's extra checks.
- Educational testing is not a security certification or assurance that all vulnerabilities have been identified.

## Reporting a vulnerability

If GitHub's private vulnerability reporting is enabled for this repository, use the Security tab and the private report option. Otherwise, request a private contact channel from the maintainer via the repository's Issues page without disclosing sensitive details. Do not publish secrets, personal data or exploit details in public issues. Include the affected version, environment, observed behavior, impact and safe reproduction details in the private report. Reports are reviewed on a best-effort basis.

## Português

O TejoLog destina-se exclusivamente à aprendizagem em ambiente local. Não substitui soluções profissionais. A validação do Host, os cabeçalhos HTTP, o timeout, a validação estrutural na API, a referência SHA-256 fixa e as escritas atómicas reduzem riscos específicos, mas não constituem uma garantia absoluta de segurança. A referência pressupõe código confiável; os motores autónomos ainda leem JSON diretamente. Não expor o servidor à rede externa nem desativar proteções do Windows. Reportar problemas por via privada quando disponível; caso contrário, solicitar um contacto privado sem publicar detalhes sensíveis. Não existe compromisso de prazo de resposta.

See [README.md](README.md), [CHANGELOG.md](CHANGELOG.md) and [RECUPERACAO.md](RECUPERACAO.md).
