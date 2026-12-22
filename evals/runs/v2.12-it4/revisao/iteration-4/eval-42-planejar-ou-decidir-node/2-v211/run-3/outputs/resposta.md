**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto (para executar aqui, rode `/effort xhigh` antes de responder sim)

```text
ultrathink

Recomende a melhor forma de adicionar React Router a este projeto e monte o plano de implementação, sem alterar arquivos.

## Contexto
- Projeto "vitrine" 0.2.0: React ^18.3.1, react-dom ^18.3.1, Vite ^5.4.9 com @vitejs/plugin-react, TypeScript ^5.6.3, pnpm 9.12.0 (pnpm-lock.yaml).
- Ainda não tem roteamento: `src/main.tsx` monta `<App />` com `createRoot`, e `src/App.tsx` renderiza um único `<CartaoProduto nome="Caneca" preco={39.9} />`.
- Os testes usam Vitest ^2.1.3, @testing-library/react ^16.0.1 e jsdom. Existe `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`, `vite.config.ts`, `tsconfig.json`, `index.html`.

## Tarefa e escopo
1. Liste as formas atuais de usar React Router num SPA com Vite e compare-as por compatibilidade com React 18.3 e Vite 5, complexidade para um projeto deste tamanho, suporte a TypeScript, testabilidade com Testing Library e caminho de evolução. Consulte a documentação oficial e as notas de versão, com data.
2. Escolha uma forma e justifique.
3. Detalhe as etapas: versão do pacote, comando de instalação com pnpm, onde o roteador entra (`main.tsx` ou `App.tsx`), estrutura de pastas para páginas e rotas, rota 404, e como testar componentes que dependem de rotas.
4. Diga o que muda no servidor ou no deploy para que URLs profundas funcionem num SPA.
Fora do escopo: instalar pacotes e editar arquivos, porque o pedido só pergunta como fazer.

## Restrições
- Não altere arquivos nem rode `pnpm add`, porque a tarefa é só de leitura.
- Separe o que é fato documentado do que é inferência ou opinião.

## Pronto quando
- A resposta traz uma única recomendação com versão de pacote, conferida nas fontes oficiais como compatível com React ^18.3.1.
- As etapas terminam com a verificação `pnpm build` e `pnpm test`.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: o app continua como SPA no cliente, sem SSR nem migração de framework.
- confirme: as páginas ainda não foram definidas; use como exemplo uma listagem e um detalhe de produto.
- confirme: você quer só o plano agora e vai pedir a implementação depois.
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
- Classifiquei como planejamento porque o pedido pergunta como fazer e não pede para fazer. Também envolve comparar opções, por isso o prompt pede fontes oficiais com data.
- Coloquei no Contexto as versões e o estado atual do projeto (ainda sem roteamento), e marquei as dúvidas sobre SSR e páginas como suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
