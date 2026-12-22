# 51-skill

- pedido: `add desconto no CartaoProduto, qdo tiver mostra o preco antigo riscado do lado do novo. testa tb`
- exit: 0 · custo_usd: 0.1690

## Entrada

```
Adicione suporte a desconto no componente `CartaoProduto`: quando o produto tiver desconto, mostre o preço antigo riscado ao lado do preço novo. Cubra o comportamento com testes.

## Contexto
- Projeto React 18 + TypeScript + Vite, testes com Vitest 2 + @testing-library/react (jsdom), gerenciador pnpm.
- Hoje `CartaoProduto` recebe `{ nome: string; preco: number; esgotado?: boolean }` e renderiza o preço como `R$ {preco.toFixed(2)}` (ex.: "R$ 39.90").
- `src/components/CartaoProduto.test.tsx` já tem 2 testes ("mostra nome e preço" e "desabilita o botão quando esgotado").

## Insumos
Arquivos a ler: src/components/CartaoProduto.tsx, src/components/CartaoProduto.test.tsx, src/App.tsx (onde o componente é usado)

## Tarefa e escopo
1. Adicione a prop opcional `desconto` em `CartaoProduto` e calcule o preço novo a partir de `preco`.
2. Com desconto, renderize o preço antigo riscado (elemento semântico como `<s>` ou `<del>`) ao lado do preço novo, os dois no formato atual `R$ X.XX`.
3. Sem desconto (prop ausente ou 0), a renderização continua igual à de hoje.
4. Acrescente testes em `CartaoProduto.test.tsx`: com desconto mostra os dois preços e o antigo está riscado; sem desconto mostra só um preço e nada riscado.
Fora do escopo: mudar o formato de moeda (`toFixed(2)`) ou o comportamento de `esgotado`, porque o pedido trata só do desconto.

## Restrições
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Os testes existentes precisam continuar passando sem alteração.

## Pronto quando
- `pnpm test` passa, incluindo os testes novos de com e sem desconto.
- `pnpm build` (tsc + vite build) termina sem erro de tipo.

## Autonomia
Pode fazer sem perguntar: editar `CartaoProduto.tsx` e `CartaoProduto.test.tsx`, ajustar `App.tsx` se o tipo exigir · Pergunte antes de: adicionar dependência.
Suposições (diga se alguma estiver errada):
- confirme: `desconto` é um percentual (0–100) aplicado sobre `preco`, que continua sendo o preço cheio; a alternativa seria uma prop `precoOriginal` com `preco` já como preço final.
- confirme: o preço novo é arredondado só na exibição, pelo `toFixed(2)` atual.
- confirme: desconto inválido (negativo ou acima de 100) não precisa de tratamento especial.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

## Resultado

### Resposta final

Os dois arquivos estão alterados, mas não consegui rodar `pnpm test` nem `pnpm build`: os comandos foram bloqueados por falta de permissão. Por isso nada foi verificado ainda.

1. **Resumo:** `CartaoProduto` agora aceita a prop opcional `desconto`, um percentual aplicado sobre `preco`. Com desconto, mostra o preço antigo dentro de `<s>` e o novo ao lado, os dois no formato `R$ X.XX`. Sem desconto (prop ausente ou 0), renderiza o mesmo `<p>R$ X.XX</p>` de hoje.

2. **Arquivos alterados**
   - `src/components/CartaoProduto.tsx`: nova prop `desconto` (padrão 0). O preço novo é `preco * (1 - desconto / 100)`. Com desconto, renderiza `<p><s>R$ antigo</s> <span>R$ novo</span></p>`; o `<span>` deixa o preço novo num elemento próprio, que os testes conseguem localizar pelo texto.
   - `src/components/CartaoProduto.test.tsx`: dois testes novos; os existentes não mudaram.
     - **Com desconto:** com `desconto={10}`, "R$ 39.90" está dentro de um `<s>`, "R$ 35.91" está fora dele e existe exatamente um `<s>`.
     - **Sem desconto:** com a prop ausente e com `desconto={0}`, aparece só um preço e não há `<s>` nem `<del>`.
   - `src/App.tsx`: sem mudança, porque a prop é opcional.

3. **Verificação:** pendente. Para conferir, rode `pnpm test` e `pnpm build`, ou libere esses comandos e eu rodo.

4. **Riscos e pendências**
   - Os testes assumem que o Vitest está com `globals: true`, como os testes existentes já indicam (`test` é usado sem import), e não usam matchers do jest-dom. Não conferi o arquivo de config.
   - Confirmei as três suposições: `desconto` é percentual sobre o preço cheio; o arredondamento acontece só na exibição, pelo `toFixed(2)`; desconto negativo ou acima de 100 não tem tratamento especial.

### Arquivos alterados (diff)

```diff
src/components/CartaoProduto.test.tsx | 19 +++++++++++++++++++
 src/components/CartaoProduto.tsx      | 13 ++++++++++---
 2 files changed, 29 insertions(+), 3 deletions(-)

diff --git a/src/components/CartaoProduto.test.tsx b/src/components/CartaoProduto.test.tsx
index af4eb14..d63f84f 100644
--- a/src/components/CartaoProduto.test.tsx
+++ b/src/components/CartaoProduto.test.tsx
@@ -11,3 +11,22 @@ test('desabilita o botão quando esgotado', () => {
   render(<CartaoProduto nome="Caneca" preco={39.9} esgotado />)
   expect((screen.getByRole('button') as HTMLButtonElement).disabled).toBe(true)
 })
+
+test('com desconto mostra o preço antigo riscado e o preço novo', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} desconto={10} />)
+  const antigo = screen.getByText('R$ 39.90')
+  expect(antigo.tagName).toBe('S')
+  const novo = screen.getByText('R$ 35.91')
+  expect(novo.closest('s')).toBeNull()
+  expect(container.querySelectorAll('s')).toHaveLength(1)
+})
+
+test('sem desconto mostra só um preço e nada riscado', () => {
+  const { container, rerender } = render(<CartaoProduto nome="Caneca" preco={39.9} />)
+  expect(screen.getAllByText(/^R\$ /)).toHaveLength(1)
+  expect(container.querySelector('s, del')).toBeNull()
+
+  rerender(<CartaoProduto nome="Caneca" preco={39.9} desconto={0} />)
+  expect(screen.getAllByText(/^R\$ /)).toHaveLength(1)
+  expect(container.querySelector('s, del')).toBeNull()
+})
diff --git a/src/components/CartaoProduto.tsx b/src/components/CartaoProduto.tsx
index 15947fa..4f989ff 100644
--- a/src/components/CartaoProduto.tsx
+++ b/src/components/CartaoProduto.tsx
@@ -1,10 +1,17 @@
-type Props = { nome: string; preco: number; esgotado?: boolean }
+type Props = { nome: string; preco: number; esgotado?: boolean; desconto?: number }
 
-export function CartaoProduto({ nome, preco, esgotado = false }: Props) {
+export function CartaoProduto({ nome, preco, esgotado = false, desconto = 0 }: Props) {
+  const precoComDesconto = preco * (1 - desconto / 100)
   return (
     <div className="cartao">
       <h2>{nome}</h2>
-      <p>R$ {preco.toFixed(2)}</p>
+      {desconto ? (
+        <p>
+          <s>R$ {preco.toFixed(2)}</s> <span>R$ {precoComDesconto.toFixed(2)}</span>
+        </p>
+      ) : (
+        <p>R$ {preco.toFixed(2)}</p>
+      )}
       <button disabled={esgotado}>{esgotado ? 'Esgotado' : 'Comprar'}</button>
     </div>
   )
```
