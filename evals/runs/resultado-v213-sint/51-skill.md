# 51-skill

- pedido: `add desconto no CartaoProduto, qdo tiver mostra o preco antigo riscado do lado do novo. testa tb`
- exit: 0 · custo_usd: 0.2194

## Entrada

```
Adicione suporte a desconto no componente CartaoProduto: quando o produto tiver desconto, mostre o preço antigo riscado ao lado do preço novo. Cubra o comportamento com testes.

## Contexto
- Projeto React 18 + TypeScript + Vite, testes com Vitest 2 + @testing-library/react (jsdom), gerenciador pnpm.
- Hoje `src/components/CartaoProduto.tsx` recebe `Props = { nome: string; preco: number; esgotado?: boolean }` e renderiza o preço como `<p>R$ {preco.toFixed(2)}</p>`.
- `src/components/CartaoProduto.test.tsx` já tem 2 testes: "mostra nome e preço" (espera `R$ 39.90`) e "desabilita o botão quando esgotado".

## Insumos
Arquivos a ler: src/components/CartaoProduto.tsx, src/components/CartaoProduto.test.tsx, src/App.tsx (ver se usa o CartaoProduto).

## Tarefa e escopo
1. Adicione ao CartaoProduto uma prop opcional para o preço antigo (ver Suposições) e, quando houver desconto, renderize o preço antigo riscado ao lado do preço atual, no mesmo formato `R$ X.XX`.
2. Sem desconto, o cartão continua igual a hoje.
3. Adicione testes em `CartaoProduto.test.tsx`: com desconto, os dois preços aparecem e o antigo está riscado; sem desconto, só o preço atual aparece.
Fora do escopo: mudar a formatação de moeda atual (`R$ 39.90` com ponto), porque o teste existente depende dela; estilos CSS além do necessário para o risco.
Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pnpm test` passa, incluindo os 2 testes existentes sem alteração e os novos.
- `pnpm build` passa sem erro de tipo.

## Autonomia
Pode fazer sem perguntar: editar os arquivos acima e, se o App.tsx usar o componente, ajustá-lo só se a tipagem exigir. · Pergunte antes de: adicionar dependência.
Suposições (diga se alguma estiver errada):
- confirme: o desconto é representado por uma nova prop `precoAntigo?: number`, e `preco` continua sendo o preço cobrado (o novo), em vez de um percentual de desconto.
- confirme: só há desconto quando `precoAntigo` existe e é maior que `preco`; caso contrário, nada de preço riscado.
- confirme: o risco usa o elemento semântico `<s>` (ou `<del>`), sem CSS extra.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

## Resultado

### Resposta final

1. **Resumo:** Adicionei ao `CartaoProduto` a prop opcional `precoAntigo?: number`. Quando ela for maior que `preco`, o cartão mostra `<s>R$ X.XX</s>` ao lado do preço atual; nos outros casos, o markup fica igual ao de hoje. Escrevi 3 testes novos, mas **ainda não os rodei**: a execução de `pnpm test` e de `pnpm build` foi bloqueada por falta de aprovação.

2. **Arquivos alterados**
- `src/components/CartaoProduto.tsx`: nova prop `precoAntigo` e um `<p>` que, com desconto, contém `<s>preço antigo</s> <span>preço atual</span>`. Sem desconto, o `<p>R$ {preco.toFixed(2)}</p>` original continua igual. Pus a condição direto no JSX para o TypeScript entender que `precoAntigo` não é `undefined`.
- `src/components/CartaoProduto.test.tsx`: 3 testes novos. Com desconto, os dois preços aparecem e só o antigo está em `<s>`. Sem desconto, só aparece o preço atual e não há `<s>`. Com `precoAntigo` igual a `preco`, também não há `<s>`. Não mexi nos 2 testes existentes.
- `src/App.tsx`: não mudou. Ele usa o componente sem `precoAntigo`, e como a prop é opcional, a tipagem não exige ajuste.

3. **Verificação**
- Pedi para rodar `pnpm test` e `pnpm build`, mas os dois foram bloqueados por falta de aprovação, então **nada foi executado**.
- Conferi à mão: o `vite.config.ts` usa `globals: true`, então o Testing Library limpa o DOM sozinho entre os testes, e o `tsconfig.json` é `strict`. Mesmo assim, só dá para considerar pronto depois de você rodar `pnpm test && pnpm build`, ou aprovar e eu rodo.

4. **Riscos e pendências**
- Testes e build ainda não foram executados (ver item 3).
- As três suposições estão confirmadas como implementei: `precoAntigo?: number`, com `preco` sendo o valor cobrado; desconto só quando `precoAntigo > preco`; risco feito com `<s>`, sem CSS.
- Com desconto, o `<p>` tem um `<span>` a mais por dentro. Se algum CSS ou teste futuro depender da estrutura antiga, vai precisar levar isso em conta.

### Arquivos alterados (diff)

```diff
src/components/CartaoProduto.test.tsx | 18 ++++++++++++++++++
 src/components/CartaoProduto.tsx      | 12 +++++++++---
 2 files changed, 27 insertions(+), 3 deletions(-)

diff --git a/src/components/CartaoProduto.test.tsx b/src/components/CartaoProduto.test.tsx
index af4eb14..f1c31ff 100644
--- a/src/components/CartaoProduto.test.tsx
+++ b/src/components/CartaoProduto.test.tsx
@@ -11,3 +11,21 @@ test('desabilita o botão quando esgotado', () => {
   render(<CartaoProduto nome="Caneca" preco={39.9} esgotado />)
   expect((screen.getByRole('button') as HTMLButtonElement).disabled).toBe(true)
 })
+
+test('com desconto mostra o preço antigo riscado e o preço atual', () => {
+  render(<CartaoProduto nome="Caneca" preco={39.9} precoAntigo={49.9} />)
+  expect(screen.getByText('R$ 39.90').tagName).not.toBe('S')
+  expect(screen.getByText('R$ 49.90').tagName).toBe('S')
+})
+
+test('sem desconto mostra só o preço atual', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} />)
+  expect(screen.getByText('R$ 39.90')).toBeTruthy()
+  expect(container.querySelector('s')).toBeNull()
+})
+
+test('não risca nada quando o preço antigo não é maior que o atual', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} precoAntigo={39.9} />)
+  expect(screen.getByText('R$ 39.90')).toBeTruthy()
+  expect(container.querySelector('s')).toBeNull()
+})
diff --git a/src/components/CartaoProduto.tsx b/src/components/CartaoProduto.tsx
index 15947fa..18a0880 100644
--- a/src/components/CartaoProduto.tsx
+++ b/src/components/CartaoProduto.tsx
@@ -1,10 +1,16 @@
-type Props = { nome: string; preco: number; esgotado?: boolean }
+type Props = { nome: string; preco: number; precoAntigo?: number; esgotado?: boolean }
 
-export function CartaoProduto({ nome, preco, esgotado = false }: Props) {
+export function CartaoProduto({ nome, preco, precoAntigo, esgotado = false }: Props) {
   return (
     <div className="cartao">
       <h2>{nome}</h2>
-      <p>R$ {preco.toFixed(2)}</p>
+      {precoAntigo !== undefined && precoAntigo > preco ? (
+        <p>
+          <s>R$ {precoAntigo.toFixed(2)}</s> <span>R$ {preco.toFixed(2)}</span>
+        </p>
+      ) : (
+        <p>R$ {preco.toFixed(2)}</p>
+      )}
       <button disabled={esgotado}>{esgotado ? 'Esgotado' : 'Comprar'}</button>
     </div>
   )
```
