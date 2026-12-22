# 54-skill

- pedido: `is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card`
- exit: 0 · custo_usd: 0.2543

## Entrada

```
Decide whether it's worth migrating this app from Vite to Next.js, and give a quick comparison based on what the project actually is today.

## Context
- Project `vitrine` v0.2.0, pnpm 9.12.0, React 18.3, TypeScript 5.6, Vite 5.4 with `@vitejs/plugin-react`, tests with Vitest 2.1 + Testing Library + jsdom.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- Source today: `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx` (+ `CartaoProduto.test.tsx`), `index.html`, `vite.config.ts`. The user describes it as "basically just a product card".

## Inputs
Files to read: `src/App.tsx`, `src/components/CartaoProduto.tsx`, `vite.config.ts`, `index.html`.

## Task and scope
Compare staying on Vite vs. moving to Next.js for this project. Criteria: SEO/SSR need, routing, data fetching, migration effort for the current files and tests, build/dev complexity, hosting/deploy options, dependency and lock-in cost. Separate facts from the code, facts from docs, and your inference. Use official docs (Next.js, Vite) for any version-specific claim, with the date. Out of scope: performing the migration or editing files, since the question is whether to do it.

## Autonomy
Assumptions (say if any is wrong):
- confirm: the app is a client-rendered SPA with no backend or routing yet.
- confirm: no stated plans for SEO, multiple pages or server-side data; if the answer depends on that, say which future need would flip the recommendation.
Before assuming anything beyond this list, check the code.

## Response format
Keep it short.
1. Direct answer in 1–2 sentences.
2. Comparison table: criterion | Vite (current) | Next.js.
3. Recommendation with confidence (high, medium, low) and what would change it.
4. Sources: link and date.
```

## Resultado

### Resposta final

**Short answer: no, don't migrate.** Today the app renders one hard-coded product card with no routes, no data and no SEO setup. Next.js would add a framework and a larger set of dependencies but solve nothing you currently need. Its own migration guide starts you off with the same client-only SPA you already have.

I checked both of your assumptions against the code and they hold. `main.tsx` uses `createRoot`, so the page is rendered entirely in the browser. There's no router, no `fetch`, no backend and no `.env` file, and `App.tsx` just renders `<CartaoProduto nome="Caneca" preco={39.9} />`. `index.html` has a `<title>` but no description meta tag.

## Comparison

Labels: **[code]** = seen in the repo · **[docs]** = from the official docs · **[inference]** = my judgement

| Criterion | Vite (current) | Next.js |
|---|---|---|
| SEO/SSR | Client-only render; crawlers get an empty `<div id="root">` **[code]**. Not a problem while nothing needs to be found by search. | Builds HTML ahead of time or on the server, and has a Metadata API **[docs]**. Only pays off once there's content worth indexing **[inference]**. |
| Routing | None yet; you'd add a router library when you need one **[inference]** | Routes come from the folder structure and are code-split automatically **[docs]** |
| Data fetching | None in the code **[code]** | Can fetch at build time, on the server per request, or in the browser **[docs]**. Nothing to use it on today **[code]**. |
| Migration effort | None | Small but not zero. Add `next.config`, about 9 `tsconfig` changes, a `layout.tsx` (replaces `index.html`), and a catch-all `page.tsx` plus a client wrapper (replaces `main.tsx`), then delete the Vite files **[docs]**. `CartaoProduto.tsx` and `App.tsx` stay as they are **[inference]**. |
| Tests | Vitest settings live in `vite.config.ts` **[code]** | The 2 tests need no changes, but the Vitest settings would move to a `vitest.config.ts`, so you'd keep `vite` and `@vitejs/plugin-react` anyway **[inference]** |
| Build/dev complexity | One config file of about 8 lines **[code]** | Server vs. client components, `'use client'`, and the extra config above **[docs]** |
| Hosting | Static files, so any static host works **[inference]**. I couldn't load Vite's deploy page to confirm. | Static export (`output: 'export'`) runs on any static host. Server features such as ISR, Server Actions, Proxy and redirects need a Node server or a platform that supports them **[docs]**. |
| Dependencies/lock-in | 2 runtime dependencies (`react`, `react-dom`) **[code]**. A plain build tool with little lock-in. | Adds `next`, and you build around its folder conventions **[inference]**. Probably requires React 19, so a React 18 → 19 upgrade too **[inference, not checked in the docs this session]**. |

## Recommendation

**Stay on Vite. Confidence: high.**

The guide itself says you'd end up with "a functioning Next.js application running as a single-page application. However, you aren't yet taking advantage of most of Next.js' benefits." For this repo that means doing the work and getting the same result.

What would change the answer:
- **Product pages that need to rank in search or show link previews** (each product with its own indexable URL). This is the main thing that would flip it to Next.js.
- **Data from a CMS or API that should be in the first HTML response,** or a need for a backend (checkout, auth, cookies, redirects).
- **Several pages plus one of the above.** Several pages on their own don't justify it; Vite plus a router library covers that.

If one of these comes up, migrating then will cost about the same as now, because the components are plain React and don't depend on Vite.

## Sources
- Next.js, "How to migrate from Vite to Next.js": https://nextjs.org/docs/app/guides/migrating/from-vite (page dated 2026-09-28, read 2026-12-22)
- Next.js, "Static Exports" (supported/unsupported features, deploying): https://nextjs.org/docs/app/guides/static-exports (page dated 2026-12-02, read 2026-12-22)
- Vite, "Deploying a Static Site": https://vite.dev/guide/static-deploy. I couldn't open it (WebFetch permission was denied), so the Vite hosting row is my inference and not checked against the docs.

### Arquivos alterados (diff)

```diff
(nenhum)
```
