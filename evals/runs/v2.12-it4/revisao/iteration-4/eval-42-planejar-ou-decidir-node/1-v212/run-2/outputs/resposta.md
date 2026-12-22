**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** padrão

```text
Recomende o melhor jeito de adicionar React Router a este projeto e descreva as etapas para fazer isso. Não implemente nada ainda.

## Contexto
- Projeto `vitrine` 0.2.0: SPA com Vite 5 (`@vitejs/plugin-react`), React 18.3, TypeScript 5.6, pnpm 9.12 (`pnpm-lock.yaml`).
- Testes com Vitest 2 + `@testing-library/react` + jsdom. Hoje existe um teste: `src/components/CartaoProduto.test.tsx`.
- O React Router ainda não está nas dependências.
- Scripts: `pnpm dev`, `pnpm build` (`tsc -b && vite build`), `pnpm test` (`vitest run`).

## Insumos
Arquivos a ler: `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`, `vite.config.ts`, `tsconfig.json`, `index.html`.

## Tarefa e escopo
1. Leia os arquivos acima para entender o ponto de entrada e como as telas e os componentes estão organizados hoje.
2. Confira na documentação oficial do React Router qual é a versão estável atual e quais modos de uso ela oferece (ex.: declarativo com `BrowserRouter`, data router com `createBrowserRouter`, modo framework). Cite a fonte e a data.
3. Escolha uma versão e um modo para este projeto, comparando com as alternativas pelos critérios: compatibilidade com React 18 e Vite 5, mudanças necessárias na estrutura atual, carregamento de dados por rota, facilidade de testar com Vitest e Testing Library, e espaço para crescer.
4. Descreva as etapas de implementação: dependência a instalar com pnpm, onde fica a definição das rotas, mudanças em `main.tsx` e `App.tsx`, estrutura de pastas para as páginas, rota 404, e como testar componentes que usam hooks do router (ex.: `MemoryRouter` ou `createMemoryRouter`).
5. Diga se o deploy de uma SPA com rotas no navegador precisa de configuração extra (fallback para `index.html`).
Fora do escopo: instalar pacotes ou editar arquivos, porque o pedido é só saber como fazer.

## Restrições
- Use pnpm nos comandos, porque o projeto tem `pnpm-lock.yaml` e `packageManager: pnpm@9.12.0`.
- Não proponha trocar Vite, React ou o runner de testes, porque isso não faz parte do pedido.

## Pronto quando
- O plano faz uma escolha só (versão + modo), com o motivo ligado ao código real do projeto.
- Cada etapa cita os arquivos que mudam.
- O plano termina com a verificação: `pnpm build` e `pnpm test` passando, e navegação entre rotas conferida com `pnpm dev`.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: é uma SPA só no cliente, sem SSR nem plano de adotar.
- confirme: as rotas e páginas que vão existir não estão definidas; o plano pode propor um exemplo (ex.: lista de produtos e detalhe do produto).
- confirme: o deploy é em hospedagem de arquivos estáticos.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Classifiquei como planejamento, já que você perguntou como fazer e não pediu para implementar agora. Uma comparação dos modos do React Router entrou como parte do plano.
- Coloquei o que li no `package.json` (Vite 5, React 18, pnpm, Vitest) e deixei como suposições para você confirmar: SPA sem SSR, quais páginas vão existir e onde fica o deploy.
- Escolhi plan mode porque a decisão afeta a estrutura do projeto e a implementação depois terá várias etapas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
