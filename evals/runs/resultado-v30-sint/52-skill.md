# 52-skill

- pedido: `frete ta quebrando pra bahia\nKeyError: 'BA' em calcula_frete("BA", 2)\narruma ai pf`
- exit: 0 · custo_usd: 0.1131

## Entrada

```
frete tá quebrando pra Bahia:
KeyError: 'BA' em calcula_frete("BA", 2)
arruma aí, por favor.

Escopo: só o cálculo por UF em src/fretes/frete.py; não mexa na parte de cupom.
Verificar: pytest, com um teste novo para calcula_frete("BA", 2) em tests/test_frete.py.
confirme: qual valor base usar para BA (o pedido não diz); se não achar no projeto, pergunte antes de inventar.
confirme: o que fazer com UF que não está na tabela (erro claro ou valor padrão).
Resposta: o que mudou e o resultado do teste.
```

## Resultado

### Resposta final

Não mudei nada ainda. O valor base da Bahia não aparece em nenhum lugar do projeto, e você pediu pra perguntar antes de inventar um.

**O que encontrei**
- `src/fretes/frete.py:3` tem só três UFs: `TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}`. O `KeyError` vem de `TABELA[uf]` na linha 6, que quebra com qualquer UF fora dessa lista, não só com BA.
- Procurei "BA" ou "Bahia" em `tests/`, `relatorio.py`, `pyproject.toml` e `logs/app.log` e não achei nada. O log só tem requisições com status 200, sem valores.

**Preciso de duas respostas suas**
1. **Qual o valor base para BA?** Com ele, o teste novo fica `calcula_frete("BA", 2) == base + 4.0`. Por exemplo, se a base for 15.0, o resultado esperado é 19.0.
2. **O que fazer com UF que não está na tabela?**
   - **(a) Erro claro (minha recomendação):** levantar `ValueError("UF não atendida: XX")`. Assim nenhum frete é cobrado errado sem ninguém perceber. Também adiciono um teste para esse caso.
   - **(b) Valor padrão:** usar um valor base fixo para qualquer UF desconhecida. Nesse caso, me diga qual valor.

Quando você responder, a mudança fica só na tabela e na busca por UF dentro de `calcula_frete`. Depois rodo o pytest.

Fora do escopo, só pra você saber: a consulta de cupom em `frete.py:10` monta o SQL com f-string, o que permite SQL injection. Ela também quebra com `TypeError` se o cupom não existir. Não vou mexer nisso, como você pediu.

### Arquivos alterados (diff)

```diff
(nenhum)
```
