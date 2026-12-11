---
trigger: always_on
---

# Regras do Projeto — Gerador de Rifas

Antes de iniciar qualquer análise, edição ou execução de comandos neste repositório:

1. **Ler e seguir `AGENTS.md` na raiz:** `AGENTS.md` é a fonte única de verdade do projeto (protocolo de handoff, stack e versões fixas, regras invioláveis, restrições de segurança e privacidade, comandos de verificação obrigatórios, protocolo Git/PR e armadilhas conhecidas). Se o ficheiro ultrapassar o limite de injeção automática, garante a leitura das secções relevantes (ou do ficheiro completo) com `read_file` antes de alterar qualquer subsistema.
2. **Verificar `HANDOFF.md` no início de cada sessão:** Verifica se existe `HANDOFF.md` na raiz do repositório. Se existir, lê-o primeiro para retomar o objetivo atual, decisões tomadas, verificações já corridas e próximos passos.
3. **Atualizar `HANDOFF.md` se a tarefa ficar a meio:** Sempre que uma tarefa não fique concluída na mesma sessão (interrupção, limite de contexto/tempo, bloqueio externo ou passagem de turno entre agentes), cria ou atualiza `HANDOFF.md` na raiz seguindo o formato definido em `AGENTS.md`. Nunca faças commit de `HANDOFF.md`.
4. **Idioma e verificação obrigatória:** Comunica, comenta e documenta em português (`pt-PT`). Antes de concluir alterações ao código ou abrir PR, executa os comandos de verificação aplicáveis definidos em `AGENTS.md` (nomeadamente `powershell -File scripts/verificar.ps1` ou os comandos específicos de `uv run pytest`, `uv run ruff check .` e `pnpm lint` / `pnpm tipos` / `pnpm teste` / `pnpm build`).
