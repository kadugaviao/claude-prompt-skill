**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de dev.

## Contexto
- Gerenciador: pnpm@9.12.0 (`pnpm-lock.yaml`), projeto ESM (`"type": "module"`).
- Versões atuais: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `react`/`react-dom` ^18.3.1, `jsdom` ^25.0.1, `@testing-library/react` ^16.0.1.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />`, o plugin `react()` e um bloco `test: { environment: 'jsdom', globals: true }`.
- O código-fonte é pequeno: `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx` e o teste `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`, e o guia oficial de migração do Vite 5 para o 6.

## Tarefa e escopo
1. Rode `pnpm build` e `pnpm test` na versão atual para registrar o estado de partida.
2. Atualize `vite` para a versão 6. Confira as peer dependencies de `vitest` e `@vitejs/plugin-react` e atualize só o que o Vite 6 exigir.
3. Rode build, testes e dev, corrija cada quebra e anote em `progress.md` a causa de cada correção.
Fora do escopo: atualizar React, TypeScript ou outras libs que o Vite 6 não exija, e refatorar código que não quebrou, porque o pedido é só a migração.

## Restrições
- Use pnpm, para manter o `pnpm-lock.yaml` como lockfile único.
- Não altere o teste nem fixe valores para ele passar.

## Pronto quando
- `package.json` e `pnpm-lock.yaml` declaram `vite` 6.x.
- `pnpm install` termina sem erro de peer dependency.
- `pnpm build` (com `tsc -b`) passa.
- `pnpm test` passa com o mesmo número de testes do ponto de partida.
- `pnpm dev` sobe sem erro e serve `index.html`.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `vite.config.ts`, `tsconfig.json` e `src/**`; atualizar `vite`, `vitest`, `@vitejs/plugin-react` e `jsdom` quando o Vite 6 exigir; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar uma dependência nova; atualizar uma lib fora da lista acima; apagar arquivos; commit ou push.
Pare e relate se: algum teste já falhar antes da migração; uma quebra vier de algo fora do escopo (ex.: exigir React 19 ou TypeScript novo); uma correção pedir ação de "Pergunte antes de".
Suposições: confirme: o alvo é a última 6.x, não a 7; confirme: atualizar `vitest` e `@vitejs/plugin-react` junto, se o Vite 6 exigir, faz parte da migração. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa, com as versões antigas e novas.
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- Pus no prompt as versões que estão no `package.json` e o pronto com comandos `pnpm` que dá para conferir (install, build, test, dev).
- Deixei fora do escopo atualizar outras libs e refatorar o que não quebrou. Commit e push ficam para depois de perguntar.
- Deixei para você confirmar se as atualizações de `vitest` e `@vitejs/plugin-react` exigidas pelo Vite 6 entram na migração.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
