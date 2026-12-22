**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar na migração até o build, os testes e o servidor de dev voltarem a funcionar.

## Contexto
- Hoje o projeto usa `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `jsdom` ^25.0.1, React 18.3 e `@testing-library/react` ^16.0.1.
- O gerenciador é pnpm (`packageManager: pnpm@9.12.0`, com `pnpm-lock.yaml`).
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- O `vite.config.ts` usa `/// <reference types="vitest" />` e um bloco `test: { environment: 'jsdom', globals: true }` dentro do `defineConfig` do `vite`.
- Arquivos do app: `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx` e o teste `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`, e o guia oficial de migração do Vite 5 para o 6.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado. É a linha de base, para separar o que a migração quebrou do que já estava quebrado.
2. Atualize `vite` para a 6.x mais recente e, se a compatibilidade exigir, as dependências que dependem dele (`vitest`, `@vitejs/plugin-react`). Use o pnpm para que o `pnpm-lock.yaml` seja atualizado junto.
3. Rode build, testes e dev e corrija cada quebra: config, tipos, plugins, APIs removidas ou alteradas segundo o guia de migração.
4. Repita até todos os critérios de "Pronto quando" passarem.
Fora do escopo: migrar o React para o 19, adotar outras majors que a migração não exige e refatorar o código do app, porque o pedido é migrar o Vite e corrigir o que quebrar.

## Restrições
- Não altere nem desative o `CartaoProduto.test.tsx` só para ele passar. Se o comportamento testado mudou por causa da migração, relate o caso.
- Mude no código do app só o que a migração exigir.

## Pronto quando
- `package.json` e `pnpm-lock.yaml` mostram o `vite` em 6.x.
- `pnpm build` termina sem erros (inclui `tsc -b`).
- `pnpm test` passa todos os testes que passavam na linha de base.
- `pnpm dev` sobe sem erros no terminal e a página inicial carrega.

## Autonomia
Pode fazer sem perguntar: atualizar `vite`, `vitest` e `@vitejs/plugin-react` para versões compatíveis; editar `vite.config.ts`, `tsconfig.json` e os arquivos de `src/` que a migração afetar; rodar `pnpm install`, `pnpm build`, `pnpm test` e `pnpm dev`; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar uma dependência que não está no `package.json`; atualizar a major de React, TypeScript, jsdom ou Testing Library; apagar arquivos; fazer commit ou push.
Pare e relate se: a linha de base já falha antes da migração; um teste falhar por um motivo sem relação com o Vite; a correção exigir uma ação de "Pergunte antes de"; o Vite 6 não for compatível com alguma dependência sem uma troca de biblioteca.
Suposições (diga se alguma estiver errada):
- confirme: "Vite 6" quer dizer a última 6.x, e não o Vite 7 ou um mais novo.
- confirme: o pedido autoriza atualizar a major do `vitest` e do `@vitejs/plugin-react` se for necessário para a compatibilidade.
- confirme: não há CI nem deploy a ajustar além dos arquivos listados.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa (versões antes → depois e cada quebra com sua correção).
3. Verificação: comandos e resultados (linha de base e final).
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- "Vai arrumando o q quebrar" virou um critério verificável: `pnpm build`, `pnpm test` e `pnpm dev`, comparados com uma linha de base tirada antes da migração.
- Ficou definido até onde vai a migração: atualizar `vitest` e `plugin-react` não precisa de aprovação, mas atualizar a major do React ou do TS e adicionar uma dependência nova precisam.
- Entraram um `progress.md` para retomar a tarefa se ela parar e uma lista de quando parar e relatar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
