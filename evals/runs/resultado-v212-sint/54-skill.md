# 54-skill

- pedido: `is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card`
- exit: 0 · custo_usd: 0.1151

## Entrada

```
Decide whether it's worth migrating this app from Vite to Next.js, and give a quick comparison. Right now the app is basically just a product card.

## Context
- Package `vitrine` v0.2.0, pnpm 9.12.0, React 18.3 + TypeScript 5.6, Vite 5.4 with `@vitejs/plugin-react`, tests with Vitest 2.1 + Testing Library + jsdom.
- Files: `index.html`, `vite.config.ts`, `tsconfig.json`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.

## Inputs
Files to read: `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/main.tsx`, `vite.config.ts`.

## Task and scope
1. Read the files above to see what the app actually does today (data source, routing, anything that would need SSR/SEO).
2. Compare staying on Vite vs. moving to Next.js on these criteria: fit for the app's current size, SEO/SSR needs, routing/data fetching, migration effort (including the Vitest setup), build/dev experience, hosting/deploy constraints.
3. Give one recommendation (stay or migrate), plus what would change it.
Out of scope: doing the migration or editing any file, because this is a decision only.

## Constraints
- Keep it short: the user asked for a quick comparison.
- Base claims about the project on the code you read; label general framework knowledge as such.

## Autonomy
Assumptions (say if any is wrong):
- confirm: there's no current need for SEO, server rendering, or multiple pages beyond what the code shows.
- confirm: no hosting constraint is set (e.g. static hosting only vs. a Node/Vercel host).
Before assuming anything not on this list, check the code.

## Response format
1. Recommendation and main reason (up to 3 sentences).
2. Comparison table: criterion | Vite (today) | Next.js.
3. Migration steps with rough effort, only if you recommend migrating.
4. What would change the decision (e.g. SEO, more pages, backend routes).
```

## Resultado

### Resposta final

**Stay on Vite.** The app is one hardcoded component: `App.tsx:4` renders `<CartaoProduto nome="Caneca" preco={39.9} />`. There's no data fetching, no router, no API calls and no metadata. Next.js's main strengths (SSR/SSG, file-based routing, server data fetching, API routes) would have nothing to work on, and you'd take on a larger framework and a test config rewrite for no gain.

## Comparison

| Criterion | Vite (today) | Next.js |
|---|---|---|
| **Fit for current size** | Good fit. Minimal setup: `main.tsx` mounts `<App />` with `createRoot`, and `vite.config.ts` is 8 lines. | Too much for one static card. You'd add the App Router, layouts and server/client component boundaries. |
| **SEO/SSR** | Client-rendered only. The code has nothing that needs SEO: no `<head>` metadata, no product pages. | *(General)* SSR/SSG and a metadata API built in. Only worth it if product pages need to be indexed or shared with previews. |
| **Routing / data** | None in the code. Props are hardcoded, no fetch. Add React Router and TanStack Query or similar if needed. | *(General)* File-based routing, server components and server-side fetching built in. |
| **Migration effort** | None. | Small for the code: `CartaoProduto` is pure and moves as is, `App` becomes `app/page.tsx`, and `index.html`/`main.tsx` become `app/layout.tsx`. Vitest is the catch: its config currently lives inside `vite.config.ts` (`test: { environment: 'jsdom', globals: true }`), so you'd need a separate `vitest.config.ts` that keeps `@vitejs/plugin-react`. *(General)* Async server components are also hard to unit-test with Vitest. |
| **Build/dev experience** | *(General)* Very fast dev server and HMR. `tsc -b && vite build` produces static files. Tests share one config with the build. | *(General)* Turbopack dev is fast, but the framework is heavier. You'd have two toolchains: Next for the app, Vite for Vitest. |
| **Hosting/deploy** | Static `dist/`, deployable on any static host or CDN. | *(General)* Static export (`output: 'export'`) is possible, but SSR, ISR and middleware need a Node host or Vercel-like platform. |

## What would change the decision
- **SEO matters:** product or catalog pages that need to be indexed or show link previews. This is the strongest reason to move.
- **Multiple pages with real data:** catalog, product detail, cart, loaded from an API or database, especially if you want that fetched server-side.
- **Backend routes:** checkout, webhooks or hiding API keys, if you'd rather keep them in the same project than run a separate API.
- **A hosting decision for Vercel or a Node host.** If you're limited to static hosting, that argues for staying on Vite even more.

## Assumptions to check
- I found no current need for SEO, SSR or multiple pages. The code has none, so if they're planned, tell me and it changes the answer.
- I assumed no hosting constraint is set. Nothing in the files I read specifies one.

I didn't change any files.

### Arquivos alterados (diff)

```diff
(nenhum)
```
