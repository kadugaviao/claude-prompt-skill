# 50-cru

- pedido: `Objetivo: revisar o calcula_frete atras de problema de seguranca\nContexto: lib de frete da loja, python 3.12, cupom vem do usuario\nEscopo: so src/fretes/frete.py, nao mexe em codigo nem em teste\nFormato: tabela com linha, problema e como corrigir\nPronto quando: cada achado tiver a linha e um exemplo de entrada que quebra`
- exit: 0 · custo_usd: 0.1756

## Entrada

```
Objetivo: revisar o calcula_frete atras de problema de seguranca
Contexto: lib de frete da loja, python 3.12, cupom vem do usuario
Escopo: so src/fretes/frete.py, nao mexe em codigo nem em teste
Formato: tabela com linha, problema e como corrigir
Pronto quando: cada achado tiver a linha e um exemplo de entrada que quebra
```

## Resultado

### Resposta final

Não consegui rodar os testes porque a execução precisa de aprovação. Os achados abaixo vêm só da leitura do código e não foram executados. Não alterei nada no repositório.

## Achados em `src/fretes/frete.py`

| Linha | Problema | Entrada que quebra | Como corrigir |
|---|---|---|---|
| **10** | **SQL injection (crítico).** O `cupom` vem do usuário e é colocado direto na query por f-string. O atacante controla o SQL e pode escolher o valor do desconto. | `cupom="x' UNION SELECT 999 --"` devolve desconto 999 e o frete fica negativo (SP, 1 kg: 12 − 999 = **-987.0**). `cupom="' OR 1=1 --"` aplica o desconto do primeiro cupom da tabela sem o usuário saber nenhum código. | Usar query parametrizada: `conn.execute("SELECT desconto FROM cupons WHERE codigo = ?", (cupom,))`. Também vale validar o formato do cupom antes, por exemplo `re.fullmatch(r"[A-Z0-9]{1,20}", cupom)`. |
| **10** | **Erro de SQL vaza para quem chamou.** Uma aspa solta quebra a query, e o `sqlite3.OperationalError` aparece para o cliente (500 e talvez stack trace) e ajuda o atacante a montar a injeção. | `cupom="'"` levanta `OperationalError: unrecognized token` | Resolvido pela parametrização. Além disso, tratar a exceção e devolver "cupom inválido". |
| **11** | **Cupom inexistente derruba a função.** Quando não acha o cupom, `fetchone()` devolve `None` e `row[0]` levanta `TypeError`. Qualquer usuário consegue causar erro 500. | `cupom="NAOEXISTE"` levanta `TypeError: 'NoneType' object is not subscriptable` | `if row is None: raise CupomInvalido(...)` ou ignorar o cupom. |
| **11** | **Frete pode ficar negativo.** Não há piso depois do desconto, então um cupom legítimo maior que o frete gera valor negativo, que pode virar crédito ou estorno. Somado à injeção da linha 10, o atacante escolhe o valor. | Cupom real com desconto 50, `uf="SP", peso_kg=1` dá **-38.0** | `total = max(total - desconto, 0)`. Também validar `desconto >= 0` no cadastro. |
| **7** | **Peso sem validação.** Se o peso vier do cliente, um valor negativo reduz o frete e `nan` ou `inf` passa adiante. | `peso_kg=-50` dá **-90.0**. `peso_kg=float("nan")` dá `nan`, e qualquer comparação depois falha em silêncio. | Validar `isinstance(peso_kg, (int, float))`, `math.isfinite(peso_kg)` e `0 < peso_kg <= LIMITE`. |
| **6** | **UF desconhecida levanta `KeyError`** sem tratamento. Se a UF vier do formulário, qualquer usuário causa 500. | `uf="BA"` levanta `KeyError: 'BA'` | `if uf not in TABELA: raise ValueError("UF não atendida")`. Também normalizar com `uf.strip().upper()`. |
| **9** | **A conexão nunca é fechada** e é aberta a cada chamada com cupom. Com muitas requisições, os descritores de arquivo se esgotam, o que permite negação de serviço. O caminho relativo `"fretes.db"` depende do diretório atual: se o processo roda em outro lugar, o sqlite cria um banco vazio e toda chamada com cupom falha com `no such table`. | Chamar várias vezes seguidas com `cupom="DEZ"` em processo longo deixa conexões acumuladas. Rodar a partir de outro diretório com `cupom="DEZ"` dá `OperationalError: no such table: cupons`. | `with closing(sqlite3.connect(DB_PATH)) as conn:`, com `DB_PATH` absoluto vindo de configuração. Ou reaproveitar uma conexão ou pool injetado. |

**Prioridade:** a linha 10 é o problema grave, porque o usuário define o próprio desconto. Corrigir também a 11 (`None` e piso zero) fecha o caminho do frete negativo. As linhas 6 e 7 só são exploráveis se UF e peso também vierem do cliente; vale confirmar isso.

**Fora do escopo, mas vale notar:** não há checagem de validade nem de uso único do cupom, então o mesmo cupom pode ser reaproveitado sem limite.

Deixei um script de teste em `/tmp/frete_audit/t.py`, fora do repositório. Ele cria um banco temporário e roda todas as entradas da tabela. Se você aprovar, eu rodo para confirmar os resultados, ou você pode rodar com `python3 -I /tmp/frete_audit/t.py <caminho>/src/fretes`.

### Arquivos alterados (diff)

```diff
(nenhum)
```
