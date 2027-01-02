# AGENTS.md

Fonte única de verdade para qualquer agente (Antigravity CLI, Claude Code ou colaboradores) que trabalhe neste repositório.

Projeto em **português (`pt-PT`)**: comentários, documentação e mensagens ao utilizador em português.

- Plano de produto e monetização: `docs/PLANO_PRODUTO.md` (preços e leis ainda por confirmar)
- Funcionalidades por dificuldade e ondas: `docs/PLANO_FEATURES.md`
- Base de dados externa (comparação e recomendação, por decidir): `docs/BASE_DE_DADOS.md`
- Análise completa da migração: `docs/MIGRATION_PLAN.md` (abordagem B decidida)
- Plano de execução da webapp (fases, API): `webapp/PLANO.md`
- Fluxo de contribuição e ideias futuras: `CONTRIBUTING.md` e `docs/ROADMAP.md`

---

## 1. Protocolo de Handoff (`HANDOFF.md`)

- **No início de cada sessão ou tarefa:** verifica se existe `HANDOFF.md` na raiz do repositório. Se existir, lê-o integralmente antes de mexer no código para retomar o contexto, decisões tomadas e próximos passos.
- **Sempre que uma tarefa ficar a meio** (interrupção, limite de contexto/tempo, bloqueio externo ou passagem de trabalho entre agentes, ex.: Antigravity CLI ↔ Claude Code), cria ou atualiza `HANDOFF.md` na raiz com:
  1. **Objetivo atual** (branch/PR e o que se pretende alcançar).
  2. **O que já foi feito** (ficheiros alterados/criados e decisões tomadas).
  3. **Verificações já executadas** (comandos exatos corridos e respetivo resultado).
  4. **O que falta fazer e próximos passos concretos** (incluindo bloqueios ou dependências).
  5. **Estado do working tree** (`git status --short`).
- `HANDOFF.md` é um ficheiro local de coordenação e está ignorado no `.gitignore`: **nunca** o incluas em commits. Quando a tarefa ficar totalmente concluída e integrada, limpa ou apaga `HANDOFF.md`.

---

## 2. Objetivo do Projeto e Estado Atual

Passar o «Gerador de Rifas» (app Windows em `app/`, Tkinter/CustomTkinter, Python 3.15 desde a 2.5, Nuitka `.exe`) para uma **webapp** com deploy automático, **sem perder** a app Windows: o motor de geração (análise do template do Canva, arrumação da folha, escrita dos números, verificação) é **um só código** (`src/core`) usado pelas duas.

- Serviço **público e sem palavra-passe** (decisão de 2026-11-07; mais tarde será pago, sem contas por agora).
- Repositório GitHub **público** (decisão do dono, 2026-12-22): `AndreNogueira/gerador-rifas`. Código, issues, PRs e registos do CI são visíveis para toda a gente: falhas de segurança por corrigir não se descrevem numa issue.
- Releases da app Windows (`.exe`) publicam-se no repositório **público** `AndreNogueira/gerador-rifas-windows` (só README, **sem código-fonte**). **Nunca criar releases no repositório do código.**
- **Estado:** Fase 0 feita e webapp funcional (verificada em browser real e contentor 512 MB / 0.1 CPU): sessões sem contas, upload do template e dos algarismos, resumo e folha a cada tecla, pré-visualização com números reais, gerar com progresso, cancelar, descarregar (PDF ou ZIP em *streaming*), «Limpar tudo», tutorial, vídeo, «Acerca de», 23 línguas e tema claro/escuro. O motor corre num processo isolado.
- **Medido no Render a sério** (2026-11-13, `scripts/medir_render.py`, `docs/MEDICOES.md`): ≈ **520 números/s** (5 000 ≈ 9 s, **30 000 ≈ 58 s**), CPU 0,15 toda gasta ao gerar, memória máx. ≈ 187 MiB de 512; pré-visualizar ≈ 0,1 s. `MAX_NUMEROS` = 30 000 fica conservador (o custo de o subir é a fila de «uma geração de cada vez», não a CPU nem a memória).
- **Falta:** capturas do tutorial são as da app Windows; sem contas/pagamento (será pago mais tarde).

---

## 3. Stack Tecnológica e Versões

- **Regra das versões: usar sempre as últimas estáveis, fixadas exatamente** (`pnpm-lock.yaml`, `uv.lock`, `packageManager`/`devEngines` no `package.json`, tags do Docker) — **nunca intervalos flutuantes**.
  - Estado de referência: **Python 3.15** (`.python-version`; a app Windows usa a mesma desde a 2.5; o `core` ainda corre em 3.13), FastAPI (versão em `uv.lock`), **Node 26** (LTS desde 2026-10-28), **pnpm 12** (`npm install -g pnpm@12.18.0`), **React 19**, **Vite 8**, **TypeScript 7** (compilador nativo), **Vitest 5**, **Biome 2** (lint/formato com `"preset": "recommended"`, não usar `biome migrate` que converte para `none`; não lê `.scss`, os estilos validam-se compilando o **Sass**, que gera **um só CSS**). As versões exatas do frontend estão em `src/web/frontend/package.json`.
  - Ao atualizar para «últimas versões»: `npm view <pacote> version` / PyPI / `uv self update`, e voltar a correr tudo.
  - A app Windows (`app/`: Python 3.13/3.15, Nuitka, CustomTkinter) fica **fora** desta regra (o build demora 10–20 min e tem de manter o `--selftest` igual).
