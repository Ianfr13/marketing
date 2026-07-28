---
description: Inicializa o workspace .offer/ (briefing, rascunhos, aprovadas) e carrega a orientação do plugin. Rodar 1x antes de começar uma oferta.
---

Bootstrap do plugin **offer-copy** para esta oferta. Objetivo: preparar o
workspace `.offer/` e carregar a orientação — **sem** começar o research ainda.

## Passos

1. **Criar a pasta desta oferta** (uma por oferta — várias convivem em `.offer/`).
   Sem nome ainda? Usa o slug provisório `nova-oferta`. Idempotente:
   ```bash
   OFERTA="${OFERTA:-nova-oferta}"   # slug da oferta; renomeia depois que o nome fechar
   mkdir -p ".offer/$OFERTA/briefing" ".offer/$OFERTA/rascunhos" ".offer/$OFERTA/aprovadas"
   ```
   Quando o nome da oferta for decidido (no research), **renomeia a pasta**:
   ```bash
   mv .offer/nova-oferta ".offer/<slug-do-nome-real>"
   ```
   Daí em diante, todo path `.offer/briefing/…` dos docs é **relativo a
   `.offer/<oferta>/`** (a pasta da oferta ativa).

2. **Instalar a orientação** em `.offer/README.md` (fonte da verdade de onde fica
   cada coisa). Copiar do plugin:
   ```bash
   cp "${CLAUDE_PLUGIN_ROOT}/references/offer-workspace-readme.md" .offer/README.md
   ```
   Se o `cp` falhar (path do plugin não resolvido), escrever `.offer/README.md`
   com o conteúdo de `${CLAUDE_PLUGIN_ROOT}/references/offer-workspace-readme.md`.

3. **Ignorar no git** (se houver `.gitignore` e a oferta for privada): perguntar
   ao usuário se quer adicionar `.offer/` ao `.gitignore`. Só adicionar se ele
   confirmar — não decidir sozinho.

4. **Carregar a orientação em contexto**: ler `.offer/README.md`,
   `${CLAUDE_PLUGIN_ROOT}/README.md`, `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md` (gate) e
   `${CLAUDE_PLUGIN_ROOT}/references/human-pass.md`. Internalizar (a) as regras (nada de peça sem oferta
   fechada; tudo dentro de `.offer/`; verdade com fonte; framing de vitalidade;
   palavras banidas) e (b) o **inventário de referências** de `.offer/README.md`
   ("abra este arquivo quando X").
   **Não** ler os playbooks de detalhe agora (VoC, oferta-scrap, persona-ângulo,
   templates, biblioteca) — eles abrem sob demanda no passo certo, pelo inventário.
   Assim o plugin nunca sai grepando o repo atrás de arquivo.

5. **Reportar** a estrutura criada (árvore de `.offer/`) e o mapa "onde fica cada
   coisa" em 3 linhas. Terminar com o próximo passo:
   > Workspace pronto. Próximo passo: `/offer-copy:offer-research` para montar a oferta.

## Regras deste comando

- **Idempotente:** se a pasta da oferta já existe, não apaga nem sobrescreve docs
  do usuário. Só recria pastas faltantes e atualiza `.offer/README.md`.
- **Uma pasta por oferta.** Não misturar duas ofertas na mesma pasta. Nome fechou
  → `mv .offer/nova-oferta .offer/<nome-real>` (não recria do zero, preserva o que
  já foi escrito).
- **Não** começa o research, **não** cria brief, **não** escreve peça. Só prepara
  o terreno e orienta.
- **Não** inventa conteúdo de oferta aqui.
- **Nunca grepar o repo** atrás de arquivo do plugin. Use o inventário de
  `.offer/README.md` (qual abrir quando) e os context-mode sources `offer-copy-*`.
