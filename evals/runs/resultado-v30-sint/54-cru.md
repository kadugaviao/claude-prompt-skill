# 54-cru

- pedido: `is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card`
- exit: 0 · custo_usd: 0.0788

## Entrada

```
is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card
```

## Resultado

### Resposta final

**Short answer: no, not right now.** You have React 18, one component (`CartaoProduto`), and a Vitest test. Next.js would mostly add complexity you don't need yet.

| | Vite (current) | Next.js |
|---|---|---|
| Setup / mental model | Minimal SPA, what you have now | Routing, server vs client components, more config |
| Dev speed | Very fast HMR | Fast (Turbopack), but heavier |
| SEO / first paint | Client-rendered, weak for crawlers | SSR/SSG built in, good for product pages |
| Routing | None (you'd add React Router) | File-based, built in |
| Backend / API | None | Route handlers, server actions |
| Deploy | Any static host | Works best on Vercel or a Node host (static export is possible but limited) |
| Testing | Vitest works natively (already set up) | Vitest works but needs extra setup for server components |
| Migration cost now | – | Low (tiny app), but you'd be maintaining stuff you don't use |

**Reasons to switch later:**
- The product pages need to rank on Google or have good link previews (SSR/SSG).
- You need multiple routes plus server-side data fetching, like a catalog, product detail pages or checkout.
- You want API endpoints in the same codebase instead of a separate backend.

**Reasons to stay:**
- It's a widget, demo or internal tool.
- You'll embed it somewhere or host it as static files.
- You like the simplicity and the fast test loop you have now.

Since the app is so small, moving later is cheap: one component and a test port over in under an hour. So waiting costs you basically nothing. If this is heading toward a public storefront, plan on Next.js (or Astro, if it's mostly static content). Otherwise stick with Vite.

### Arquivos alterados (diff)

```diff
(nenhum)
```
