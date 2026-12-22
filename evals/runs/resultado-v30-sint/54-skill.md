# 54-skill

- pedido: `is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card`
- exit: 0 · custo_usd: 0.0948

## Entrada

```
is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card

Escopo: só análise. Não mude arquivos nem instale dependências.
confirme: comparar no contexto deste projeto (React 18 + Vite 5 + Vitest, pnpm), não em termos gerais.
confirme: não há requisito conhecido de SEO, SSR, rotas ou backend. Se algum existir, ele muda a resposta.
Resposta: recomendação (vale/não vale) e o porquê em poucas linhas, mais uma comparação curta dos pontos que pesam aqui.
```

## Resultado

### Resposta final

**Recommendation: not worth it right now.** The app is one static component (`CartaoProduto` rendered from `App.tsx`) with no routing, no data fetching and no backend. Next.js's real advantages are SSR/SSG, file-based routing, server components and API routes, and this app uses none of them. Migrating now means more setup and more dependencies for no gain. I haven't changed anything in the repo.

**What matters for this project:**

| Point | Vite 5 (now) | Next.js |
|---|---|---|
| Setup | `vite.config.ts` is 8 lines, `index.html` + `main.tsx` | Replace with `app/` or `pages/`, `next.config`, new scripts. `main.tsx` and `index.html` go away |
| React 18 | Works as is | The App Router is built for React 19. Staying on React 18 means using the Pages Router, which is the older approach |
| Tests (Vitest + jsdom) | Already configured inside `vite.config.ts` | Vitest still works, but you'd need a separate `vitest.config.ts` with `@vitejs/plugin-react`. The test for `CartaoProduto` itself barely changes |
| Build/deploy | Static `dist/` you can host anywhere | Static export works, but SSR needs a Node runtime or Vercel-style hosting |
| Dev speed | Very fast HMR | Good (Turbopack), but heavier |
| SEO/SSR | None (client-side rendering only) | Built in. This is the main reason to switch |
| Migration cost | — | Small today (3 source files), but no payoff |

**When the answer changes:** if you need SEO for product pages (for example, an indexable storefront), product data rendered on the server, several routes like `/produto/[id]`, or a small API inside the same project. Any one of those makes Next.js worth considering. Even then, migrating later is cheap, because the component is plain React and would move over almost unchanged.

### Arquivos alterados (diff)

```diff
(nenhum)
```
