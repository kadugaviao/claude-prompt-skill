**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Recomende o melhor jeito de adicionar React Router ao projeto `vitrine` e descreva as etapas para fazer isso. Não implemente nada.

## Contexto
- SPA com Vite 5 (`vite.config.ts`, `index.html`), React 18.3, TypeScript 5.6 e pnpm 9.12 (`pnpm-lock.yaml`).
- Hoje não há nenhuma biblioteca de rotas em `package.json`.
- Código atual: `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`.
- Testes com Vitest 2 + @testing-library/react + jsdom (`src/components/CartaoProduto.test.tsx`). Scripts: `dev`, `build` (`tsc -b && vite build`) e `test` (`vitest run`).

## Insumos
Arquivos a ler: `src/main.tsx`, `src/App.tsx`, `vite.config.ts`, `tsconfig.json`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Leia os arquivos acima para entender como o app é montado hoje e se a navegação já é simulada de algum jeito (estado, condicionais).
2. Compare os modos de uso do React Router que servem a este projeto, considerando a versão atual da biblioteca e se ela é compatível com React 18.3. Por exemplo: o router declarativo com `<BrowserRouter>`, o router de dados com `createBrowserRouter`/`RouterProvider` ou o modo framework. Consulte a documentação oficial e cite a versão e a data.
3. Escolha uma opção e justifique pelo tamanho e pela stack do projeto.
4. Descreva as etapas: instalação com pnpm, onde o router entra (`main.tsx`/`App.tsx`), como organizar as rotas e páginas, a rota 404, o fallback do servidor de dev/deploy para rotas de SPA e como testar componentes que usam rotas no Vitest.
Fora do escopo: editar arquivos e instalar pacotes, porque o pedido só pergunta como fazer.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: o pedido também envolve comparar opções (Pesquisar ou comparar), por isso a comparação dos modos entra no item 2 da resposta.
- confirme: o app continua SPA, sem SSR nem migração para o modo framework, a menos que a análise mostre um motivo forte.
- confirme: as rotas e páginas desejadas não foram informadas. Proponha um conjunto mínimo a partir do que existe (ex.: listagem e detalhe de produto) e marque-o como exemplo.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado, cada uma com os arquivos afetados.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Classifiquei como planejamento, porque você só perguntou como fazer, e por isso o prompt não implementa nada. A comparação entre os modos do React Router entrou como parte da resposta.
- Acrescentei o que li no projeto: Vite 5, React 18.3, TypeScript, pnpm, Vitest e os scripts. A terceira leitura (ver `main.tsx`, `App.tsx` e `vite.config.ts`) foi bloqueada, então esses arquivos ficaram em "Arquivos a ler" para quem executar.
- Deixei para você confirmar as rotas desejadas e que o app continua SPA.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
