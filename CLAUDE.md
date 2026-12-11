@AGENTS.md

# CLAUDE.md

Este ficheiro fornece as diretivas específicas do **Claude Code** (`claude.ai/code`) neste repositório. Todas as regras transversais do projeto (stack, arquitetura, comandos de verificação, protocolo Git, restrições de segurança e protocolo de `HANDOFF.md`) são importadas acima a partir de `@AGENTS.md`.

## Diretivas exclusivas do Claude Code

- **Docker / Rancher Desktop no `PATH`:** o `docker.exe` do Rancher Desktop não está no `PATH` por omissão do Claude Code. Usa `powershell -File docker\testes_linux.ps1` (que aponta para `C:\Program Files\Rancher Desktop\resources\resources\win32\bin`) quando precisares do Docker.
- **Configuração local do Claude Code:** os plugins e permissões locais residem em `.claude/settings.json` e `.claude/settings.local.json` (este último mantido fora do controlo de versões via `.gitignore`).
