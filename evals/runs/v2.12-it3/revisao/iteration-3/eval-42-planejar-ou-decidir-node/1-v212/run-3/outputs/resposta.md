**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** padrão

```text
Recomende o melhor jeito de adicionar React Router a este projeto e descreva as etapas para fazer isso. Não implemente nada: a tarefa é só de leitura.

## Contexto
- Projeto `vitrine` 0.2.0: Vite 5 + React 18.3 + TypeScript 5.6, gerenciador pnpm 9.12.0.
- Ainda não tem nenhuma biblioteca de rotas. `src/App.tsx` só renderiza `<CartaoProduto nome="Caneca" preco={39.9} />`, e o ponto de entrada é `src/main.tsx`.
- Testes com Vitest + @testing-library/react + jsdom (`src/components/CartaoProduto.test.tsx`).

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.test.tsx`, `tsconfig.json`.

## Tarefa e escopo
1. Confira qual é a versão estável atual do React Router e se ela é compatível com React 18.3 e Vite 5, citando a documentação oficial com data.
2. Compare as formas de usar o React Router que fazem sentido aqui (por exemplo: rotas declarativas com `<BrowserRouter>`, data router com `createBrowserRouter`, modo framework) e escolha uma, considerando o tamanho atual do projeto, o quanto da estrutura atual muda e como os testes ficam.
3. Descreva as etapas: instalação com pnpm, mudanças em `main.tsx`/`App.tsx`, organização de páginas e rotas, rota 404 e como testar componentes que usam rotas no Vitest.
Fora do escopo: criar páginas ou funcionalidades novas além do necessário para mostrar a estrutura.

## Pronto quando
- O plano diz qual versão e qual forma de uso escolheu, com o motivo.
- As etapas incluem o comando de instalação e a verificação com `pnpm build` e `pnpm test`.

## Autonomia
Suposições: confirme: o projeto é uma SPA servida estaticamente, sem SSR; confirme: as rotas iniciais seriam algo como lista de produtos e detalhe do produto. Esta tarefa também envolve comparar opções; a tabela de prós e contras entra em "Opções" (diga se alguma suposição estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado, incluindo os trechos de código mínimos de `main.tsx`/`App.tsx`.
4. Riscos e mitigação (ex.: fallback de rotas no deploy da SPA, testes).
5. Premissas e o que mudaria a decisão.
6. Fontes: link e data.
```

**O que mudou:**
- Classifiquei como planejamento porque você perguntou "como faço" e "qual o melhor jeito", sem pedir para instalar. A comparação entre as formas de usar o React Router entrou no formato da resposta.
- Acrescentei fatos do projeto (Vite 5, React 18.3, pnpm, Vitest) e um critério de pronto com `pnpm build` e `pnpm test`.
- Supus que é uma SPA sem SSR, com rotas de produtos. Confirme isso.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