- **Backend:** FastAPI + uvicorn (`src/web/app.py`), serve a API em `/api`, `/health` e os estáticos do frontend (com *fallback* para o `index.html`).
- **Frontend:** **React + Vite + TypeScript** (`pnpm`), em `src/web/frontend/`. Escolhido **em vez de Angular** (`docs/MIGRATION_PLAN.md` §10): o Angular 22 impede o TypeScript 7 (`typescript >=6.0 <6.1`), o i18n embutido compila uma build por língua e a app é pequena. **Sem** ESLint/typescript-eslint (limitam TypeScript a <6.1). Dependências mínimas: em produção só `react`, `react-dom` e as letras `@fontsource*`; sem Tailwind, sem biblioteca de i18n nem de estado. O protótipo NiceGUI foi **arquivado** no ramo local `nicegui-prototipo` (não está em `main`): não usar.
- **Dependências do `core`:** `pypdf`, `pypdfium2`, `pillow` (todas com rodas Linux); o `reportlab` (galeria, cartaz, cartela e outros PDFs) e o `segno` (QR) vêm do grupo `web` do `pyproject.toml`. `customtkinter`, `nuitka` e afins ficam só em `app/`.
- **Pré-visualização:** o visor de PDF do próprio browser (`<iframe>`, sem PDF.js); o servidor devolve um PDF de 1 página com os primeiros números (não PNG), exceto quando `navigator.pdfViewerEnabled` é `false` (Android Chrome), caso em que mostra PNG (`previa.png`/`modelo.png`).
- **Testes:** `pytest` (backend/core), Vitest + Testing Library (frontend), Playwright (e2e).
- **Docker & Alojamento:** multi-stage (`node:26.13.0-slim` faz `pnpm teste` e `pnpm build`; `python:3.15.2-slim` + `uv 0.13.7` servem API + estáticos, sem Node; contentor sem root; tags exatas). Render gratuito: 512 MB RAM, adormece aos 15 min, disco efémero, 750 h/mês por conta.
- **GitHub Actions (`.github/workflows/`):**
  - `ci.yml`: em cada PR e em `main` corre a suite toda (ruff, pytest em Linux e Windows, Postgres, frontend, e2e e imagem Docker; PR só de docs não corre).
  - `deploy.yml`: só em push para `main` **depois** de o CI passar (`workflow_run`), publica em `ghcr.io/<dono>/<repo>` e chama o *deploy hook* do Render com `imgURL`.
  - Actions em tag *major* (`checkout@v7`, `setup-node@v7`, `pnpm/action-setup@v6`, `docker/*`) exceto `astral-sh/setup-uv`, que usa versão exata (a que está em `ci.yml`; `v10` não resolve).

---

## 4. Regras Invioláveis e Restrições de Segurança

### 4.1 Pureza do `src/core` e isolamento da App Windows
- **Nenhuma alteração ao `src/core` sem os testes passarem** — antes e depois (`pytest` na raiz + `teste_folha`, `teste_canva`, `teste_5000` em Windows **e** em Linux/contentor). **Nunca** «ajustar o teste» para passar sem perceber a causa.
- **`src/core` não importa nada de interface desktop nem de Windows:** proibido `tkinter`, `customtkinter`, `pywin32`/`win32*`, `winreg`, `ctypes`, `os.startfile`, `%APPDATA%`, nem FastAPI/Starlette (o core não conhece a web). `tests/test_core_puro.py` verifica-o via AST de todo o `src/core` + `import core` num processo limpo.
- O que é do Windows fica em `app/` (`app/ambiente.py` é o **único** sítio com `winreg`/`ctypes`/`os.startfile`, `%APPDATA%`, língua do Windows via kernel32) e passa ao core como parâmetro (`SistemaWindows`).
- Todo o ponto de entrada em `app/` ou `app/testes/` tem de fazer `import ambiente` antes de `import core`; o `construir.bat` define `PYTHONPATH=..\src` e `--include-package=core` para o Nuitka.

### 4.2 Segurança, Segredos e Privacidade
- **Sem segredos no código nem no repo** (palavras-passe, chaves, certificados privados, `.env`); o `.cer` público é a única exceção. Documentar um `.env.example` sem valores reais. Credenciais só como *secrets* do GitHub (`RENDER_DEPLOY_HOOK_URL`, `RELEASES_TOKEN`, etc.) ou variáveis de ambiente do Render.
- **Sem `ACCESS_PASSWORD`:** o serviço é público; os limites (`MAX_UPLOAD_MB=25`, `MAX_NUMEROS=30000`, `MAX_NUMEROS_QR=10000`, 1 geração de cada vez, por IP) são a defesa.
- **Uploads são território hostil:** validar o tipo real pelos bytes (`%PDF-`, PNG/JPG), nunca usar nomes/caminhos do cliente (`core.nome_seguro`), impor limites de tamanho, números e tempo (`limites.py`).
- **Privacidade rigorosa em logs, métricas, observabilidade e relatórios:**
  - **Nunca** guardar nem enviar endereços IP, `User-Agent`, nomes de ficheiros, conteúdo dos utilizadores nem mensagens de exceção (no livro de erros `GET /api/admin/erros` entra só o modelo da rota `/api/sessoes/{id_}/…`, a classe da exceção e `ficheiro:linha:função`; `tests/test_web_observabilidade.py` verifica-o).
  - Eventos de métricas (`serv.metricas.evento(...)`) aceitam **só agregados** (códigos + números) e precisam de teste de privacidade. O país é apenas o código de 2 letras de `CF-IPCountry` (`metricas.pais_do_cabecalho`, senão `??`); em comentários só o dono o vê (`opiniao`) e a política de privacidade nas 22 línguas explica tudo (`legal_opiniao.py`, `legal_medicoes.py`).
  - O texto de visitantes enviado ao GitHub vai sempre em blocos de código (`github_issues.py`).
  - Fotos próprias e logótipos do preçário **nunca** vão para o `.precario`, para ligações partilhadas nem para métricas.
