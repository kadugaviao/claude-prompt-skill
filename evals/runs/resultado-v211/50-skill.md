# 50-skill

- pedido: `Objetivo: revisar o calcula_frete atras de problema de seguranca\nContexto: lib de frete da loja, python 3.12, cupom vem do usuario\nEscopo: so src/fretes/frete.py, nao mexe em codigo nem em teste\nFormato: tabela com linha, problema e como corrigir\nPronto quando: cada achado tiver a linha e um exemplo de entrada que quebra`
- exit: 0 · custo_usd: 0.2391

## Entrada

```
Revise o calcula_frete atrás de problema de segurança.

## Contexto
- Lib de frete da loja, Python 3.12 (`requires-python = ">=3.12"` no pyproject.toml); o cupom vem do usuário.
- `calcula_frete(uf, peso_kg, cupom=None)` ocupa as linhas 5–12 de src/fretes/frete.py e consulta a tabela `cupons` do arquivo `fretes.db` via `sqlite3`.
- Os testes ficam em tests/test_frete.py (pytest).

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Revise o calcula_frete atrás de problema de segurança. Reporte todos os achados, com severidade (crítico, alto, médio, baixo). Separe o que foi confirmado do que é só suspeita, e investigue antes de afirmar.
Fora do escopo: os outros arquivos do projeto, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não mexa em código nem em teste, porque a tarefa é só de leitura.
- Para comprovar uma entrada que quebra, execute a função só fora do repositório (ex.: num diretório temporário com um `fretes.db` de teste), porque o `sqlite3.connect("fretes.db")` cria o arquivo no diretório atual.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (valores concretos de `uf`, `peso_kg` e/ou `cupom`) e o que acontece com ela.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: `uf` e `peso_kg` também podem vir do usuário. Por isso, trate os três parâmetros como não confiáveis.
- confirme: "segurança" inclui entradas que causam erro não tratado ou um valor de frete errado, além de acesso indevido a dados.
- confirme: você pode executar a função fora do repositório para comprovar as entradas.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

## Resultado

### Resposta final

Não consegui executar a prova de conceito: os dois comandos que rodariam o script foram bloqueados, à espera da sua aprovação. O script ficou pronto em `/tmp/frete_review/poc.py`. Ele copia a função para `/tmp/frete_review/work`, cria lá um `fretes.db` de teste e testa todas as entradas abaixo, sem tocar no repositório. Por isso, **nenhum achado foi confirmado em execução**. Todos foram confirmados pela leitura do código e pelo comportamento conhecido do `sqlite3` e do Python 3.12. Os resultados esperados abaixo partem de um banco de teste `cupons(codigo, desconto)` com `SECRETO50=50` e `DEZ=10`, mais uma tabela `clientes`. Se aprovar `python3 -I /tmp/frete_review/poc.py`, eu confirmo tudo em execução.

Aceitei as três suposições: os três parâmetros vêm do usuário, "segurança" inclui erro não tratado e frete errado, e posso executar fora do repo.

## 1. Veredito
**PEDIR MUDANÇAS**: a linha 10 monta o SQL com f-string a partir do cupom do usuário, o que permite injeção de SQL e um desconto arbitrário, inclusive frete negativo.

## 2. Achados

| linha | severidade | problema | entrada que quebra | como corrigir |
|---|---|---|---|---|
| 10 | **crítico** | Injeção de SQL: `cupom` entra direto na query pela f-string | `("SP", 1, "x' UNION SELECT 1000 --")` → `12 - 1000` = **-988.0**, ou seja, frete negativo com desconto escolhido pelo atacante. `("SP", 1, "' OR 1=1 --")` → aplica o primeiro cupom da tabela sem saber o código: `12 - 50` = **-38.0** | Query parametrizada: `conn.execute("SELECT desconto FROM cupons WHERE codigo = ?", (cupom,))` |
| 10 | **alto** | A mesma injeção permite ler qualquer tabela do `fretes.db` às cegas. O oráculo é "devolve um valor" contra "dá TypeError" | `("SP", 1, "x' UNION SELECT 0 FROM clientes WHERE substr(cpf,1,1)='1' --")` → devolve `12.0` se a condição é verdadeira e dá `TypeError` (row `None`) se é falsa. Repetindo caractere a caractere, extrai CPFs, a estrutura em `sqlite_master` etc. | Mesma correção (parâmetro `?`) e, de preferência, abrir o banco só para leitura (`sqlite3.connect("file:fretes.db?mode=ro", uri=True)`) |
| 11 | **alto** | Não há limite para o desconto, que pode passar do total. Também não há verificação de sinal: um desconto negativo ou infinito no banco, ou injetado, passa direto | `("SP", 1, "SECRETO50")` → `12 - 50` = **-38.0**. Injeção `"x' UNION SELECT 1e308*10 --"` → **-inf** | `total = max(total - desconto, 0)` e validar `desconto >= 0` e finito |
| 11 | médio | Cupom inexistente → `row` é `None` → `TypeError` não tratado (erro 500 e exceção exposta) | `("SP", 1, "NAOEXISTE")` → `TypeError: 'NoneType' object is not subscriptable`. `("SP", 1, "O'Brien")` → `sqlite3.OperationalError` (erro de sintaxe, outro sintoma da linha 10) | `if row is None: raise CupomInvalido(...)` ou ignorar o cupom de forma explícita |
| 7 | **alto** | `peso_kg` não é validado: peso negativo reduz o frete e pode deixá-lo negativo | `("SP", -100)` → `10 + (-200)` = **-190.0**. `("SP", float("nan"))` → `nan`. `("SP", float("inf"))` → `inf` | Converter e validar: `peso = float(peso_kg)`, exigir `math.isfinite(peso) and 0 < peso <= LIMITE` |
| 7 | baixo | Tipo errado gera erro não tratado | `("SP", "5")` → `"5"*2 = "55"`, depois `10.0 + "55"` → `TypeError`. `("SP", True)` → aceito como 1 kg = `12.0` | Validação de tipo (rejeitar `bool` e `str`, ou converter de forma explícita) |
| 6 | médio | UF desconhecida ou em minúsculas → `KeyError` não tratado | `("sp", 1)` → `KeyError: 'sp'`. `("XX", 1)` → `KeyError`. `(["SP"], 1)` → `TypeError: unhashable type` | `uf = str(uf).strip().upper()` e `if uf not in TABELA: raise UFInvalida(...)` |
| 9 | médio | Caminho relativo: em outro diretório de trabalho, `connect` cria um `fretes.db` vazio e a query falha | Rodar de outro cwd com `("SP", 1, "DEZ")` → cria `fretes.db` vazio e dá `OperationalError: no such table: cupons` (também expõe o nome da tabela) | Caminho absoluto via configuração ou `Path(__file__)`, mais `mode=ro` (que falha em vez de criar o arquivo) |
| 9–11 | baixo | A conexão nunca é fechada (vaza um descritor de arquivo por chamada com cupom). Sob carga, chamadas com cupom podem esgotar os descritores | Muitas chamadas `("SP", 1, "DEZ")` em sequência | `with contextlib.closing(sqlite3.connect(...)) as conn:` |
| 8 | baixo | Teste de verdade em vez de `is not None`: cupons "falsy" são ignorados em silêncio | `("SP", 1, 0)` ou `("SP", 1, "")` → sem desconto e sem erro. Não é explorável, mas esconde entrada inválida | `if cupom is not None:` mais validação de formato (ex.: `re.fullmatch(r"[A-Z0-9]{1,20}", cupom)`) |

Observação sobre a linha 10: o `sqlite3` do Python rejeita várias instruções num único `execute` (`ProgrammingError: You can only execute one statement at a time`), e `load_extension` vem desabilitado por padrão. Por isso, `"x'; DROP TABLE cupons; --"` **não** deve apagar a tabela. A injeção fica limitada a leitura e manipulação do desconto, o que já é crítico.

## 3. Suspeitas não confirmadas
1. **Cupom sem validade nem limite de uso**: a query não filtra `ativo` ou `expira_em`, nem conta usos. Se a tabela real tiver essas colunas, cupons vencidos ou esgotados são aceitos. Não vi o schema real (fora do escopo).
2. **Vazamento de dados por mensagem de erro**: se quem chama devolve `str(exc)` ao cliente, as mensagens de `OperationalError` expõem nomes de tabelas e colunas. Depende do código que chama.
3. **`float` para dinheiro**: `round(total, 2)` com `float` pode gerar centavos errados em casos de borda (ex.: `x.xx5`). O efeito é pequeno, mas o ideal é `Decimal`.
4. **Ordem do `' OR 1=1 --`**: sem `ORDER BY`, o cupom aplicado é o primeiro que o SQLite devolver (normalmente o de menor rowid). No banco real, pode ser o de maior desconto.
5. **`round(-0.0)`**: a combinação peso e desconto pode resultar em `-0.0`, o que pode confundir quem compara ou exibe o valor. Não verifiquei.

Não alterei código nem testes.

### Arquivos alterados (diff)

```diff
(nenhum)
```
