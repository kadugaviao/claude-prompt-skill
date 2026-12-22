# 50-skill

- pedido: `Objetivo: revisar o calcula_frete atras de problema de seguranca\nContexto: lib de frete da loja, python 3.12, cupom vem do usuario\nEscopo: so src/fretes/frete.py, nao mexe em codigo nem em teste\nFormato: tabela com linha, problema e como corrigir\nPronto quando: cada achado tiver a linha e um exemplo de entrada que quebra`
- exit: 0 · custo_usd: 0.2583

## Entrada

```
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject: requires-python >=3.12, pytest>=8 em dev). O cupom vem do usuário.
src/fretes/frete.py tem 12 linhas: uma TABELA de UFs (SP, RJ, MG) e calcula_frete(uf, peso_kg, cupom=None), que abre sqlite3.connect("fretes.db") com caminho relativo ao diretório atual quando há cupom.

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Analise cada linha de calcula_frete e cada parâmetro (uf, peso_kg, cupom), tratando como hostil toda entrada que possa vir do usuário. Investigue antes de afirmar e separe o que você confirmou do que é suspeita.
Fora do escopo: src/fretes/relatorio.py, tests/ e o resto do projeto, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não altere código nem teste.
- Se rodar código para confirmar um achado, rode num diretório temporário com um fretes.db descartável, porque calcula_frete abre fretes.db relativo ao diretório atual.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (valores concretos de uf, peso_kg e/ou cupom).

## Autonomia
Suposições: o cupom é o único parâmetro que você sabe com certeza que vem do usuário; confirme: uf e peso_kg também podem vir do usuário (ex.: formulário de checkout). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | exemplo de entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5), com a linha.
```

## Resultado

### Resposta final

Não consegui rodar nada: o ambiente recusou todas as tentativas (heredoc, script em `/tmp`, `python3 -c`). Então os achados abaixo vêm só da leitura das 12 linhas de `src/fretes/frete.py`, que li inteiras. Nenhum código nem teste foi alterado.

Para separar os níveis de certeza:
- **Confirmado na leitura:** o comportamento depende só da semântica do Python e do `sqlite3`, que é determinística.
- **Não executado:** nenhum exemplo foi testado de fato.
- **Suspeita:** depende de algo fora deste arquivo, como o schema do banco ou quem chama a função.

## Sobre as suposições
- **`cupom` vem do usuário:** mantenho, como você informou.
- **`uf` e `peso_kg` vêm do usuário:** não consigo confirmar só por `frete.py`. Os chamadores estão fora do escopo e não os li. Mas a função não valida nada nesses dois parâmetros, então tratei os dois como hostis. Um detalhe: se `peso_kg` vier de formulário, alguém vai converter com `float(...)`. Essa conversão aceita `"-100"`, `"nan"` e `"inf"`, então os casos da linha 7 são realistas.

## 1. Achados

