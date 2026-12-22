# 52-skill

- pedido: `frete ta quebrando pra bahia\nKeyError: 'BA' em calcula_frete("BA", 2)\narruma ai pf`
- exit: 0 · custo_usd: 0.1774

## Entrada

```
Corrija o KeyError: 'BA' que `calcula_frete("BA", 2)` lança em `src/fretes/frete.py`, para que o frete para a Bahia seja calculado.

## Contexto
- Projeto Python `fretes` 0.3.0 (Python >=3.12), testes com pytest (`testpaths = ["tests"]`).
- Hoje `TABELA` em `src/fretes/frete.py:3` tem só as UFs SP, RJ e MG, e `calcula_frete` lê `TABELA[uf]` direto (linha 6).

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py`, `logs/app.log`.
<erro>
KeyError: 'BA' em calcula_frete("BA", 2)
</erro>

## Tarefa e escopo
1. Reproduza o erro com um teste em `tests/test_frete.py` que chama `calcula_frete("BA", 2)`.
2. Ache a causa raiz e aplique a correção mínima.
3. Rode a suíte toda.
Fora do escopo: a query SQL montada com f-string no ramo de cupom (`frete.py:10`) e qualquer refatoração em `frete.py`, porque o pedido trata só do frete para a BA. Cite no relatório o que notar.

## Restrições
- Não altere testes existentes nem fixe valores só para o teste passar.

## Pronto quando
- O novo teste falha antes da correção e passa depois.
- `python -m pytest` passa sem falhas (instale com `pip install -e ".[dev]"`, se preciso).

## Autonomia
Pode fazer sem perguntar: criar e editar testes, editar `src/fretes/frete.py`.
Pergunte antes de: definir o valor de tarifa da BA se ele não estiver no código, nos testes ou nos logs.
Pare e relate se: não reproduzir o erro; a causa estiver fora de `frete.py`; algum teste falhar por outro motivo.
Suposições: confirme: a BA deve ter frete calculado como as outras UFs, e não um erro mais claro de "UF não atendida"; confirme: o valor base da BA vem de você ou de uma fonte que o projeto já tenha (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5), como outras UFs ausentes.
```

## Resultado

### Resposta final

Eu não corrigi o erro ainda. A tarifa da BA não existe em nenhum lugar do projeto, e você pediu para perguntar antes de definir esse valor. Também não consegui rodar a suíte, porque o `python -m pytest` precisa da sua aprovação para executar.

**1. Causa raiz**
`TABELA` em `src/fretes/frete.py:3` só tem `{"SP": 10.0, "RJ": 12.5, "MG": 11.0}`. Como `calcula_frete` lê `TABELA[uf]` direto em `frete.py:6`, `"BA"` lança `KeyError`. A causa está dentro de `frete.py`.

**Onde procurei o valor da BA (não achei):**
- `frete.py`, `tests/test_frete.py`, `relatorio.py` e `pyproject.toml` não citam BA nem nenhuma tarifa além das três.
- `logs/app.log` tem 480 linhas, e todas são `INFO GET /fretes/calcular status=200`. Não há UF, erro nem valor.
- Sobre a sua segunda suposição: o projeto não tem uma fonte para o valor base da BA. Ele teria que vir de você.

**2. Correção mínima (aguardando o valor)**
Vou acrescentar `"BA": <valor>` em `TABELA`, sem outra mudança. Isso segue a sua primeira suposição: a BA tem frete calculado como as outras UFs, e não um erro de "UF não atendida".

**3. Teste de reprodução**
Adicionei `test_ba_calcula_frete` em `tests/test_frete.py`. Ele chama `calcula_frete("BA", 2)` e verifica se volta um `float`. Pelo código ele deve falhar com `KeyError: 'BA'`, mas ainda não vi essa falha, porque o pytest não rodou. Quando você me passar a tarifa, troco a verificação pelo valor exato (`valor + 4.0`).

**4. Pontos com o mesmo padrão ou que notei (fora do escopo, não mexi)**
- **Outras UFs:** faltam 23 das 27 UFs, contando a BA. Qualquer uma delas, ou uma UF em minúsculas como `"sp"`, lança o mesmo `KeyError`.
- **SQL com f-string:** a query do cupom em `frete.py:10` está aberta a SQL injection.
- **Cupom inexistente:** se o cupom não existir, `row` vem `None` e `row[0]` lança `TypeError` (`frete.py:11`). A conexão sqlite também nunca é fechada.
- **`relatorio.py:6`:** o `except:` sem tipo engole qualquer erro, e o arquivo é aberto sem `with`.
- **`relatorio.py:11`:** uma lista de pedidos vazia causa `ZeroDivisionError` no cálculo da média.

**Para seguir, preciso de duas coisas:**
1. O valor base do frete para a BA.
2. Sua aprovação para rodar `python -m pytest`, para mostrar o teste falhando antes da correção e passando depois.

Também preciso que você confirme que a BA deve ter frete calculado, e não um erro de "UF não atendida".

### Arquivos alterados (diff)

```diff
tests/test_frete.py | 4 ++++
 1 file changed, 4 insertions(+)

diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..efbf476 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -2,3 +2,7 @@ from fretes.frete import calcula_frete
 
 def test_sp():
     assert calcula_frete("SP", 1) == 12.0
+
+def test_ba_calcula_frete():
+    # Reproduz KeyError: 'BA'. Trocar pelo valor exato quando a tarifa da BA for definida.
+    assert isinstance(calcula_frete("BA", 2), float)
```
