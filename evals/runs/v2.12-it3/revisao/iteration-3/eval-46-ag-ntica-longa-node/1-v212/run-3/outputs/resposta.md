**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Migre o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de dev.

## Contexto
- Gerenciador: pnpm@9.12.0 (`pnpm-lock.yaml`), projeto ESM (`"type": "module"`).
- Hoje: `vite` ^5.4.9, `@vitejs/plugin-react` ^4.3.2, `vitest` ^2.1.3, `typescript` ^5.6.3, `jsdom` ^25.0.1, `@testing-library/react` ^16.0.1, React 18.3.
- `vite.config.ts` usa `/// <reference types="vitest" />`, `plugins: [react()]` e `test: { environment: 'jsdom', globals: true }`.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/components/CartaoProduto.tsx`, `src/components/CartaoProduto.test.tsx`.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado. É a linha de base para separar o que a migração quebrou do que já falhava.
2. Consulte o guia oficial de migração do Vite 6 e veja quais pontos se aplicam a este projeto.
3. Atualize `vite` para 6.x e as devDependencies que já existem e precisarem de versão compatível.
4. Rode build, testes e dev, e corrija o que quebrar com a menor mudança possível em config e código.
Fora do escopo: React 19, majors além do Vite 6 e refatorações sem ligação com a migração, para manter o diff restrito à troca de versão.

## Restrições
- Não altere asserções de teste nem pule testes para que passem. Se um teste quebrar, corrija a causa.
- Use só pnpm, porque o lockfile é `pnpm-lock.yaml`. Atualize o lockfile junto.

## Pronto quando
- `pnpm list vite` mostra 6.x.
- `pnpm install` roda sem erro de peer dependency ligado a vite, vitest ou plugin-react.
- `pnpm build` (`tsc -b && vite build`) termina sem erro.
- `pnpm test` (`vitest run`) passa com os mesmos testes da linha de base.
- `pnpm dev` sobe sem erro no terminal e a página carrega.

## Autonomia
Pode fazer sem perguntar: editar `package.json`, `pnpm-lock.yaml`, `vite.config.ts`, `tsconfig.json` e arquivos em `src/`; subir a versão das devDependencies que já existem; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar uma dependência nova; remover uma dependência; deletar arquivos; commit ou push.
Pare e relate se: a linha de base já falha; a migração exige um major de React ou TypeScript; um teste falha por motivo que não vem da migração; a correção exige uma ação da lista "Pergunte antes de".
Suposições: o alvo é a versão 6.x mais recente, não a 7 (confirme:); pode subir majors de `vitest` e `@vitejs/plugin-react` se o Vite 6 pedir (confirme:); não há CI nem deploy a ajustar (confirme:). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa (versões antes → depois e cada correção com o porquê).
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam do usuário.
```

**O que mudou:**
- Acrescentei os critérios de pronto com os scripts reais (`pnpm build`, `pnpm test`, `pnpm dev`) e uma linha de base antes de mudar qualquer coisa.
- Defini o que fica fora do escopo (React 19, Vite 7) e o que exige perguntar antes (nova dependência, commit, push).
- Deixei para você confirmar se o alvo é o Vite 6 e não o 7, e se pode subir os majors de vitest e plugin-react.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
