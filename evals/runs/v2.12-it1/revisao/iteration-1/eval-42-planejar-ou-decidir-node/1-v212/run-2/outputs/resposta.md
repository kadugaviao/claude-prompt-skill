**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** padrão

```text
Recomende o melhor jeito de adicionar o React Router a este projeto e explique como fazer, sem implementar.

## Contexto
- App Vite 5 + React 18.3 + TypeScript 5.6, gerenciado com pnpm 9.12.0 (`pnpm-lock.yaml`).
- Testes com vitest 2.1, @testing-library/react e jsdom (`scripts.test`: `vitest run`).
- Ainda não há roteador nas dependências.
- `src/main.tsx` renderiza `<App />` com `createRoot`. `src/App.tsx` só renderiza `<CartaoProduto nome="Caneca" preco={39.9} />`. Não há páginas nem rotas.

## Insumos
Arquivos a ler: `vite.config.ts`, `tsconfig.json`, `index.html`, `src/components/CartaoProduto.test.tsx`, `src/main.tsx`, `src/App.tsx`.

## Tarefa e escopo
1. Confira na documentação oficial do React Router qual é a versão atual, quais modos de uso ela oferece e o que cada modo exige (versão do React, plugin do Vite, estrutura de pastas).
2. Escolha um modo para este projeto e explique por quê, levando em conta o tamanho atual e a stack.
3. Descreva as etapas: instalação com pnpm, mudanças em `main.tsx` e `App.tsx`, onde ficam as páginas e como testar componentes que usam rotas.
Fora do escopo: SSR e deploy, porque o projeto é um SPA com Vite e o pedido não fala deles.

## Restrições
- Não altere arquivos nem instale dependências, porque o pedido só pergunta como fazer.
- A recomendação precisa funcionar com as versões do `package.json`, ou dizer qual atualização ela exige.

## Pronto quando
- O plano diz a versão e o modo escolhidos, com link para a documentação oficial.
- As etapas trazem os comandos exatos e dizem como verificar o resultado depois: `pnpm build` e `pnpm test` passando.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: quais páginas e rotas o app vai ter. Se não souber, use como exemplo uma lista de produtos e um detalhe de produto.
- confirme: o app é só client-side (SPA), sem SSR.
- confirme: basta comparar os modos de uso do React Router, sem outros roteadores (ex.: TanStack Router).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Juntei ao prompt o que li do projeto: as versões, o pnpm, o setup de testes e o `App.tsx`, que ainda não tem rotas.
- Pus como suposições as páginas que o app vai ter, se ele é só SPA e se a comparação fica só entre os modos do React Router.
- Deixei claro que a tarefa é só planejar, sem instalar nada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
