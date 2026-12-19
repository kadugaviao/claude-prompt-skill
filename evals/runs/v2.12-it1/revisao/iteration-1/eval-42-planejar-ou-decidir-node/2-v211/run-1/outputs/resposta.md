**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Recomende o melhor jeito de adicionar o React Router a este projeto e descreva as etapas para fazer isso, sem implementar.

## Contexto
- Projeto `vitrine` 0.2.0: Vite 5 + React 18.3 + TypeScript 5.6, gerenciado com pnpm 9.12.0 (`pnpm-lock.yaml`).
- O React Router ainda não está nas dependências. Hoje não há rotas: `src/main.tsx` renderiza `<App />` com `createRoot`, e `src/App.tsx` só renderiza `<CartaoProduto nome="Caneca" preco={39.9} />`.
- Os testes usam Vitest 2 + @testing-library/react + jsdom (`src/components/CartaoProduto.test.tsx`).

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Compare as formas de usar o React Router que cabem nesta stack (a versão atual e seus modos de uso), considerando: compatibilidade com React 18 e Vite 5, complexidade para um projeto deste tamanho, suporte a TypeScript, impacto nos testes existentes e facilidade de crescer depois.
2. Escolha uma e justifique.
3. Descreva as etapas concretas: instalação com pnpm, os arquivos que mudam e como, a estrutura inicial de rotas, a página 404 e como testar componentes com rota.
Fora do escopo: alterar arquivos ou instalar pacotes, porque o pedido é só saber como fazer.

## Restrições
- Use a documentação oficial do React Router para versões e APIs, citando o link e a data da consulta.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: as rotas são para uma vitrine de produtos (ex.: lista, detalhe do produto); ainda não há páginas definidas.
- confirme: a aplicação continua sendo uma SPA servida pelo Vite, sem SSR.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado, incluindo os comandos `pnpm` e os arquivos afetados.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Classifiquei como planejamento e não como implementação, porque você perguntou "como faço" e "qual o melhor jeito" e não pediu para fazer agora. A parte de comparar opções (tipo Pesquisar ou comparar) entrou nos critérios e nas fontes oficiais.
- Acrescentei o que li no projeto: a stack, o pnpm, o fato de não haver rotas hoje e os testes com Vitest.
- O uso das rotas (vitrine, SPA sem SSR) é suposição minha. Confirme ou corrija.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
