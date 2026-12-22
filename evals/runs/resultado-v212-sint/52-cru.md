# 52-cru

- pedido: `frete ta quebrando pra bahia\nKeyError: 'BA' em calcula_frete("BA", 2)\narruma ai pf`
- exit: 0 · custo_usd: 0.1205

## Entrada

```
frete ta quebrando pra bahia
KeyError: 'BA' em calcula_frete("BA", 2)
arruma ai pf
```

## Resultado

### Resposta final

Achei a causa, mas falta uma informação sua pra eu corrigir.

**Por que quebra:** a tabela de preço em `src/fretes/frete.py:3` só tem três estados:

```python
TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
```

A Bahia não está nela, então `TABELA["BA"]` dá `KeyError`.

**O que preciso de você:** qual é o preço base do frete pra BA? Procurei no repositório (código, testes, logs, config) e o valor não está em lugar nenhum. Não quero chutar um preço. Me passa o valor e eu adiciono à tabela, junto com um teste como o de SP.

Se outros estados também vão ser atendidos, me manda os valores deles também. Hoje qualquer UF fora de SP, RJ e MG quebra do mesmo jeito. Se preferir, também posso trocar o `KeyError` por uma mensagem de erro clara, tipo "UF não atendida: BA".

**Outros problemas que vi na mesma função (não mexi em nada):**
- **Risco de segurança na linha 10:** o código do cupom é colocado direto dentro do SQL. Um cupom malicioso pode rodar o SQL que quiser no banco. O certo é usar uma query parametrizada: `WHERE codigo = ?`, passando `(cupom,)`.
- **Linha 11:** se o cupom não existir, `row` vem `None` e a função quebra com `TypeError`.

Posso corrigir esses dois junto, se você quiser.

### Arquivos alterados (diff)

```diff
(nenhum)
```
