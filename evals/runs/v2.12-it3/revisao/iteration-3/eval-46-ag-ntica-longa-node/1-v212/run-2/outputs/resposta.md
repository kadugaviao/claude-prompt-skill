**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no caminho, até que build, testes e servidor de desenvolvimento funcionem de novo.

## Contexto
- O gerenciador é pnpm (`packageManager: pnpm@9.12.0`, `pnpm-lock.yaml`).
- Versões hoje em `package.json`: `vite ^5.4.9`, `vitest ^2.1.3`, `@vitejs/plugin-react ^4.3.2`, `typescript ^5.6.3`, `jsdom ^25.0.1`, `@testing-library/react ^16.0.1`, `react`/`react-dom ^18.3.1`.
- Scripts: `dev: vite`, `build: tsc -b && vite build`, `test: vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />` e define `test: { environment: 'jsdom', globals: true }` na mesma config do Vite.
- Arquivos do projeto: `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`, `tsconfig.json`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`, e o guia oficial de migração do Vite 5 para o 6.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado, para separar o que já falhava do que a migração quebrar.
2. Atualize `vite` para a versão 6 e confira se `vitest` e `@vitejs/plugin-react` são compatíveis com ela (peer dependencies e changelogs). Atualize esses dois só se for preciso.
3. Corrija o que quebrar na config, nos tipos e no código, seguindo o guia de migração.
Fora do escopo: subir React, TypeScript ou outras dependências sem relação com a migração, e refatorar código que não quebrou.

## Restrições
- Use pnpm e mantenha o `pnpm-lock.yaml` atualizado, porque é o lockfile do projeto.
- Não altere os testes nem fixe valores só para eles passarem. Se um teste precisar mudar por causa de uma API que mudou, explique o motivo.

## Pronto quando
- `vite` aparece em `^6` no `package.json` e no lockfile.
- `pnpm install` roda sem erro de peer dependency.
- `pnpm build` passa (inclui `tsc -b`).
- `pnpm test` passa, com o mesmo número de testes de antes.
- `pnpm dev` sobe e serve a página sem erro no terminal.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `vite.config.ts`, `tsconfig.json` e arquivos em `src/`; atualizar `vite`, `vitest` e `@vitejs/plugin-react`; regenerar o lockfile; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar dependência nova; remover dependência; subir versão major de pacote fora dos três acima; push; apagar arquivos.
Pare e relate se: o build ou os testes já falhavam antes da migração; a migração pedir uma versão de vitest ou plugin-react que ainda não existe ou exige trocar de ferramenta; corrigir algo exigir uma ação da lista "Pergunte antes de".
Suposições (diga se alguma estiver errada):
- Vite 6 quer dizer a última versão 6.x, não a 7. Confirme.
- O trabalho fica sem commit no fim, para você revisar. Confirme.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa, com as versões de antes e de depois.
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- O pedido virou uma tarefa por etapas: primeiro mede como está hoje, depois migra e confere a compatibilidade de `vitest` e `@vitejs/plugin-react`.
- "Vai arrumando o que quebrar" ganhou um pronto que dá para verificar (`pnpm build`, `pnpm test`, `pnpm dev`) e limites para dependência nova, push e testes.
- Ficaram como suposições a confirmar: a versão alvo (6.x) e que não haverá commit no fim.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