| linha | severidade | problema | exemplo de entrada que quebra | como corrigir |
|---|---|---|---|---|
| 10 | **crítico** | SQL injection: `cupom` é interpolado direto na query com f-string. Com isso dá para escolher o desconto, aplicar um cupom que não se conhece e ler dados do banco por inferência (blind boolean). Um `DROP` via `;` não passa, porque `execute()` roda um único statement e levanta `ProgrammingError`. A leitura e a manipulação do resultado continuam possíveis. | `uf="SP", peso_kg=1, cupom="x' UNION SELECT 9999 --"` → `row[0]=9999`, frete `= 12 - 9999 = -9987.0`. `cupom="x' OR '1'='1"` aplica o desconto do primeiro cupom da tabela sem saber o código. `cupom="x' UNION SELECT CASE WHEN substr((SELECT codigo FROM cupons LIMIT 1),1,1)='V' THEN 1 ELSE 0 END --"` revela os códigos de cupom caractere por caractere. | Usar query parametrizada: `conn.execute("SELECT desconto FROM cupons WHERE codigo = ?", (cupom,))`. Validar também o formato do cupom, por exemplo `re.fullmatch(r"[A-Z0-9]{1,20}", cupom)`. |
| 7 | **alto** | `peso_kg` não é validado. Peso negativo reduz o frete ou deixa negativo. `nan` e `inf` passam e saem pelo `round` sem exceção, propagando um valor inválido. | `uf="SP", peso_kg=-100` → `10 + (-200) = -190.0`. `peso_kg=float("nan")` → `nan`. `peso_kg=float("inf")` → `inf`. | Validar antes de calcular: `if not isinstance(peso_kg, (int, float)) or isinstance(peso_kg, bool) or not math.isfinite(peso_kg) or not (0 < peso_kg <= PESO_MAX): raise ValueError`. |
| 11 | **alto** | Não há piso para o total: o desconto é subtraído sem limite, então o frete pode ficar negativo mesmo com um cupom legítimo. Somado à linha 10, o atacante escolhe o valor. | Com um cupom real `VIP` de desconto 500: `uf="SP", peso_kg=0, cupom="VIP"` → `-490.0`. | `total = max(0.0, total - desconto)`. Validar também que `desconto` é numérico e `>= 0`. |
| 11 | **médio** | Quando o cupom não existe, `fetchone()` retorna `None` e `row[0]` levanta `TypeError` (vira erro 500). Isso também dá um oráculo: "erro" significa cupom inválido, "preço" significa cupom válido. Isso facilita enumerar cupons. | `uf="SP", peso_kg=1, cupom="NAOEXISTE"` → `TypeError: 'NoneType' object is not subscriptable`. | `if row is None: raise CupomInvalido(...)` com uma exceção de domínio tratada pelo chamador, ou ignorar o cupom de forma explícita. |
| 10 | **médio** | Uma aspa no cupom quebra o SQL e gera `sqlite3.OperationalError`. Se a exceção chegar ao cliente, revela detalhes da query. É o mesmo defeito da linha 10, visto como disponibilidade e vazamento de informação. | `cupom="a'b"` → `OperationalError` (erro de sintaxe). | Já resolvido pela parametrização. Além disso, não expor exceções do banco ao usuário. |
| 9 | **baixo** | A conexão nunca é fechada, o que vaza descritores de arquivo sob carga. Isso facilita DoS com muitas requisições usando cupom. O caminho `"fretes.db"` é relativo ao diretório atual: se o processo roda em outro diretório, `connect` cria um banco vazio e a query falha com "no such table". | Muitas chamadas com `cupom="PROMO10"` em loop acumulam conexões abertas. Rodar com CWD diferente do esperado e `cupom="PROMO10"` → `OperationalError: no such table: cupons`. | `with closing(sqlite3.connect(DB_PATH)) as conn:` com um caminho absoluto configurado. Pode-se usar `sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)` para abrir só leitura e não criar o arquivo. |
| 6 | **baixo** | `uf` não é validado: um valor fora da tabela ou de tipo não-hashable levanta exceção não tratada (erro 500). Não manipula preço. | `uf="XX"` → `KeyError`. `uf="sp"` → `KeyError`. `uf=["SP"]` → `TypeError: unhashable type`. | `uf = str(uf).strip().upper()`. `if uf not in TABELA: raise ValueError("UF não atendida")`. |

## 2. Suspeitas não confirmadas
1. **Linha 11:** não conheço o schema de `cupons`. Se `desconto` for percentual, ou puder ser `NULL`, a subtração está semanticamente errada ou levanta `TypeError`. Também não sei se existe validade ou limite de uso do cupom. A função não verifica nenhum dos dois, o que permitiria reusar cupom vencido.
2. **Linha 7:** se o chamador não converte `peso_kg` e repassa o texto do formulário, `"1" * 2` vira `"11"` e a soma levanta `TypeError`. Isso não é exploração, mas não sei como o chamador converte.
3. **Linha 7:** `peso_kg=True` vale 1 e é aceito em silêncio, porque `bool` é subclasse de `int`. Só é relevante se o chamador repassar JSON sem checar tipo.
4. **Linha 9:** se um atacante influenciar o diretório de trabalho do processo, ou plantar um `fretes.db` nele, controla a tabela de descontos. Isso depende do deploy, que não vi.
5. **Linha 12:** cálculo monetário em `float` com `round` gera erros de arredondamento acumulados. É mais uma questão de exatidão do que de segurança. Usar `Decimal` resolve.

Para confirmar os exemplos, aprove a execução do script. Ele copia `frete.py` para um diretório temporário, cria um `fretes.db` descartável com dois cupons, roda os casos da tabela e apaga tudo no final.

### Arquivos alterados (diff)

```diff
(nenhum)
```
