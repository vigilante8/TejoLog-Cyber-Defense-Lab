# Recuperação e diagnóstico — TejoLog

O laboratório é local e educativo. Não desative o antivírus, o Smart App Control ou outras proteções do Windows. O arranque não recria automaticamente dados, logs ou a baseline.

## Diagnóstico e arranque manual

Na raiz do laboratório, execute `python --version` e `python verificar_ambiente.py`. Se `python` não funcionar, tente `py -3 --version` e `py -3 verificar_ambiente.py`. Recomenda-se Python 3.14; o novo lançador exige pelo menos 3.11. O diagnóstico devolve 0 se os requisitos essenciais estiverem presentes, mesmo com avisos de dados ou SIV; devolve 1 perante falhas essenciais. O teste HTTP é separado: `python iniciar_lab.py --teste-arranque`.

Para iniciar sem o CMD, execute `python iniciar_lab.py` ou `py -3 iniciar_lab.py`. Para não abrir o navegador automaticamente, acrescente `--sem-browser`. Abra http://127.0.0.1:8000. Termine com Ctrl+C. Se o CMD for bloqueado pelo Windows, use o método manual sem desativar proteções, desde que permitido pela política do sistema. Com Python 3.11+ instalado e a extensão `.py` associada ao interpretador, também pode abrir diretamente `servidor.py` por duplo clique, ou executar `python servidor.py` / `py -3 servidor.py` no terminal. Abra o endereço manualmente e mantenha a janela do servidor aberta. Este método foi confirmado no segundo computador Windows, mas não executa os diagnósticos, o autoteste HTTP ou a configuração exclusiva da porta do lançador. Se a execução Python também for bloqueada, consulte a notificação ou o administrador.

## Porta ocupada

No PowerShell: `Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue`. Identifique o processo com `Get-Process -Id <PID>` (substitua pelo valor OwningProcess). Termine apenas uma instância própria conhecida, na respetiva janela, com Ctrl+C. Não termine processos desconhecidos. Repita o teste de arranque.

## Dados inválidos, ausentes ou integridade em alerta

Preserve uma cópia dos ficheiros afetados fora do repositório, incluindo logs, baseline e configuração, antes de qualquer reposição. Registe o estado com `python motor_siv.py --verificar` e `$LASTEXITCODE` no PowerShell. 0 = íntegro, 1 = alterado/removido, 2 = baseline inválida/indisponível, erro de leitura ou argumento inválido. Um alerta não impede o painel de arrancar.

Compare os ficheiros com uma cópia de confiança (por exemplo, o arquivo da versão estável, depois de verificar a sua origem). Restaure apenas os ficheiros necessários. Não execute `motor_siv.py` sem argumentos nem `--demo` para investigar uma alteração: a demonstração repõe a configuração e a baseline de exemplo e escreve um relatório. Só a execute quando pretender reiniciar a demonstração, após preservar evidências. Para regenerar os logs simulados IDS e firewall, execute `python motor_ids.py` e `python firewall.py` após validar os dados de entrada e preservar os logs anteriores. Estes comandos substituem os resultados simulados.

## Recuperação de versão

Antes de restaurar código, guarde as alterações atuais fora do repositório. No ambiente de desenvolvimento, os backups das etapas ficam em `../09_Evolucao_V1.0.1/Backups`. A versão estável original foi identificada pela tag `v1.0.0`. A partir de um backup bundle verificado, teste a recuperação numa pasta separada com `git clone <caminho-do-bundle> <nova-pasta>` e `git -C <nova-pasta> log --oneline -5` (substitua os marcadores). Não use `git reset --hard` para recuperar ficheiros de trabalho. Confirme a versão, os hashes e os testes antes de substituir qualquer ficheiro. A existência de um backup não comprova por si só a recuperação.
