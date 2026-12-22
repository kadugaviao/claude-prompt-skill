**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Recomende o melhor jeito de adicionar o React Router ao projeto `vitrine` e descreva as etapas para fazer isso. Não implemente nada ainda.

## Contexto
- SPA com Vite 5 (`vite.config.ts`), React 18.3, TypeScript 5.6 e pnpm 9.12 (`pnpm-lock.yaml`).
- Hoje não há roteamento: `src/App.tsx` só renderiza `<CartaoProduto nome="Caneca" preco={39.9} />`.
- Testes com Vitest 2 + Testing Library + jsdom (`src/components/CartaoProduto.test.tsx`).
- Scripts: `pnpm dev`, `pnpm build` (`tsc -b && vite build`), `pnpm test` (`vitest run`).

## Insumos
Arquivos a ler: `src/main.tsx`, `src/App.tsx`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Confira na documentação oficial do React Router qual é a versão estável atual e se ela é compatível com React 18.3 e Vite 5.
2. Compare os modos de uso para este projeto: declarativo (`<BrowserRouter>`/`<Routes>`), data router (`createBrowserRouter` + `RouterProvider`) e framework mode (plugin do Vite). Avalie pelo tamanho atual do projeto, pelo esforço de adoção, pelo impacto em `main.tsx` e nos testes e pelo quanto cada um facilita crescer depois.
3. Escolha um e descreva as etapas: dependência a instalar, onde ficam as rotas, a estrutura de pastas para páginas, a rota inicial com o `CartaoProduto` atual, a página 404, como testar componentes com rotas e o fallback de rotas no deploy.
Fora do escopo: instalar pacotes e alterar arquivos, porque o pedido é só saber como fazer.

## Pronto quando
- A recomendação cita a versão do React Router conferida na documentação, com link.
- As etapas apontam os arquivos reais do projeto que mudam e terminam com a verificação por `pnpm build` e `pnpm test`.

## Autonomia
Suposições: confirme: o app vai continuar como SPA no cliente, sem SSR; confirme: ainda não existem páginas definidas além da atual. Diga se alguma estiver errada. Também cabe uma comparação de opções (Pesquisar ou comparar); por isso o passo 2 pede critérios e fontes.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Acrescentei fatos do projeto que li: Vite 5, React 18, pnpm, Vitest, e o `App.tsx` ainda sem rotas.
- Transformei "qual o melhor jeito" em uma comparação entre três opções com critérios definidos, que termina numa escolha só.
- Deixei explícito que é só planejamento, sem instalar nem alterar arquivos.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
