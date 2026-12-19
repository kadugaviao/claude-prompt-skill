**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto (para executar aqui, rode `/effort xhigh` antes de responder sim)

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no dev server.

## Contexto
- Gerenciador: pnpm (`packageManager: pnpm@9.12.0`, lockfile `pnpm-lock.yaml`).
- Hoje: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `jsdom` ^25.0.1, React 18.3.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />` e um bloco `test: { environment: 'jsdom', globals: true }` dentro do `defineConfig` do Vite.
- Código: `src/App.tsx`, `src/main.tsx`, `src/components/CartaoProduto.tsx` e o teste `src/components/CartaoProduto.test.tsx`; também `index.html` e `tsconfig.json`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`, e o guia oficial de migração do Vite 5 para o 6.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado, para separar o que já falhava do que a migração quebrar.
2. Atualize `vite` para a versão 6 e, se a compatibilidade exigir, os pacotes do ecossistema que já estão no projeto (`vitest`, `@vitejs/plugin-react`).
3. Ajuste a configuração e o código ao que mudou, seguindo o guia de migração.
4. Rode build, testes e dev server de novo e corrija o que falhar por causa da migração.
Fora do escopo: subir React, TypeScript, `jsdom` ou `@testing-library/react` sem a migração exigir, e refatorar código que não quebrou, porque o pedido é a migração do Vite.

## Restrições
- Use pnpm, porque o lockfile e o `packageManager` são do pnpm. O `pnpm-lock.yaml` deve ser atualizado pelo próprio pnpm.
- Não altere o teste nem fixe valores só para ele passar. Se o comportamento mudou de verdade, relate.

## Pronto quando
- `package.json` declara `vite` 6.x e `pnpm install` termina sem erro de peer dependency do Vite.
- `pnpm build` passa (`tsc -b` e `vite build`).
- `pnpm test` passa, ou falha só no que já falhava no passo 1.
- `pnpm dev` sobe e serve a página sem erro no terminal. Encerre o processo depois.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html` e `src/**`; atualizar `vite`, `vitest` e `@vitejs/plugin-react`; rodar pnpm install/build/test/dev; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar uma dependência nova; atualizar pacotes fora dos três acima; commit ou push.
Pare e relate se: a migração exigir React 19 ou outra major fora do escopo; um teste falhar por motivo que não seja a migração; o passo 1 já mostrar o build ou os testes quebrados de um jeito que impeça comparar.
Suposições: confirme: "Vite 6" quer dizer a última 6.x estável, não a 7. Confirme: pode atualizar `vitest` e `@vitejs/plugin-react` junto se for preciso. Confirme: o trabalho fica no `main`, sem branch nem commit. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa, com as versões antes e depois.
3. Verificação: comandos e resultados, antes e depois.
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- Entraram as versões e os scripts reais e o pronto com `pnpm build`, `pnpm test` e `pnpm dev`, com uma medição antes da migração para separar o que já falhava.
- "Vai arrumando o q quebrar" ficou com limites: o que pode atualizar sozinho, quando parar e o que fica fora do escopo.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
