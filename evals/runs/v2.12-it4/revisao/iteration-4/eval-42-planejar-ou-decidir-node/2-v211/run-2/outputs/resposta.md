**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Recomende a melhor forma de adicionar React Router a este projeto e descreva as etapas para fazer isso. Não altere nenhum arquivo: por enquanto o pedido é só saber como fazer.

## Contexto
- Projeto `vitrine` 0.2.0: Vite 5 + React 18.3 + TypeScript 5.6, gerenciado com pnpm 9.12.0 (`pnpm-lock.yaml`).
- Ainda não há roteamento. `src/App.tsx` renderiza só `<CartaoProduto nome="Caneca" preco={39.9} />`, e o ponto de entrada é `src/main.tsx`.
- Os testes usam Vitest 2 + @testing-library/react + jsdom (`src/components/CartaoProduto.test.tsx`).
- Scripts: `pnpm dev`, `pnpm build` (`tsc -b && vite build`), `pnpm test` (`vitest run`).

## Insumos
Arquivos a ler: `src/main.tsx`, `src/App.tsx`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Confira na documentação oficial do React Router qual é a versão atual, as formas de uso que ela oferece e se é compatível com React 18 e Vite 5. Cite a fonte e a data.
2. Compare essas formas de uso considerando o tamanho do projeto, a stack que ele já usa e o custo de mudar de forma depois. Escolha uma delas.
3. Descreva as etapas para adotar a forma escolhida: dependência a instalar, arquivos que mudam, onde ficam as rotas, como tratar rota inexistente e como testar componentes que dependem de rota no Vitest com jsdom.
4. Diga o que precisaria mudar no deploy para as rotas funcionarem quando alguém abre uma URL direto, como fallback para `index.html` no servidor.
Fora do escopo: instalar pacotes e editar código, porque a tarefa é só de leitura.

## Pronto quando
- Há uma única recomendação, justificada por critérios ligados a este projeto.
- As etapas citam os arquivos reais e terminam com a verificação: `pnpm build` e `pnpm test` passando, e navegação manual no `pnpm dev`.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: quais páginas ou rotas o app vai ter. Hoje só existe o cartão de produto. Se não houver definição, assuma algo como lista de produtos e detalhe do produto.
- confirme: o app continua sendo SPA no cliente, sem SSR.
- confirme: a hospedagem do deploy é desconhecida. Trate o fallback de forma genérica.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
6. Fontes: link e data.
```

**O que mudou:**
- Classifiquei como planejamento, porque você perguntou como fazer e não pediu para instalar agora. Pedi para incluir no final as fontes com data, já que "qual o melhor jeito" também pede comparar opções.
- Acrescentei o que li no projeto: versões, uso do pnpm, `App.tsx` ainda sem rotas e testes com Vitest. Também deixei como suposições as rotas que o app vai ter, se ele é só SPA e onde é feito o deploy.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