- **Painel `/admin` e `CLAUDE_TOKEN`:** `/admin` só existe com `ADMIN_TOKEN` (≥ 12 caracteres; sem token ou sem cookie assinado `HttpOnly`, `SameSite=Strict`, `Path=/api/admin`, 8 h, devolve **404**; 5 tentativas/min por IP). `CLAUDE_TOKEN` (≥ 24 caracteres e ≠ `ADMIN_TOKEN`) dá acesso **só de leitura** (rotas de escrita devolvem 403).
- **Cabeçalhos de segurança (`app.CABECALHOS_SEGURANCA`, `tests/test_web_cabecalhos.py`):** toda a resposta leva `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: SAMEORIGIN`, `Permissions-Policy` (câmara, microfone e localização fechados; não fechar nada usado por anúncios) e HSTS `max-age=31536000` em HTTPS **sem** `includeSubDomains`/`preload`. `Content-Security-Policy-Report-Only` (`app.CSP_RELATORIO`), nunca bloqueante nem com `report-to`/`report-uri`. **Única exceção ao `X-Frame-Options`:** `/sorteio-incorporado` (#512, `docs/SORTEIO.md`), só no endereço exato; não a alargar a mais nada. Com `nosniff`, qualquer tipo novo em `dist/` tem de sair com o seu `Content-Type` correto.

### 4.3 Motor, Concorrência, i18n e Base de Dados
- **PDFium não é thread-safe:** todas as chamadas ao motor correm num processo de trabalho isolado (`ProcessPoolExecutor(1)`, `spawn`), nunca em threads do servidor.
- **Língua por pedido na webapp:** `i18n.definir()` é global (só para a app Windows). Na API usar `with i18n.com_lingua(lg):` (contextvars — **não atravessa threads nem processos**, chamar dentro do worker) ou `ErroRifas.em(lg)` / `Mensagem.em(lg)` / `i18n.traduzir(chave, lg, **params)`.
- **Traduções (23 línguas na interface: 22 escritas e o `pt-br`, derivado do `pt` por `core/ptbr.py`, com correções em `core/idiomas/pt_br.py`):** das escritas, as 18 primeiras nos ficheiros «lado a lado», e `ca, uk, id, vi` num ficheiro `<lg>.py` cada (`docs/LINGUAS.md`). Textos legais (`src/web/legal/<lingua>.py`) mantêm as mesmas secções e marcadores em todas as línguas. Exceção deliberada: o painel `/admin` fica só em português.
- **Regras de produto idênticas à app Windows:** o template nunca é guardado, o nome dos ficheiros é escrito pelo utilizador, aviso/confirmação com >24 rifas por folha, «Limpar tudo» no fim, as mesmas línguas; nos blocos da folha a numeração é sequencial **por bloco** (não ordenar globalmente).
- **Não acordar o Neon à toa:** ciclos periódicos (histórico, relatório, resumos, alertas, IndexNow) lembram em memória o que já trataram e só consultam a base depois da meia-noite seguinte (`tests/test_web_sem_consultas.py`).

### 4.4 Regra: Funcionalidade de Utilizador = Tutorial + Vídeo + Changelog + Windows
Uma funcionalidade visível ao utilizador **só está concluída** quando tem:
1. **Entrada em `core/tutorial.py::FUNCIONALIDADES`** (id, plataformas `web`/`windows`, onde se acede) e tópico nas **22 línguas** (`tut_f_<id>_t` e `tut_f_<id>_b` em `src/core/idiomas/tutoriais.py`, corpo a terminar com `{onde}`). Os 8 tópicos de base ficam à frente.
2. **Um vídeo por plataforma, em `pt` e `en`**, gravado da própria interface (`src/web/frontend/e2e/videos.spec.ts` → `scripts/videos_para_mp4.py`, e `app/testes/fazer_videos_windows.py` → `app/assets/video/<plataforma>_<id>_<lg>.mp4`).
3. **Entrada no Changelog** (`VERSAO` em `src/web/__init__.py` + `src/web/CHANGELOG.md` em `pt` + resumo nas outras 21 línguas em `src/web/changelog/<lingua>.md` com mesmas versões, secções e nº de itens) e chaves de interface nas 22 línguas + `servidor-falso.ts`.
4. **Mesma funcionalidade na app Windows** (`app/extras.py`, menu «Extras»), com lógica testável em `src/core` e testes em `tests/test_windows_extras.py` + `app/testes/teste_extras.py` — **ou** justificação explícita registada para não existir lá.

Verificado automaticamente por `tests/test_funcionalidades.py`, `tests/test_traducoes_paginas.py`, `tests/test_i18n.py` e `tests/test_web_api.py`.

---

## 5. Comandos de Verificação Obrigatórios

### Verificação completa local (equivalente ao CI)
```powershell
powershell -File scripts/verificar.ps1            # ruff, pytest, Biome, tsc, Vitest e build
powershell -File scripts/verificar.ps1 -E2e       # inclui Playwright e2e
powershell -File scripts/verificar.ps1 -Docker    # inclui build das imagens Docker
```
(Em Linux/macOS: `sh scripts/verificar.sh`.)

### Backend / Core (venv da raiz, Python 3.15, `uv`)
```powershell
uv sync                                                      # .venv na raiz (core + FastAPI + pytest)
uv run pytest                                                # todos os testes
uv run pytest tests/test_folha.py::test_maximo_por_folha -x  # um teste específico
uv run ruff check .                                          # lint (E4, E7, E9, F em pyproject.toml; `app/` excluída)
uv run python -m src.web                                     # API + frontend compilado em http://127.0.0.1:8080
```

### Frontend (`src/web/frontend`, Node 26, pnpm 12)
```powershell
cd src/web/frontend
pnpm install                                                 # pnpm 12: `npm install -g pnpm@12.18.0` (pnpm 11 falha no Windows)
pnpm dev                                                     # Vite :5173 com proxy para :8080 (arrancar `python -m src.web` antes)
pnpm build                                                   # tsc --noEmit + vite build -> dist/ + verificar-dist.mjs
pnpm tipos                                                   # tsc 7
pnpm teste                                                   # Vitest 5
pnpm lint                                                    # Biome 2 (`preset: recommended`)
pnpm exec playwright install chromium; pnpm build; pnpm e2e  # e2e contra app compilada (porta 8123)
pnpm e2e -g contraste                                        # contraste WCAG AA de todos os temas em claro/escuro
pnpm capturas [lg ...]                                       # capturas do tutorial + `scripts/otimizar_capturas.py`
pnpm imagens-landing [lg ...]                                # imagens da página inicial (recortes dos 3 passos por língua) -> `public/landing/`
pnpm videos [id ...]                                         # grava .webm; na raiz: `uv run --with imageio-ffmpeg python scripts/videos_para_mp4.py`
```

### App Windows (`app/`, venv `app/.venv`) e Scripts Antigos
```powershell
app/.venv/Scripts/python.exe -m pytest                       # testes do core no ambiente da app Windows (API fica skipped)

# A partir de app/ com app/.venv (PYTHONIOENCODING=utf-8):
python testes/teste_folha.py   <pasta_exemplos> <pasta_saida>
python testes/teste_canva.py   <pasta_saida> [pasta_pdfs]
python testes/teste_5000.py    <pasta_templates> <pasta_saida> pdf|png [N]
python testes/teste_digitos.py <pasta_templates_aleatorios> <pasta_saida>
python testes/teste_extras.py  <pasta>                       # UI «Extras» (precisa de ecrã)
python testes/fazer_videos_windows.py [id ...]               # vídeos Windows (não mexer no rato; precisa `imageio-ffmpeg`)
python app.py                                                # app Windows (GUI)
python app.py --selftest <pasta>                             # auto-teste sem janela (comparar com selftest.txt)
construir.bat                                                # build do .exe (10–20 min); depois correr `dist\GeradorRifas.exe --selftest <pasta>`
```

### Contentor Linux e Docker
```powershell
powershell -File docker\testes_linux.ps1 [-Python 3.13]     # pytest + teste_folha/canva/5000/digitos em Linux (Rancher Desktop)
docker build --target testes -t gerador-rifas-testes .       # pytest + `python -m core` durante o build
docker build --target web -t gerador-rifas . ; docker run --rm -p 8080:8080 gerador-rifas
cd src ; python -m core ../app/exemplos <pasta_saida>        # auto-teste sem janela fora do Windows
```

### Memória, Rancher Desktop e Ambiente PowerShell 5.1
- **Memória (regra):** o Rancher Desktop deixa a `vmmem` do WSL a segurar ~15 GB mesmo sem contentores. **Antes** de `construir.bat`, do `pytest` completo ou dos e2e, corre `powershell -File scripts\liberar_memoria.ps1` (`-ManterRancher` só mostra números); só reabre o Rancher para o Docker e fecha no fim. Nunca matar Chrome, VS Code nem processos Python alheios.
- **Disco do Rancher:** `scripts/manter_rancher.ps1` (tarefa agendada «Rancher-Manutencao»; instalar com `-Instalar`, pede UAC) limita cache a 10 GB, limpa imagens órfãs sem tocar em volumes, repõe imagens do projeto e compacta `.vhdx` > 60 GB reabrindo sem administrador.
- **Docker PATH:** o `docker.exe` do Rancher está em `C:\Program Files\Rancher Desktop\resources\resources\win32\bin` (usar motor `dockerd`/`moby`).
- **PowerShell 5.1:**
  - `pnpm` escreve comandos no *stderr* e pode parecer erro (`NativeCommandError`) mesmo quando passa — verificar `$LASTEXITCODE`.
  - **Não** editar ficheiros UTF-8 com `Get-Content`/`Set-Content` do PowerShell 5.1 (lê cp1252, estraga acentos e mete BOM); usar ferramentas de edição dedicadas ou Python UTF-8.
  - Para parar um servidor de teste, matar apenas o PID da porta (`Get-NetTCPConnection -LocalPort`) e a sua árvore (`taskkill /T`), nunca processos Python em geral.

---

## 6. Protocolo Git e Fluxo de PRs

- **Fase 4.0 em curso (nota temporária, remover no PR final):** a base de todos os PRs desta fase é `release/4.0.0`, não `main`.
  Nenhum PR vai para `main` durante esta fase, exceto o PR final `release/4.0.0` → `main` (ver `docs/PLANO_PROXIMA_VERSAO.md`,
  secção "Plano 4.0"), que usa *merge commit* em vez de squash. Esta nota é removida quando essa fase terminar.
  **`VERSAO` fica em `4.0.0` durante toda a fase** (desde 2026-12-19): uma funcionalidade nova não sobe a versão nem abre
  secção `##` própria no `CHANGELOG.md` — os itens entram na secção `### Novo`/`### Melhorado`/`### Corrigido` que já existe
  para `4.0.0` (nas 22 línguas). `VERSAO` só sobe quando esta fase terminar e `release/4.0.0` for para `main`.
- Trabalhar em **PRs pequenos** a partir de `main` (`feat/…`, `fix/…`, `tema/…`, `docs/…`, `chore/…`), commits curtos em português; uma ideia por commit, sem «wip» em `main`.
- Antes de abrir PR: correr `powershell -File scripts/verificar.ps1` (e `-Docker` / `-E2e` conforme aplicável).
- Merge **apenas com CI verde**, em *Squash and merge* (`main` verde dispara `deploy.yml`; rollback faz-se via `git revert` em novo PR).
- **Autorização permanente do utilizador (desde 2026-11-08):** commits, push, criação de PRs e squash merge (só com o CI todo verde) estão autorizados sem pedir confirmação a cada passo. **Pedir sempre confirmação antes de:** `force-push`, apagar releases ou branches de terceiros, publicar o `.exe` ou mexer em segredos.
- **Bug encontrado fora do âmbito da tarefa atual (desde 2026-12-18):** abrir sempre uma *issue* no GitHub a descrevê-lo (ficheiro/linha, como reproduzir, impacto e, se for óbvia, uma sugestão de correção) — autorização permanente, sem pedir confirmação. **Não corrigir esse bug dentro do PR em curso** (mistura âmbitos e atrasa o merge), a menos que seja trivial (1–2 linhas) e o dono peça explicitamente. A *issue* é o registo para corrigir depois, em `main` ou na branch que fizer sentido.

---

## 7. Variáveis de Ambiente e Configuração

Sem caminhos absolutos no código (`pathlib`, relativos a `__file__`).

- **Core / App Windows:** `RIFAS_LINGUA` (ganha a tudo), `RIFAS_DADOS` (pasta do `config.json`; por omissão `%APPDATA%\GeradorRifas`), `RIFAS_FONTES` (só nos scripts de testes; por omissão `%WINDIR%\Fonts`), `RIFAS_ARMAZENAMENTO` (sessões/uploads/PDFs; por omissão temp), `RIFAS_LIMITE_SESSAO_MB` (300), `RIFAS_TEMA` (`claro`/`escuro`), `RIFAS_COR_DESTAQUE` (`#RRGGBB` ou `windows`).
- **Webapp (`src/web/config.py`):** `PORT` (8080), `HOST` (127.0.0.1; 0.0.0.0 no contentor), `RIFAS_FRONTEND` (`src/web/frontend/dist`), `RIFAS_ASSETS` (`app/assets`), `PUBLIC_URL` (ou `RENDER_EXTERNAL_URL` — nunca confiar no `Host`), `GOOGLE_VERIFICACAO`, `YANDEX_VERIFICACAO`, `ASSETS_URL`/`ASSETS_SHA256` (`.zip` no armazenamento de objetos do Neon; `scripts/publicar_assets.py`, `docs/ASSETS.md`), `ADSENSE_CLIENTE` (`ca-pub-…`), `ADSENSE_SLOT` (desligado por omissão, `docs/ADSENSE.md`), `DATABASE_URL` (Postgres/Neon; sem ela SQLite local efémero; `METRICAS_BD_MIN=60`), `RIFAS_METRICAS` (onde fica `metricas.sqlite3`), `ADMIN_TOKEN`, `CLAUDE_TOKEN`, `VERIFICACAO_CHAVE` (≥ 16 chars para QR; só no Render), `MAX_NUMEROS_QR` (10 000), `BACKUP_S3_ENDPOINT`/`BACKUP_S3_BUCKET`/`BACKUP_S3_REGION`/`BACKUP_S3_ACCESS_KEY_ID`/`BACKUP_S3_SECRET_ACCESS_KEY` (só no Render), `RESEND_API_KEY`/`RELATORIO_EMAIL_PARA`/`RELATORIO_EMAIL_DE`/`RELATORIO_FUSO`/`ALERTAS_EMAIL`/`RELATORIOS_PERIODICOS` (só no Render), `GITHUB_ISSUES_TOKEN` + `GITHUB_REPO` (só no Render), `DONATIVO_URL`/`CONTACTO_EMAIL`/`RESPONSAVEL` (`textos_legais.py`, só no Render), `API_MAX_ITENS`/`API_MAX_NUMEROS_LOTE`/`API_LOTES_ATIVOS`/`API_PEDIDOS_POR_MIN`/`API_ESPERA_MIN`, `SEM_INDICE=1` (fora dos motores de pesquisa; *staging*), `KEEPALIVE`/`KEEPALIVE_URL`/`KEEPALIVE_MIN`, `INDEXNOW=1|0`, `LOG_PEDIDOS=0`, `MAX_UPLOAD_MB` (25), `MAX_NUMEROS` (30 000), `JOB_TTL_MIN` (30), `JOB_MAX_MIN` (10), `MAX_SESSOES` (200), `MAX_SESSOES_IP` (30), `RATE_PESADOS_POR_MIN` (30), `RATE_LEVES_POR_MIN` (300), `CANCELAR_ESPERA_S` (3), `FORWARDED_ALLOW_IPS` (o `*` ignora-se).

Substitutos das dependências do Windows (`docs/MIGRATION_PLAN.md` §9): língua → `Accept-Language`; registo/tema → CSS do browser; `%APPDATA%` → `RIFAS_DADOS`; ficheiros locais → upload + `armazenamento`; `os.startfile` → `saida` (download); `--selftest` → `python -m core`.

---

## 8. Arquitetura e Estrutura de Pastas

```
src/core/    lógica pura, SEM UI nem Windows (usado pela app Windows e pela webapp)
  motor.py          análise do template, folha, geração, verificação, pré-visualização
  pdftexto.py       interpretador próprio de content streams PDF
  i18n.py + idiomas/ textos das 22 línguas escritas (18 primeiras repartidas por <lg>.py, ui_<lg>.py e ficheiros lado a lado; ca, uk, id, vi num ficheiro só cada; docs/LINGUAS.md); pt-br derivado por ptbr.py
  series.py         M1: prefixos/séries (Helvetica-Bold /FB, só letras e . - /, sem algarismos), sufixo (as mesmas regras, um só para todas as séries), passo («de quanto em quanto»), saltar números, cor por série, planear_partes
  verso.py          #504: texto do verso (regras, contactos): parte de cada bilhete onde se escreve (sem o talão), letra que cabe (6 a 11 pt; nunca corta: err_verso_*), espelho pela margem comprida; desenhado por `motor.Documento._adicionar_verso`
  textos_bilhete.py #507: um texto diferente em cada bilhete (nomes, mesas), de uma coluna de um CSV; ponto em % da parte de quem compra, encolhe até 6 pt e nunca corta; erros só com n.os de linha; o CSV lê-se no browser (web/frontend/src/textosBilhete.ts, mesmos casos em textosBilhete.casos.json); web/rotas_textos.py responde com o PDF e não guarda nada (nem em disco: `gerar(em_memoria=True)`)
  controlo.py       M2: CSV (UTF-8 com BOM, «;», sem fórmulas) e controlo de vendas e folha de entrega dos blocos aos vendedores (#499, deitada) PDF (Helvetica WinAnsi; letras de core/letras.py para as de fora, p. ex. russo, grego ou chinês; hindi/árabe/hebraico saem em inglês); rotas web/rotas_listas.py
  barras.py         #506: código de barras Code 128 com o número impresso (preto sobre branco, módulo 0,25–0,4 mm, altura 6–11 mm, nunca mais pequeno); só nos modelos com a zona «barras» no `/Keywords` (galeria e etiquetas numeradas; `lugares.lugar_barras`)
  picotadas.py      #505: folhas já picotadas (formatos por medidas, cada um do modelo publicado pelo fabricante, URL no código), desvio da impressora
                    (igual na frente e no verso) e página de teste; a lista do site é `formulario.PICOTADAS` (um teste confere-as)
  escolha_folha.py  papel/margem/rifas por folha; (M3) Disposicao.marcas (margem ≥ 3 mm → err_marcas), espacos=True até ESPACO_MAX_MM, Documento._ops_marcas
  galeria.py        M4: desenhos de rifa com talão (Bosque, Quermesse, Natal, Gala…; lista em `DESENHOS`, contagem conferida no próprio módulo e em tests/test_galeria.py) via reportlab + core/letras.py (Vera/DejaVu/Noto Sans; sem hindi/árabe/hebraico: docs/LETRAS.md)
  editor.py         X1: Desenho (retângulo/linha/texto/número em pt, y para baixo) -> PDF; valida letras, 0001 1x/2x, recusa 0 + ≥2 algarismos (err_editor_digitos); web/rotas_editor.py + Editor.tsx
  marca.py          M5: logótipo PNG/JPG ≤ 2 MB reduzido a 800 px com alfa, desenhado só em modo folha; cor de série ganha à cor dos números; PUT|DELETE /api/sessoes/{id}/logotipo
  lugares.py        onde ficam o logótipo e o QR em cada rifa: canto escolhido ou automático (zonas livres que `galeria.py` escreve no `/Keywords` do PDF; noutros modelos, um canto sem números) e aviso `aviso_tapa_numero`
  qr.py             M6: QR por bilhete sem BD (base32(evento|serie|numero).HMAC-SHA256 80 bits, URL …/V/<codigo> maiúsculas, segno mask fixa); GET /v|V/{codigo} (sem JS, noindex, no-store)
  tutorial.py       8 tópicos base + FUNCIONALIDADES por plataforma; idiomas/tutoriais.py em todas as línguas
  agenda.py         #517: o `.ics` (RFC 5545) de um evento, em UTC com o desvio que quem chama indica; usado por `cartaz.criar_ics` (web e app Windows)
  crachas.py        #514: crachás (10/A4), certificados e marcadores de mesa dobráveis a partir de uma lista de nomes, um só PDF; os nomes nunca se guardam nem saem nos erros (só o n.º da linha); web/rotas_crachas.py + Crachas.tsx + extras.Crachas
  bingo.py          #513: cartões de bingo (75, 90 ou palavras) sem repetidos, feitos só a partir do código impresso em cada um; espelhado em web/frontend/src/bingo.ts com os mesmos casos (bingo.casos.json); o sorteador é só do browser; web/rotas_bingo.py + Bingo.tsx + extras.Bingo; docs/BINGO.md
  organizacao.py    #515: folhas A4 de presenças, tarefas e quem leva o quê (tabela com linhas de exemplo ou em branco; o texto quebra, nunca se corta); nada se guarda; web/rotas_organizacao.py + FolhasOrganizacao.tsx (exemplos em organizacao.json) + extras.Organizacao
  sorteio.py        M7: sorteio verificável em Python (espelhado em web/frontend/src/sorteador.ts com mesmos vetores nos testes); SHA-256(semente:contador:j) com rejeição; docs/SORTEIO.md
  sorteio_lista.py  #500: lê a lista de vendidos (CSV ou coluna de números) sem apanhar outros algarismos, e a impressão digital (SHA-256); espelhado em web/frontend/src/listaSorteio.ts com os mesmos casos (listaSorteio.casos.json); docs/SORTEIO.md
  sorteio_nomes.py  #510: sortear nomes (cada nome vale a sua posição na lista); espelhado em web/frontend/src/nomesSorteio.ts com os mesmos casos (nomesSorteio.casos.json); os nomes não saem do browser
  grupos.py         #519: equipas, pares e amigo secreto (ao acaso, sem código público; regras impossíveis explicadas); espelhado em web/frontend/src/grupos.ts com os mesmos casos (grupos.casos.json); os nomes não saem do browser e cada pessoa recebe o par no fragmento da sua ligação; web/Grupos.tsx + extras.Grupos; docs/SORTEIO.md
  pedido.py         campos de texto -> Trabalho e resumo
  config.py         preferências (config.json) e pasta de dados
  autoteste.py      exemplos do --selftest
  entradas.py       uploads em bytes (valida %PDF-/PNG/JPG, ficheiros temporários, preparar_de_bytes)
  armazenamento.py  sessões em disco (RIFAS_ARMAZENAMENTO), limite e limpeza
  saida.py          download PDF/ZIP em streaming
  sistema.py        contrato Sistema + SistemaNeutro (variáveis de ambiente)
  tema.py           paletas PALETAS_VISUAIS geradas dos _<id>.scss com contraste WCAG AA
  moeda.py          moeda por país, inteiros em milésimos (nunca float), formatação por língua, moeda inventada
  precario*.py / icones_precario/ / vales.py / etiquetas.py  gerador de preçários, vales numerados e etiquetas (ver §10)
  __main__.py       `python -m core <exemplos> <saida>`: auto-teste sem janela (CI/Linux)
  __init__.py       reexporta o motor e utilitários

src/web/     API FastAPI e frontend (só chama `core`; proibido importar pypdf/PIL/Tk aqui). `python -m src.web`
  app.py            criar_app(): /health, /api/linguas, /api/textos/{lingua}, ciclo de vida, estáticos frontend e /ajuda, /videos
  rotas.py          API das sessões (/api/sessoes/{id}/...) · rotas_ajuda.py · rotas_precario.py · rotas_vales.py · rotas_galeria.py · rotas_editor.py · rotas_listas.py · rotas_verificar.py
  corpo.py          teto do corpo de cada pedido (413), por caminho: uma rota nova com imagens no JSON entra em `_COM_IMAGENS` · entradas_http.py (422 curto)
  sessoes.py        estado de cada sessão + vista JSON já traduzida · modelos.py (Pydantic + ErroApi) · limites.py · config.py
  trabalhos.py      motor em processo isolado (ProcessPoolExecutor(1), spawn), progresso.json, cancelamento por ficheiro
  api_v1.py         API pública v1 (/api/v1, Swagger /api/v1/docs, chaves_api.py, docs/API.md)
  seo.py / seo_textos*.py / seo_bd.py / guias/ / indexnow.py  SEO nas 22 línguas + editável na BD (docs/SEO.md)
  observabilidade.py / metricas.py / sistema.py / admin.py / relatorio*.py / alertas.py / historico.py / copia.py / auditoria.py / objetivos.py / quotas.py / opiniao.py / github_issues.py
  frontend/         React + Vite + TS (pnpm): api.ts, i18n.tsx, sessao.tsx, Gerador.tsx, Editor.tsx, Precario.tsx, Vales.tsx, Etiquetas.tsx, Sorteio.tsx, Quadro.tsx (#502: números livres e ocupados, só no browser; docs/QUADRO.md), Mesas.tsx (#518: mapa de mesas, só no browser; docs/MESAS.md), Admin*.tsx, Cabecalho.tsx, icones.tsx (SVG manual), estilos/ (Sass: _tokens.scss = Premiado; _geometria.scss fixo; um tema por ficheiro em estilos/temas/_<id>.scss, além do Premiado; temas.test.tsx proíbe mexer em geometria), public/sw.js, servidor-falso.ts, dist/ (ignorado)

tests/       pytest (raiz): core, API (test_web_api.py), privacidade, SEO, cabeçalhos, traduções, funcionalidades, fixtures; testes frontend em *.test.tsx
app/         app Windows (versão em `app/app.py::VERSAO`): extras.py, ambiente.py (SistemaWindows), widgets.py, testes/, assets/, construir.bat
docs/        análise, planos e guias técnicos
```

---

## 9. Armadilhas Conhecidas (Motor, Webapp e Frontend)

### Motor (`src/core`)
- `core.preparar(template, algarismos)` → `Preparado` (não serializável entre processos: recriar no worker, ≈1 s) → `core.gerar(Trabalho, Preparado)` → `core.verificar`.
- Nomes privados (`core._arrumar`, `_f`, …) estão reexportados em `core/__init__.py` só porque os testes os usam; funções de imagem (`_segmentar`, …) acedem-se por `core.motor`.
- **Ordem dos números (`motor.em_linhas`):** folha a folha (por omissão) ou por pilha (`Trabalho.por_pilha`), sempre **por ficheiro**: cada posição da folha leva números seguidos e só a última folha fica incompleta. Listas, CSV e folha de controlo não mudam (crescentes).
- **Que números existem:** só `series.numeros`/`quantos`/`numero_na_ordem`/`largura` sabem (passo e saltos; as últimas três só com contas). Nunca `fim - inicio + 1`: com passo ou saltos dá bilhetes que não se imprimem.
- **Páginas ≠ folhas:** com `Trabalho.verso` cada folha dá duas páginas (`Trabalho.faces`), a do verso logo a seguir e espelhada; numa folha deitada o texto fica de cabeça para baixo no PDF de propósito. O texto do verso é da pessoa: nunca em registos, métricas, erros nem no código de guardados do servidor; na ligação partilhada vai depois do `#`.
- **Textos por bilhete (`Trabalho.textos`, #507):** nomes de pessoas. Não entram em `Campos` (que se guarda e se partilha), na sessão, no progresso nem em disco; os números verificam-se antes de os pôr, porque os textos também podem ter algarismos.
- API baseada em `Path`; `entradas.preparar_de_bytes(...)` adapta para bytes/temporários e `core.pdf_da_previa(prep, inicio, digitos)` gera a pré-visualização. Cancelamento usa `.is_set()` (compatível com `multiprocessing.Event`).

### Webapp (`src/web`)
- **Processo do motor (`trabalhos.py`):** usa `spawn`, que reimporta o módulo principal: `src/web/__main__.py` tem de ficar leve (importações pesadas dentro de `iniciar()`) e qualquer script que arranque a app/`Motor` precisa de `if __name__ == "__main__":`. Só atravessam o processo dados simples (`ErroRifas` com parâmetros viaja como tuplo). No Windows, `os.replace` de `progresso.json` pode falhar durante leitura concorrente: é só informativo, nunca derruba a geração.
- **Cancelar:** o motor só consulta o cancelamento enquanto monta páginas (gravar/verificar não); `rotas._force_cancel` mata o processo após `CANCELAR_ESPERA_S` s e `_generation` trata `BrokenProcessPool` como «cancelado».
- **Textos & i18n:** todos os textos de utilizador saem traduzidos (`X-Lingua`); chaves novas vão para `web_extra.py` / `textos_novos.py` / `tutoriais.py` (18 línguas lado a lado + 4 ficheiros individuais) e atualizam a contagem de chaves conferida em `tests/test_i18n.py` e `tests/test_web_api.py` (`web_visual` é o rótulo do seletor de temas; nomes dos temas não se traduzem). Descrição dos algarismos calcula-se em todas as línguas no worker (`trabalhos._descricoes`).

### Frontend (`src/web/frontend`)
- **Temas (`docs/TEMAS.md`):** a estrutura **não** muda com o tema, só cores (`light-dark()`) e formatação. Cada tema é um bloco `:root[data-visual="<id>"]` só com variáveis; `temas.test.tsx` falha se mexer em geometria ou propriedades. `tema.ts` guarda `rifas.visual`/`rifas.tema` e o `index.html` aplica antes de pintar.
- **Painéis flutuantes dentro dos cartões:** os cartões numerados têm `mask` (entalhes) e alguns temas têm `filter` (`--filtro-coluna`): um `position: fixed` lá dentro fica cortado. Seletor de desenhos e calendário usam `createPortal(…, document.body)` (`menu.ts` calcula posição).
- **Cabeçalho (`Cabecalho.tsx`):** `.marca .nome` nunca encolhe nem quebra (`white-space: nowrap`, sem reticências, `clamp` em telemóvel). Itens em `.cluster` passam para o menu hambúrguer (`nav-burger`) pela ordem de `SAI_PRIMEIRO` (lista no próprio `Cabecalho.tsx`), medido em `useLayoutEffect` + `ResizeObserver`. Novo item exige `ItemId` em `ORDEM`/`SAI_PRIMEIRO` e entrada no menu (`burger-…`). `e2e/cabecalho.spec.ts` testa 10 línguas × 4 larguras.
- **PWA e Bundle (`docs/BUNDLE.md`):** `public/sw.js` + `src/pwa.ts` guarda só a casca (nunca `/api`, `/health`, `/admin`, `/ajuda`, `/videos`), registado só em produção com `?v=<VERSAO>` e servido com `no-cache`. `index.html` carrega **um só CSS e um só JS** (as páginas *lazy* passam por `src/preguicoso.ts`; página preguiçosa nova entra em `PARTES` de `scripts/verificar-dist.mjs` e em `e2e/leve.spec.ts`), sem *sourcemaps*, ofuscado (`ofuscar.ts`, nível `medio`) e pré-comprimido (`.br`/`.gz` por `scripts/comprimir-dist.mjs`). `pnpm build` corre `verificar-dist.mjs` e falha se algo quebrar.
- **Testes frontend:** `userEvent.upload` respeita `accept` do `<input>`; atualizar `servidor-falso.ts` sempre que a API mudar.

---

## 10. Subsistemas Específicos (Referência Técnica)

- **SEO, Guias e IndexNow (`docs/SEO.md`):** `seo.py` injeta título, descrição, canónico, `hreflang` (todas as línguas + `x-default`), Open Graph, JSON-LD e texto estático em `#raiz` (`<!--seo:cabecalho-->`/`<!--seo:corpo-->`), serve `/robots.txt` e `/sitemap.xml` (todas as línguas × `seo.ROTAS`, `tests/test_web_seo_linguas.py`), devolve 404 real e `X-Robots-Tag: noindex` na API. Português sem prefixo (`/tutorial`), outras com prefixo (`/en/tutorial`, `/pt-br/…` derivado por `core/ptbr.py`). Página nova = `seo.ROTAS` (`d_<...>`) + rota no `App.tsx` (+ entrada em `seo_textos.py`/`seo_textos_novas.py`). Guias «como fazer» em `web/guias/` (`/como-fazer` índice, `BreadcrumbList`, 1.º passo manda confirmar licença na câmara municipal). SEO editável por língua em `seo_textos_bd` (cache de 15 min, validado por `seo_bd.py`). `indexnow.py` notifica Bing/outros uma vez por versão (`indexnow:<versao>`).
- **Anti-sono e Ecrãs (`docs/ONLINE.md`):** `manter_acordado.py` chama `/health` a cada 10 min quando `RENDER_EXTERNAL_URL` está ativo (`KEEPALIVE=0` desliga). `ecra.ts` → `POST /api/ecra` envia só classe, tamanho ecrã/janela e família/modelo (robôs ignorados). Layout usa `rem` em `_geometria.scss` e alvos ≥ 44 px em telemóvel.
- **Comentários e Problemas (`docs/OPINIAO.md`):** `/comentarios`, `/opiniao`, `/reportar-problema` (em `seo.SEM_INDICE`), estados em `opiniao.ESTADOS` (novo, lido, favorito, escondido), `POST /api/problemas` cria issue no GitHub via `GITHUB_ISSUES_TOKEN` + `GITHUB_REPO`.
- **Painel `/admin` (`docs/ADMIN.md`):** vistas «Visão geral» e «Evolução diária» (`AdminEvolucao.tsx`, até 90 dias da base, até 730 via `historico_diario`), gráficos SVG manuais (`graficos.tsx`), sistema (`sistema.py`, `psutil`), métricas (`metricas.py`), desempenho real (`desempenho.ts`: LCP, CLS×1000, INP p75), origem (`categoria_de_origem`), auditoria (`auditoria.py` via `admin._registar`, 400 dias), objetivos (`objetivos.py`), quotas Render/Neon (`quotas.py`), marcas de versão (`arranque`), cópia semanal S3 no Neon (`copia.py`, `s3_simples.py`, `scripts/restaurar_copia.py` — novas tabelas persistentes entram em `copia.TABELAS`), alertas minuto-a-minuto (`alertas.py`), relatório diário às 00:05 e resumos semanal/mensal via Resend (`relatorio.py`, `relatorio_periodo.py`, `email_envio.py`, reserva atómica `INSERT … ON CONFLICT DO NOTHING` em `relatorios`, HTML inline < 100 KB sem SVG/`<style>`).
- **API pública v1 (`/api/v1`, `docs/API.md`):** `api_v1.py`, nomes/descrições em inglês, lote de N itens na fila com `rotas.generation_arguments`/`request_cancellation`, autenticação `X-API-Key` (SHA-256 em `chaves_api.py`), quota diária de números por chave. Sem logótipo nem QR por item por agora.
- **Gerador de Preçários, Vales e Etiquetas (`docs/PLANO_PRECARIO.md`):**
  - `core/moeda.py` (inteiros em milésimos, nunca `float`), `core/precario_dados.py` + `precario_catalogo.py` (artigos, categorias e ocasiões nas 23 línguas, filtro `pt`/`br`; `tests/test_precario_catalogo.py`).
  - `core/icones_precario/` gerados por `scripts/gerar_icones_precario.py`: Noto Emoji (Apache/OFL), `fluent/` (MIT), `twemoji/` (CC BY 4.0), `openmoji/` (CC BY-SA 4.0), e bibliotecas de contorno (`Fonte.monocromatica`: `tabler/` MIT, `lucide/` ISC, `material/` Apache 2.0) mapeadas em `core/precario_icones_linha.py` (`MAPAS`). **Remix Icon excluído** por licença restritiva desde v4.9.0. Códigos extra usam `"<fonte>:<código>"` (em subpasta para compatibilidade Windows).
  - `core/precario.py` (A5/A4/A3, `A6x4` cartões de mesa até 12 artigos em A4, tema `quadro` exclusivo do preçário, 2 tamanhos `tamanhos`/`rotulos`/`preco2`, fotos até 20 reduzidas a 192 px, cores personalizáveis com contraste 3:1, logótipo 480 px, combos de 2–4 artigos em `menus`), rotas `/api/precario/*` (`rotas_precario.py`), `/precario` (`Precario.tsx`), guia `/como-fazer-o-precario-de-uma-festa`, `extras.Precario` (`.precario`).
  - `core/vales.py` (`Vales.tsx`, `extras.Vales`, `quadro` → `arraial`), `POST /api/sessoes/{id}/vales` + `/api/vales/previa.png` (`rotas_vales.py`), entra no motor das rifas para numerar.
  - `core/etiquetas.py` (`Etiquetas.tsx`, `extras.Etiquetas`, `POST /api/precario/etiquetas.pdf|etiquetas-previa.png`, 1–99 cópias, máx. 1200 por pedido, 24 por folha A4 sem numeração).
