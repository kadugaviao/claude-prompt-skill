**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Recomende o melhor jeito de adicionar React Router ao projeto `vitrine` e descreva as etapas para fazer isso. Não altere nenhum arquivo.

## Contexto
- SPA com Vite 5.4, React 18.3, TypeScript 5.6 e pnpm 9.12 (`pnpm-lock.yaml`).
- Ainda não há nenhuma biblioteca de rotas instalada.
- `src/main.tsx` renderiza `<App />` com `createRoot`. `src/App.tsx` renderiza só `<CartaoProduto nome="Caneca" preco={39.9} />`.
- Os testes usam Vitest, jsdom e @testing-library/react (`src/components/CartaoProduto.test.tsx`).

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Confira na documentação oficial do React Router qual é a versão atual, quais modos de uso ela oferece e se é compatível com React 18.3 e Vite 5.
2. Compare os modos que fazem sentido para este projeto. Critérios: tamanho e estágio do projeto, esforço de adoção, carregamento de dados, tipagem em TS e impacto nos testes com Vitest.
3. Escolha um modo e descreva as etapas: dependência a instalar, mudanças em `main.tsx` e `App.tsx`, organização das rotas e páginas, rota 404, como testar componentes com rotas e o que configurar no servidor para as URLs funcionarem fora do `vite dev`.
Fora do escopo: implementar a mudança, porque o pedido só pergunta como fazer.

## Restrições
- Não instale pacotes nem edite arquivos, porque a tarefa é só de leitura.
- Cite o comando de instalação com pnpm, porque é o gerenciador do lockfile.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: ainda não há páginas definidas. Use como exemplo uma lista de produtos e o detalhe de um produto.
- confirme: o deploy é de arquivos estáticos (SPA), sem renderização no servidor.
- confirme: manter React 18 e Vite 5, sem atualizar para outras versões.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado, incluindo um trecho de código mínimo para `main.tsx` e para a definição das rotas.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Juntei ao pedido o que li no projeto: as versões, o pnpm, o fato de não haver rotas ainda e os testes com Vitest.
- O "melhor jeito" virou uma comparação dos modos do React Router, com critérios definidos e uma escolha no final.
- A tarefa ficou só de leitura e coloquei as dúvidas sobre páginas, deploy e versões em Suposições, para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
