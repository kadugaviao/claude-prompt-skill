**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de dev até tudo voltar a funcionar.

## Contexto
- Projeto React 18 + TypeScript, gerenciado com pnpm (`packageManager: pnpm@9.12.0`, `pnpm-lock.yaml`).
- Versões atuais em devDependencies: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `jsdom` ^25.0.1, `@testing-library/react` ^16.0.1.
- Scripts: `dev: vite`, `build: tsc -b && vite build`, `test: vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />` e define `test: { environment: 'jsdom', globals: true }` dentro do `defineConfig` do Vite.
- Arquivos do projeto: `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`, `tsconfig.json`.

## Insumos
Arquivos a ler: `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/components/CartaoProduto.test.tsx`; o guia oficial de migração do Vite 5 para o 6 (vite.dev/guide/migration) e as notas de versão das dependências que precisarem subir.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e registre o resultado como linha de base.
2. Atualize `vite` para ^6 e as dependências que já existem no projeto e que precisarem subir para ser compatíveis com o Vite 6 (confira os peer deps).
3. Ajuste config, tipos e código ao que o guia de migração e os erros apontarem.
4. Rode de novo o build, os testes e o dev, e corrija até passar.
Fora do escopo: subir React, TypeScript ou outras libs sem relação com a compatibilidade do Vite 6, e refatorar o que não quebrou, porque o pedido é migrar e corrigir o que quebrar.

## Restrições
- Não altere asserções de teste nem desligue checagens (`skipLibCheck`, `// @ts-ignore`, testes pulados) só para passar. Se um teste quebrar, corrija a causa.
- Mantenha o pnpm e atualize o `pnpm-lock.yaml` com ele.

## Pronto quando
- `pnpm list vite` mostra uma versão 6.x.
- `pnpm build` termina sem erros.
- `pnpm test` passa com a mesma quantidade de testes da linha de base.
- `pnpm dev` sobe sem erros nem avisos de depreciação do Vite no terminal.

## Autonomia
Pode fazer sem perguntar: editar arquivos do projeto, subir as versões das dependências que já existem quando a compatibilidade com o Vite 6 exigir, rodar install/build/test/dev, e criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar dependência nova, remover dependência ou arquivo, subir major de React ou TypeScript, fazer commit ou push.
Pare e relate se: a linha de base já falhar antes da migração; alguma dependência não tiver versão compatível com o Vite 6; a correção exigir uma ação da lista "Pergunte antes de"; um teste falhar por motivo que não tem relação com a migração.
Suposições: confirme: o alvo é o Vite 6 (última 6.x), e não o 7; confirme: subir vitest e @vitejs/plugin-react de versão, se for preciso, entra no escopo; confirme: a versão do Node instalada atende ao Vite 6. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa (versões de/para e arquivos alterados com o porquê).
3. Verificação: comandos e resultados, comparados com a linha de base.
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- Incluí o contexto que li no `package.json` e no `vite.config.ts` (pnpm, versões atuais, testes configurados dentro do `vite.config.ts`).
- "vai arrumando o q quebrar" virou critérios que dá para conferir: linha de base antes de mudar, build, testes e dev passando.
- Deixei claro o que pode fazer sozinho, o que precisa perguntar e quando parar. Também fica proibido mexer nos testes para eles passarem.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
