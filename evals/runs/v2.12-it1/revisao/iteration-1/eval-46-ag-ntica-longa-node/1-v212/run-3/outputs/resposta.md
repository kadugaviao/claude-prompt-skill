**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no caminho, até build, testes e dev server funcionarem.

## Contexto
- Gerenciador: pnpm (`packageManager: pnpm@9.12.0`, `pnpm-lock.yaml`); não há `node_modules` instalado.
- Stack atual (devDependencies): `vite ^5.4.9`, `vitest ^2.1.3`, `@vitejs/plugin-react ^4.3.2`, `typescript ^5.6.3`, `jsdom ^25.0.1`, `@testing-library/react ^16.0.1`; React 18.3.
- Scripts: `dev: vite`, `build: tsc -b && vite build`, `test: vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />` e um bloco `test: { environment: 'jsdom', globals: true }` dentro do `defineConfig` do `vite`.
- Código: `src/App.tsx`, `src/main.tsx`, `src/components/CartaoProduto.tsx` e o teste `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`, e o guia oficial de migração do Vite 5 para o 6.

## Tarefa e escopo
1. Instale com o lockfile atual e rode `pnpm build` e `pnpm test` para registrar o estado de partida.
2. Atualize `vite` para a 6.x e ajuste o que a mudança exigir: versões de pacotes ligados ao build e aos testes, `vite.config.ts`, tipos e código.
3. Repita a verificação e corrija as quebras até tudo passar.
Fora do escopo: atualizar React ou outros pacotes sem relação com a migração, e refatorar o código.

## Restrições
- Use pnpm, porque é o gerenciador do lockfile, e commite o `pnpm-lock.yaml` atualizado junto com o `package.json`.
- Não altere asserções de teste nem desative testes ou checagens de tipo para fazer a verificação passar.

## Pronto quando
- `pnpm install` termina sem avisos de peer dependency não atendida para vite, vitest e plugin-react.
- `pnpm build` (com `tsc -b`) termina sem erros.
- `pnpm test` passa com o mesmo número de testes do estado de partida.
- `pnpm dev` sobe o servidor e a página carrega sem erros no terminal.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `vite.config.ts`, `tsconfig.json` e `src/**`; atualizar versões de `vitest` e `@vitejs/plugin-react` quando a compatibilidade com o Vite 6 pedir; rodar `pnpm install`; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar dependência nova; atualizar React ou pacotes fora do build e dos testes; commit; push.
Pare e relate se: build ou testes já falham no estado de partida por outro motivo; a correção exigir mudar o comportamento da aplicação; alguma etapa pedir uma ação de "Pergunte antes de".
Suposições (diga se alguma estiver errada):
- confirme: alvo é a versão 6.x mais recente, não o Vite 7.
- confirme: subir a major do vitest, se for preciso para a compatibilidade, entra no escopo.
- confirme: as mudanças ficam no working tree sem commit.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa, com as versões antes e depois.
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- Acrescentei o estado de partida e um "pronto" verificável com os scripts reais (`pnpm build`, `pnpm test`, `pnpm dev`).
- "Vai arrumando o que quebrar" virou um limite: pode mexer em build, testes e código, mas pergunta antes de adicionar dependência nova, atualizar React, commitar ou dar push.
- Listei como suposições a confirmar: alvo na 6.x, possível major nova do vitest e nada de commit.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
