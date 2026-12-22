**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** padrão

```text
Recomende o melhor jeito de adicionar o React Router ao projeto `vitrine` e descreva as etapas para fazer isso. Não implemente; só o plano.

## Contexto
- Vite 5 + React 18.3 + TypeScript 5.6, com pnpm 9.12 (`pnpm-lock.yaml`). Testes com Vitest 2 + Testing Library + jsdom.
- Ainda não há roteamento: `src/main.tsx` renderiza `<App />` direto com `createRoot`, e `src/App.tsx` só renderiza `<CartaoProduto nome="Caneca" preco={39.9} />`.
- O único componente é `src/components/CartaoProduto.tsx`, que tem teste em `CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Confira na documentação oficial do React Router qual é a versão atual, se ela é compatível com React 18.3 e Vite 5 e qual pacote instalar.
2. Compare os modos de uso que a biblioteca oferece hoje (por exemplo, roteador declarativo com componentes, roteador de dados com objeto de rotas, modo framework) para um projeto deste tamanho, e escolha um.
3. Proponha a estrutura de pastas e arquivos para as rotas e páginas, e diga como `main.tsx` e `App.tsx` mudam.
4. Explique como testar componentes que usam o roteador com o Vitest e a Testing Library que o projeto já usa.
5. Diga o que muda no build e no deploy por causa das rotas no cliente (fallback de SPA, `base` do Vite).
Fora do escopo: instalar pacotes ou editar arquivos, porque o pedido só pergunta como fazer.

## Restrições
- Use o pnpm em todos os comandos sugeridos, porque o projeto tem `pnpm-lock.yaml`.
- Cite a fonte e a data da documentação de cada afirmação sobre versão ou API.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: as páginas ainda não estão definidas; use como exemplo uma lista de produtos e um detalhe de produto (`/produtos/:id`).
- confirme: o app continua sendo uma SPA no Vite, sem SSR nem migração para framework.
- confirme: o lugar onde o app vai ser hospedado é desconhecido, e isso pode afetar o tipo de roteador.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 3).
3. Etapas, com os comandos e arquivos de cada uma, e esforço estimado.
4. Riscos e como evitá-los.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Acrescentei o que vi no projeto: Vite 5, React 18, pnpm, Vitest e nenhuma rota ainda.
- Transformei "qual o melhor jeito" numa comparação entre os modos do React Router que termina numa escolha. O plano também cobre testes e deploy.
- Marquei como suposição a confirmar quais páginas o app vai ter e onde vai ser hospedado.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
