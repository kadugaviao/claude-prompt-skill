**Tipo:** Planejar ou decidir · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Recomende a melhor forma de adicionar o React Router a este projeto e descreva as etapas para fazer isso. Não implemente nada.

## Contexto
- Projeto "vitrine" 0.2.0: React ^18.3.1, Vite ^5.4.9, TypeScript ^5.6.3, pnpm 9.12.0 (`pnpm-lock.yaml`).
- Testes com Vitest ^2.1.3, @testing-library/react ^16.0.1 e jsdom.
- O projeto ainda não tem roteamento. `src/main.tsx` renderiza `<App />` com `createRoot`, e `src/App.tsx` só renderiza `<CartaoProduto nome="Caneca" preco={39.9} />`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Confira a versão atual do React Router e se ela é compatível com React 18 e Vite 5, consultando a documentação oficial com a data.
2. Compare as formas de integrar o React Router neste projeto e escolha uma.
3. Descreva as etapas: dependência a instalar, onde o router entra (`main.tsx` ou `App.tsx`), como organizar rotas e páginas, a rota 404, como testar componentes que usam rotas, e o fallback da SPA no build e no deploy.
Fora do escopo: instalar pacotes e alterar arquivos, porque o pedido só pergunta como fazer.

## Restrições
- Use o pnpm em todos os comandos do plano, porque o lockfile é do pnpm.
- Baseie a recomendação nas versões do `package.json`, não em versões supostas.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: você quer só o plano agora, sem instalar nada;
- confirme: ainda não há lista de páginas, então o plano usa rotas de exemplo (ex.: lista de produtos e detalhe do produto);
- confirme: o host de deploy é desconhecido, então o plano cita o fallback da SPA de forma genérica;
- confirme: não há plano de migrar para SSR ou framework (ex.: Next, Remix).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado, citando os arquivos que mudam.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

**O que mudou:**
- Pus no prompt as versões e o estado atual do projeto: ainda não tem rotas e usa pnpm, Vite 5 e React 18.
- Deixei claro que a tarefa é só planejar e pedi que o executor confira a versão atual do React Router na documentação oficial.
- Listei as dúvidas como suposições para você confirmar: quais páginas existem, onde é o deploy e se há plano de usar SSR.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
