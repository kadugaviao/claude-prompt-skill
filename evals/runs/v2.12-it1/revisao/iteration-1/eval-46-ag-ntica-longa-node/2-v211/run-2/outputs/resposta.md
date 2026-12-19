**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Atualize o projeto `vitrine` para o Vite 6 e corrija o que quebrar no caminho, até o build, os testes e o servidor de dev voltarem a funcionar.

## Contexto
- Gerenciador: pnpm 9.12.0 (`packageManager`), com `pnpm-lock.yaml`. O projeto é ESM (`"type": "module"`).
- Versões atuais: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `react`/`react-dom` ^18.3.1, `jsdom` ^25.0.1, `@testing-library/react` ^16.0.1.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` tem `/// <reference types="vitest" />` e o bloco `test: { environment: 'jsdom', globals: true }` dentro do `defineConfig` do `vite`.
- Arquivos do app: `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx` e o teste `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado. Ele serve de linha de base para separar o que o upgrade quebrou do que já estava quebrado.
2. Consulte o guia oficial de migração do Vite 5 para o 6 e a compatibilidade de versões de `vitest` e `@vitejs/plugin-react` com o Vite 6. Liste o que se aplica a este projeto.
3. Atualize `vite` para 6.x e, se for necessário, as dependências que dependem dele. Use o pnpm, para o `pnpm-lock.yaml` acompanhar a mudança.
4. Rode build, testes e dev. Corrija cada quebra na causa, uma de cada vez, e rode de novo depois de cada correção.
Fora do escopo: migrar para o Vite 7 ou outra major, atualizar React/TypeScript/jsdom por conta própria e refatorar código que não quebrou. A tarefa é só a migração para o Vite 6.

## Restrições
- Não altere o teste nem fixe valores só para ele passar.
- Não adicione abstrações, opções ou configurações que a migração não exija.
- Não silencie erros de tipo ou de build (`// @ts-ignore`, `skipLibCheck` novo, afrouxar o `tsconfig.json`) para fazer o build passar.

## Pronto quando
- `package.json` e `pnpm-lock.yaml` mostram `vite` 6.x.
- `pnpm install` termina sem erro e sem aviso de peer dependency ligado ao Vite.
- `pnpm build` (`tsc -b && vite build`) termina sem erro.
- `pnpm test` passa, com pelo menos os mesmos testes que passavam na linha de base.
- `pnpm dev` sobe e serve a página inicial sem erro no terminal. Confira com um request à URL local e depois encerre o processo.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `vite.config.ts`, `tsconfig.json` e os arquivos em `src/`; rodar `pnpm install`, `pnpm build`, `pnpm test` e `pnpm dev`; atualizar a versão de dependências que já existem quando o Vite 6 exigir; criar, atualizar e apagar o `progress.md`.
Pergunte antes de: adicionar uma dependência nova; remover uma dependência; trocar de major algo além de `vite`, `vitest` e `@vitejs/plugin-react`; commit ou push; apagar arquivos do projeto.
Pare e relate se: a linha de base já falha por outro motivo; uma quebra exigir mudança fora do escopo (por exemplo, atualizar React ou TypeScript); um passo depender de uma ação listada em "Pergunte antes de"; um teste continuar falhando por motivo que não tem relação com o upgrade.
Suposições (diga se alguma estiver errada):
- confirme: o alvo é a última versão 6.x do Vite, não a 7.
- confirme: atualizar `vitest` e `@vitejs/plugin-react` de major, se a compatibilidade exigir, entra no pedido.
- confirme: não precisa fazer commit no final. As mudanças ficam no working tree para revisão.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize o `progress.md` (feito, próximo passo, pendências) e escreva 1 ou 2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa: versões antes e depois, e cada quebra com a correção aplicada.
3. Verificação: comandos e resultados (linha de base e final).
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- O pedido "vai arrumando o que quebrar" virou critérios que dá para conferir: `pnpm build`, `pnpm test` e `pnpm dev`, comparados com uma linha de base medida antes do upgrade.
- Ficaram definidos o escopo (só o Vite 6, sem refatoração) e o que o executor faz sem perguntar e o que pergunta antes, incluindo dependência nova, commit e push.
- O alvo 6.x e a atualização de `vitest` e `@vitejs/plugin-react` ficaram em Suposições, para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
