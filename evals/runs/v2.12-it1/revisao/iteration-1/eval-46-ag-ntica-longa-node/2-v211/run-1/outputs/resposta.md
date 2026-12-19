**Tipo:** Agêntica longa · **Modo:** plan mode · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Atualize o projeto `vitrine` do Vite 5 para o Vite 6 e corrija o que quebrar no build, nos testes e no servidor de desenvolvimento, até tudo voltar a funcionar.

## Contexto
- Gerenciador: pnpm 9.12.0 (`packageManager` no `package.json`, lockfile `pnpm-lock.yaml`).
- Hoje: `vite` ^5.4.9, `@vitejs/plugin-react` ^4.3.2, `vitest` ^2.1.3, `typescript` ^5.6.3, `jsdom` ^25.0.1, React 18.3.
- Scripts: `dev` = `vite`, `build` = `tsc -b && vite build`, `test` = `vitest run`.
- `vite.config.ts` usa `/// <reference types="vitest" />` e define `test: { environment: 'jsdom', globals: true }` no mesmo arquivo da config do Vite.
- Código: `src/App.tsx`, `src/main.tsx`, `src/components/CartaoProduto.tsx` e um teste, `src/components/CartaoProduto.test.tsx`.

## Insumos
Arquivos a ler: `package.json`, `vite.config.ts`, `tsconfig.json`, `index.html`, `src/**`.
Guia oficial de migração do Vite 5 para o 6 (vite.dev/guide/migration) e as notas de versão dos pacotes que você atualizar.

## Tarefa e escopo
1. Antes de mudar qualquer coisa, rode `pnpm install`, `pnpm build` e `pnpm test` e anote o resultado. Isso separa o que já falhava do que a migração quebrou.
2. Atualize `vite` para a 6.x. Atualize junto os pacotes do ecossistema que precisarem para ser compatíveis com ela.
3. Corrija config, tipos e código até o build, os testes e o dev server funcionarem.
Fora do escopo: subir para o React 19, o TypeScript 6 ou o Vite 7, e refatorar o que não quebrou, porque o pedido é só a migração para o Vite 6.

## Restrições
- Use pnpm, porque é o gerenciador declarado e o dono do lockfile.
- Não altere nem desative o teste para ele passar.
- Faça a menor mudança que resolva cada quebra. Não adicione abstrações nem opções que não foram pedidas.

## Pronto quando
- `package.json` e `pnpm-lock.yaml` têm `vite` 6.x resolvido (`pnpm list vite`).
- `pnpm build` termina sem erros (inclui o `tsc -b`).
- `pnpm test` passa, com o mesmo número de testes de antes da migração.
- `pnpm dev` sobe sem erros e a página inicial carrega.

## Autonomia
Pode fazer sem perguntar: atualizar `vite`, `@vitejs/plugin-react` e `vitest` dentro do necessário para o Vite 6; editar `vite.config.ts`, `tsconfig.json` e os arquivos em `src/`; rodar `pnpm install`, `build`, `test` e `dev`; criar, atualizar e apagar `progress.md`; fazer commits locais.
Pergunte antes de: push; adicionar uma dependência nova (pacote que não está no `package.json`); remover uma dependência; subir a versão major de um pacote fora dos três citados acima.
Pare e relate se: o build ou os testes já falhavam antes da migração; uma quebra exigir mudança fora do escopo; uma etapa precisar de algo da lista "Pergunte antes de".
Suposições (diga se alguma estiver errada):
- confirme: o alvo é a última 6.x estável, não o Vite 7.
- confirme: commits locais são aceitáveis; o push fica com você.
- confirme: não há CI nem deploy para ajustar junto, porque nenhum arquivo de CI aparece no repositório.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (o que foi feito, o próximo passo, as pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa, com as versões de antes e depois.
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam de você.
```

**O que mudou:**
- Tirei da leitura do projeto as versões atuais e os comandos de pnpm, e com eles defini o que conta como pronto: build, teste e dev server funcionando, mais o `pnpm list vite`.
- Antes de mudar qualquer coisa, o executor roda build e testes para registrar como estão. Assim dá para separar o que já falhava do que a migração quebrou.
- Push, dependência nova e versão major fora do Vite e companhia só com pergunta. React 19, TypeScript 6 e Vite 7 ficaram fora.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
