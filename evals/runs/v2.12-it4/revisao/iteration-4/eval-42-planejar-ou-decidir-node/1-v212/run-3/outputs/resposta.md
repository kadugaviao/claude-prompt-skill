**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Recomende o melhor jeito de adicionar o React Router ao projeto `vitrine` e descreva as etapas para fazer isso. Não implemente nada ainda.

## Contexto
- SPA com Vite 5 (`@vitejs/plugin-react`), React 18.3, TypeScript 5.6 e pnpm 9.12.
- Testes com Vitest 2 + `@testing-library/react` + jsdom (`src/components/CartaoProduto.test.tsx`).
- Ainda não há roteamento: `src/main.tsx` renderiza `<App />` direto com `createRoot`, e `src/App.tsx` renderiza um único `<CartaoProduto nome="Caneca" preco={39.9} />`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Confirme na documentação oficial do React Router qual é a versão atual, os modos de uso que ela oferece e se ela é compatível com React 18.3 e Vite 5.
2. Compare as alternativas de integração para este projeto e escolha uma. O critério é o tamanho atual do app e quanto custa migrar depois.
3. Descreva as etapas: dependência a instalar, onde o router entra (`main.tsx` / `App.tsx`), organização das rotas e páginas, rota 404, o que muda nos testes e o fallback de SPA no servidor de dev e no deploy.
Fora do escopo: trocar de framework ou de bundler e implementar as páginas, porque o pedido é só sobre como colocar o router.

## Restrições
- Não altere arquivos nem instale pacotes, porque a tarefa é só de planejamento.
- Os comandos citados no plano usam pnpm, porque o lockfile é `pnpm-lock.yaml`.

## Pronto quando
- O plano faz uma única recomendação, justificada com fatos do projeto e da documentação, citando a versão e a fonte.
- Cada etapa traz os arquivos afetados e termina com `pnpm build` e `pnpm test` passando.

## Autonomia
Suposições: confirme: o projeto é uma SPA sem SSR. Confirme: as rotas que o app vai ter ainda não estão definidas, então o plano usa rotas de exemplo (ex.: lista e detalhe de produto). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Incluí fatos do projeto: as versões do Vite, React e pnpm, e o fato de ainda não haver roteamento.
- Pedi que a versão e os modos do React Router sejam confirmados na documentação oficial, em vez de assumidos.
- Defini quando o plano está pronto: uma única recomendação e etapas que terminam com `pnpm build` e `pnpm test` passando.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
