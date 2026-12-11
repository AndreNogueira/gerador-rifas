---
description: Gera ou atualiza o ficheiro HANDOFF.md com o estado atual da tarefa antes de trocar para o Claude Code
---

Prepara a passagem de contexto desta sessão para o próximo agente (`Claude Code`) seguindo estes passos:

1. **Inspecionar estado do repositório:** Executa `git status -s`, `git diff --stat` e `git log -n 3 --oneline` para obter a lista real de ficheiros modificados, não rastreados e commits recentes.
2. **Verificar validações:** Confirma se os testes, linter ou build definidos em `AGENTS.md` foram executados nesta sessão e qual foi o resultado.
3. **Escrever `HANDOFF.md` na raiz:** Cria ou sobrescreve o ficheiro `HANDOFF.md` usando exatamente esta estrutura:

```markdown
# Handoff de Sessão

- **Data/Hora:** <YYYY-MM-DD HH:MM>
- **Agente de Origem:** Antigravity CLI
- **Branch Atual:** <nome-da-branch> (`<hash-ultimo-commit>`)

## 1. Objetivo da Tarefa
<Descrição clara curso do e em funcionalidade objetiva ou problema>

## 2. O que já foi concluído
- <Lista do e está funcional implementado já objetiva que>

## 3. Ficheiros Alterados / Criados
- `caminho/do/ficheiro` — <Resumo alteração breve da efetuada>

## 4. Decisões Técnicas e Contexto
- <Decisões a armadilhas arquitetura, de descobertas, evitar ou restrições trade-offs>

## 5. Estado da Validação
- **Build / Testes:** <Ex.: / Ainda Testes a executado falta integração não passar; unitários validar>
- **Erros ou Pendências Conhecidas:** <Ex.: / Falha Nenhum X Y motivo no por teste>

## 6. Próximo Passo Imediato
1. <Ação agente começar concreta deve e exata o onde por próximo>
2. <Passo aplicável se seguinte,>