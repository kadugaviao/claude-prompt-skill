**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de desenvolvimento.

## Contexto
- Gerenciador: pnpm (`packageManager: pnpm@9.12.0`, `pnpm-lock.yaml`).
- Versões atuais em `package.json`: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `jsdom` ^25.0.1, `@testing-library/react` ^16.0.1, `react`/`react-dom` ^18.3.1.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` traz a configuração do Vitest no mesmo arquivo (`/// <reference types="vitest" />`, `test: { environment: 'jsdom', globals: true }`).
- Código: `src/App.tsx`, `src/main.tsx`, `src/components/CartaoProduto.tsx` e o teste `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado. Isso separa as falhas que já existiam das que a migração causar.
2. Atualize `vite` para a versão 6 e o lockfile com o pnpm.
3. Consulte o guia oficial de migração do Vite 6 e a compatibilidade das ferramentas do ecossistema que o projeto usa (Vitest, `@vitejs/plugin-react`) antes de decidir o que mais atualizar.
4. Rode build, testes e dev, e corrija cada quebra causada pela migração.
Fora do escopo: atualizar o React ou outras dependências sem relação com o Vite, e refatorar código que não quebrou, porque o pedido é só a migração.

## Restrições
- Use pnpm, porque o projeto fixa `pnpm@9.12.0` e tem `pnpm-lock.yaml`.
- Não altere nem apague testes, e não fixe valores só para fazê-los passar.

## Pronto quando
- `package.json` e `pnpm-lock.yaml` resolvem `vite` 6.x.
- `pnpm install` termina sem erros de peer dependency do Vite.
- `pnpm build` passa (incluindo `tsc -b`).
- `pnpm test` passa, ou falha só no que já falhava no passo 1.
- `pnpm dev` sobe sem erro e a página carrega.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `vite.config.ts`, `tsconfig.json` e `src/**`; atualizar versões de dependências que já existem quando a compatibilidade com o Vite 6 exigir; rodar install, build, test e dev; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar dependência nova, remover dependência, fazer commit, fazer push.
Pare e relate se: o build ou os testes já falham antes da migração; uma correção exigir atualizar o React ou uma dependência fora do ecossistema Vite/Vitest; uma etapa exigir uma ação de "Pergunte antes de"; algo quebrar por um motivo que não tem relação com a migração.
Suposições: o alvo é a versão 6 mais recente, não a 7 (confirme:); atualizar `vitest` e `@vitejs/plugin-react` está no escopo se for preciso para a compatibilidade (confirme:); o trabalho é feito na branch atual, sem criar outra (confirme:). Diga se alguma estiver errada.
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
- Acrescentei as versões e scripts atuais, um passo inicial para registrar o que já falhava antes da migração, e critérios de pronto com os comandos do pnpm.
- Defini o escopo ("vai arrumando o q quebrar" ficou limitado às quebras causadas pela migração) e quando parar e perguntar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
