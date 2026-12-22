**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Atualize o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de dev.

## Contexto
- Gerenciador: pnpm@9.12.0, com `pnpm-lock.yaml`.
- Hoje: `vite` ^5.4.9, `vitest` ^2.1.3, `@vitejs/plugin-react` ^4.3.2, `typescript` ^5.6.3, `jsdom` ^25.0.1, React 18.3.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` traz a config do Vitest no mesmo arquivo (`/// <reference types="vitest" />` e `test: { environment: 'jsdom', globals: true }`).
- O código é pequeno: `src/App.tsx`, `src/main.tsx`, `src/components/CartaoProduto.tsx` e o teste `CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`.

## Tarefa e escopo
1. Rode `pnpm install`, `pnpm build` e `pnpm test` antes de mudar qualquer coisa e anote o resultado de cada um. Assim dá para separar o que já falhava antes do que a migração quebrou.
2. Atualize `vite` para ^6 e veja se as versões instaladas de `vitest` e `@vitejs/plugin-react` aceitam o Vite 6 (peer dependencies e notas de versão). Se não aceitarem, atualize-as para a menor versão compatível.
3. Consulte o guia oficial de migração do Vite 5 para o 6 e aplique o que vale para este projeto: config, tipos, `tsconfig.json` e `index.html`.
4. Corrija os erros de build, de tipos e de teste que a migração causar.
Fora do escopo: atualizar React, TypeScript ou jsdom, a não ser que seja necessário para a compatibilidade. Refatorar componentes também fica de fora, porque o pedido é só a migração.

## Restrições
- Use pnpm, porque o lockfile do projeto é `pnpm-lock.yaml`.
- Não altere asserções do teste nem fixe valores só para ele passar.

## Pronto quando
- `pnpm install` termina sem erro de peer dependency ligado a vite, vitest ou plugin-react.
- `pnpm build` passa, e isso inclui `tsc -b`.
- `pnpm test` passa com o mesmo número de testes de antes.
- `pnpm dev` sobe e a página carrega sem erro no console do terminal.
- `package.json` mostra `vite` ^6 e o `pnpm-lock.yaml` está atualizado.

## Autonomia
Pode fazer sem perguntar: editar arquivos do projeto, atualizar as versões de `vite`, `vitest` e `@vitejs/plugin-react`, rodar install, build, test e dev, e criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar uma dependência nova, remover uma dependência, atualizar um major fora dessas três, fazer commit ou push e apagar arquivos.
Pare e relate se: algo já falhava antes da migração (passo 1); a correção exigir mudar o comportamento de um componente; uma dependência não tiver versão compatível com o Vite 6.
Suposições: o alvo é o Vite 6 mais recente, não o 7 ou superior (confirme:). Os commits ficam com o usuário, e você não faz nenhum (confirme:). Diga se alguma estiver errada.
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
- Acrescentei uma rodada de install, build e test antes da migração, para separar o que já falhava do que a migração quebrou.
- O "vai arrumando" ficou limitado: o executor pode atualizar vite, vitest e plugin-react, mas pergunta antes de adicionar ou remover dependências e antes de fazer commit.
- O pronto agora é verificável: install, build, test e dev passando, com os comandos do pnpm.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
