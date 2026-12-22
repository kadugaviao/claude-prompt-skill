# 51-skill

- pedido: `add desconto no CartaoProduto, qdo tiver mostra o preco antigo riscado do lado do novo. testa tb`
- exit: 0 · custo_usd: 0.1518

## Entrada

```
Adiciona desconto no CartaoProduto (src/components/CartaoProduto.tsx): quando tiver, mostra o preço antigo riscado do lado do novo. Testa também, em src/components/CartaoProduto.test.tsx.

confirme: nova prop opcional `desconto` em percentual (0–100); `preco` continua sendo o preço cheio e o novo é calculado a partir dele.
confirme: preço antigo dentro de <del> e os dois no mesmo formato de hoje (`R$ ${valor.toFixed(2)}`); sem desconto (ou desconto 0), o cartão fica como está.
Escopo: os testes que já existem continuam passando sem alteração; não instale dependências.
Verificar: pnpm test
Resposta: o que mudou e o resultado do teste.
```

## Resultado

### Resposta final

Adicionei o desconto no `CartaoProduto` e escrevi os testes, mas **não consegui rodar `pnpm test`**. O comando precisava de aprovação, que não veio, e o projeto também não tem `node_modules`. Como você pediu para não instalar dependências, o vitest não rodaria mesmo com a aprovação. Nada foi testado ainda.

**O que mudou**

- `src/components/CartaoProduto.tsx`:
  - Nova prop opcional `desconto` (percentual de 0 a 100, padrão 0). `preco` continua sendo o preço cheio, e o novo preço é `preco * (1 - desconto / 100)`.
  - Com desconto maior que 0, aparece `<p><del>R$ 40.00</del> <span>R$ 30.00</span></p>`, os dois no formato `R$ ${valor.toFixed(2)}`.
  - Sem desconto, ou com desconto 0, o cartão sai como hoje: mesmo `<p>`, mesmo texto.
- `src/components/CartaoProduto.test.tsx`: os 2 testes que já existiam ficaram intactos. Acrescentei 3:
  1. com `desconto={25}` e `preco={40}`, `R$ 40.00` aparece dentro de `<del>`, com `R$ 30.00` ao lado;
  2. sem a prop, não aparece nenhum `<del>`;
  3. com `desconto={0}`, não aparece `<del>` e o texto do preço é igual ao atual.

O componente não valida a faixa de 0 a 100. Se chegar um valor como 120, o preço final fica negativo.

**Para rodar:** `pnpm install` e depois `pnpm test`. Se você me autorizar os dois comandos, eu rodo e te passo o resultado.

### Arquivos alterados (diff)

```diff
src/components/CartaoProduto.test.tsx | 20 ++++++++++++++++++++
 src/components/CartaoProduto.tsx      | 23 ++++++++++++++++++++---
 2 files changed, 40 insertions(+), 3 deletions(-)

diff --git a/src/components/CartaoProduto.test.tsx b/src/components/CartaoProduto.test.tsx
index af4eb14..1790d21 100644
--- a/src/components/CartaoProduto.test.tsx
+++ b/src/components/CartaoProduto.test.tsx
@@ -11,3 +11,23 @@ test('desabilita o botão quando esgotado', () => {
   render(<CartaoProduto nome="Caneca" preco={39.9} esgotado />)
   expect((screen.getByRole('button') as HTMLButtonElement).disabled).toBe(true)
 })
+
+test('com desconto, mostra o preço antigo riscado e o novo ao lado', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={40} desconto={25} />)
+  const antigo = screen.getByText('R$ 40.00')
+  expect(antigo.tagName).toBe('DEL')
+  expect(screen.getByText('R$ 30.00')).toBeTruthy()
+  expect(container.querySelector('p')?.textContent).toBe('R$ 40.00 R$ 30.00')
+})
+
+test('sem desconto, não mostra preço riscado', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} />)
+  expect(container.querySelector('del')).toBeNull()
+  expect(screen.getByText('R$ 39.90')).toBeTruthy()
+})
+
+test('desconto 0 deixa o cartão como está', () => {
+  const { container } = render(<CartaoProduto nome="Caneca" preco={39.9} desconto={0} />)
+  expect(container.querySelector('del')).toBeNull()
+  expect(container.querySelector('p')?.textContent).toBe('R$ 39.90')
+})
diff --git a/src/components/CartaoProduto.tsx b/src/components/CartaoProduto.tsx
index 15947fa..d833735 100644
--- a/src/components/CartaoProduto.tsx
+++ b/src/components/CartaoProduto.tsx
@@ -1,10 +1,27 @@
-type Props = { nome: string; preco: number; esgotado?: boolean }
+type Props = {
+  nome: string
+  preco: number
+  esgotado?: boolean
+  /** Percentual de desconto (0–100) aplicado sobre `preco`. */
+  desconto?: number
+}
+
+const formatar = (valor: number) => `R$ ${valor.toFixed(2)}`
+
+export function CartaoProduto({ nome, preco, esgotado = false, desconto = 0 }: Props) {
+  const temDesconto = desconto > 0
+  const precoFinal = preco * (1 - desconto / 100)
 
-export function CartaoProduto({ nome, preco, esgotado = false }: Props) {
   return (
     <div className="cartao">
       <h2>{nome}</h2>
-      <p>R$ {preco.toFixed(2)}</p>
+      {temDesconto ? (
+        <p>
+          <del>{formatar(preco)}</del> <span>{formatar(precoFinal)}</span>
+        </p>
+      ) : (
+        <p>R$ {preco.toFixed(2)}</p>
+      )}
       <button disabled={esgotado}>{esgotado ? 'Esgotado' : 'Comprar'}</button>
     </div>
   )
```
