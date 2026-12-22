**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de desenvolvimento.

## Contexto
- O projeto é React 18 + TypeScript, gerenciado com pnpm (`packageManager: pnpm@9.12.0`, `pnpm-lock.yaml`).
- Versões atuais em `devDependencies`: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `jsdom` ^25.0.1, `@testing-library/react` ^16.0.1.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />` e define `test: { environment: 'jsdom', globals: true }` no mesmo arquivo.
- Arquivos versionados: `index.html`, `src/App.tsx`, `src/main.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`, `tsconfig.json`, `vite.config.ts`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`, o guia oficial de migração do Vite 5 para o 6 e as notas de compatibilidade do `vitest` e do `@vitejs/plugin-react`.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm build` e `pnpm test` e anote o resultado de base.
2. Atualize o `vite` para a 6.x e atualize os pacotes que dependem dele (`vitest`, `@vitejs/plugin-react`) só quando o Vite 6 exigir.
3. Rode build, testes e dev, e corrija cada quebra na configuração ou no código.
Fora do escopo: subir React, TypeScript ou outras dependências sem relação com o Vite, e refatorar componentes, porque o pedido é só a migração.

## Restrições
- Use pnpm, que é o gerenciador do lockfile, e versione o `pnpm-lock.yaml` atualizado.
- Não altere asserções de teste para que passem. Se um teste mudar de resultado, investigue a causa.

## Pronto quando
- `package.json` declara `vite` na faixa 6.x e `pnpm install --frozen-lockfile` passa.
- `pnpm build` termina sem erros.
- `pnpm test` passa com o mesmo número de testes da linha de base.
- `pnpm dev` sobe sem erros no terminal e a página inicial carrega.

## Autonomia
Pode fazer sem perguntar: editar a configuração e o código em `src/`, atualizar as versões das dependências acopladas ao Vite, criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar uma dependência nova, remover dependência ou arquivo, fazer commit ou push.
Pare e relate se: a linha de base já falhar antes da migração; uma quebra exigir subir React, TypeScript ou outra dependência fora do escopo; não houver versão compatível de algum plugin; a correção exigir uma ação da lista "Pergunte antes de".
Suposições: "Vite 6" quer dizer a última versão 6.x, e não a 7 (confirme). Atualizar `vitest` e `@vitejs/plugin-react` faz parte da migração se for preciso para a compatibilidade (confirme). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa, com as versões antes e depois de cada pacote alterado.
3. Verificação: comandos e resultados (linha de base e final).
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- Defini como "pronto" que build, testes e dev funcionem com os scripts reais do `package.json`, comparados com uma rodada feita antes da migração.
- Limitei o "vai arrumando" à configuração e ao código ligados ao Vite. Dependências novas, remoções e commit ou push precisam da sua aprovação antes.
- Deixei para você confirmar que o alvo é a 6.x (e não a 7) e se o `vitest` e o plugin do React podem ser atualizados junto.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
