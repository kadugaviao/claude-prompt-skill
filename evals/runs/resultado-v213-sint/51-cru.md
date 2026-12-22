# 51-cru

- pedido: `add desconto no CartaoProduto, qdo tiver mostra o preco antigo riscado do lado do novo. testa tb`
- exit: 0 · custo_usd: 0.1610

## Entrada

```
add desconto no CartaoProduto, qdo tiver mostra o preco antigo riscado do lado do novo. testa tb
```

## Resultado

### Resposta final

Implementei o desconto e escrevi os testes, mas não consegui rodar nada: o ambiente pediu aprovação pro `pnpm test` e a aprovação não veio. Então os testes ainda não foram executados.

**O que mudou** (`src/components/CartaoProduto.tsx`)
- Nova prop opcional `desconto`, em **percentual** (0–100), aplicada sobre `preco`. Valores acima de 100 são tratados como 100.
- Quando `desconto > 0`, aparece o preço antigo riscado (com `<s>`) e, do lado, o preço novo. Ex.: `preco={40} desconto={25}` mostra ~~R$ 40.00~~ R$ 30.00.
- Sem desconto, ou com desconto 0, o cartão fica igual ao de antes.

**Testes** (`src/components/CartaoProduto.test.tsx`), 3 casos novos:
- sem desconto, não aparece preço riscado;
- com desconto, o riscado mostra o preço original, o novo preço é calculado e os dois ficam lado a lado (antigo primeiro);
- `desconto={0}` funciona como sem desconto.

**Decisão sua:** escolhi `desconto` como percentual. Se você preferir passar o preço antigo direto (tipo `precoOriginal`) ou um valor em reais, me fala que eu ajusto.

Pra rodar, use `pnpm test` (e `pnpm install` antes, se ainda não tiver o `node_modules`), ou libere o comando aqui que eu rodo.

### Arquivos alterados (diff)

```diff
src/components/CartaoProduto.test.tsx | 21 +++++++++++++++++++++
 src/components/CartaoProduto.tsx      | 22 +++++++++++++++++++---
 2 files changed, 40 insertions(+), 3 deletions(-)

diff --git a/src/components/CartaoProduto.test.tsx b/src/components/CartaoProduto.test.tsx
index af4eb14..385709f 100644
--- a/src/components/CartaoProduto.test.tsx
+++ b/src/components/CartaoProduto.test.tsx
@@ -7,6 +7,27 @@ test('mostra nome e preço', () => {
   expect(screen.getByText('R$ 39.90')).toBeTruthy()
 })
 
+test('sem desconto não mostra preço riscado', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} />)
+  expect(container.querySelector('s')).toBeNull()
+})
+
+test('com desconto mostra o preço antigo riscado ao lado do novo', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={40} desconto={25} />)
+  const riscado = container.querySelector('s')
+  expect(riscado?.textContent).toBe('R$ 40.00')
+  expect(screen.getByText('R$ 30.00')).toBeTruthy()
+  // antigo e novo no mesmo parágrafo, antigo primeiro
+  const p = riscado!.closest('p')!
+  expect(p.textContent).toBe('R$ 40.00 R$ 30.00')
+})
+
+test('desconto zero é tratado como sem desconto', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} desconto={0} />)
+  expect(container.querySelector('s')).toBeNull()
+  expect(screen.getByText('R$ 39.90')).toBeTruthy()
+})
+
 test('desabilita o botão quando esgotado', () => {
   render(<CartaoProduto nome="Caneca" preco={39.9} esgotado />)
   expect((screen.getByRole('button') as HTMLButtonElement).disabled).toBe(true)
diff --git a/src/components/CartaoProduto.tsx b/src/components/CartaoProduto.tsx
index 15947fa..aad95c4 100644
--- a/src/components/CartaoProduto.tsx
+++ b/src/components/CartaoProduto.tsx
@@ -1,10 +1,26 @@
-type Props = { nome: string; preco: number; esgotado?: boolean }
+type Props = {
+  nome: string
+  preco: number
+  esgotado?: boolean
+  /** Percentual de desconto (0–100) aplicado sobre `preco`. */
+  desconto?: number
+}
+
+export function CartaoProduto({ nome, preco, esgotado = false, desconto = 0 }: Props) {
+  const temDesconto = desconto > 0
+  const precoFinal = temDesconto ? preco * (1 - Math.min(desconto, 100) / 100) : preco
 
-export function CartaoProduto({ nome, preco, esgotado = false }: Props) {
   return (
     <div className="cartao">
       <h2>{nome}</h2>
-      <p>R$ {preco.toFixed(2)}</p>
+      <p>
+        {temDesconto && (
+          <>
+            <s>R$ {preco.toFixed(2)}</s>{' '}
+          </>
+        )}
+        <span>R$ {precoFinal.toFixed(2)}</span>
+      </p>
       <button disabled={esgotado}>{esgotado ? 'Esgotado' : 'Comprar'}</button>
     </div>
   )
```
