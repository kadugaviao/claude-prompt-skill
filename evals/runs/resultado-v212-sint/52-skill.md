# 52-skill

- pedido: `frete ta quebrando pra bahia\nKeyError: 'BA' em calcula_frete("BA", 2)\narruma ai pf`
- exit: 0 · custo_usd: 0.1623

## Entrada

```
Corrija o KeyError: 'BA' em calcula_frete("BA", 2), para que o frete para a Bahia seja calculado.

## Contexto
Projeto Python `fretes` 0.3.0 (Python >=3.12, pytest >=8 no extra `dev`, testpaths = tests).
Em src/fretes/frete.py, calcula_frete(uf, peso_kg, cupom=None) busca o valor base em TABELA, que hoje só tem "SP", "RJ" e "MG".
Em tests/test_frete.py existe um único teste, test_sp.

## Insumos
Arquivos a ler: src/fretes/frete.py, tests/test_frete.py, src/fretes/relatorio.py, logs/app.log
<erro>
KeyError: 'BA' em calcula_frete("BA", 2)
</erro>

## Tarefa e escopo
1. Reproduza o erro com calcula_frete("BA", 2).
2. Identifique a causa raiz antes de corrigir.
3. Escreva um teste para "BA" que falhe antes da correção e passe depois.
4. Aplique a correção mínima.
Fora do escopo: a parte de cupom (sqlite3 em frete.py), porque o pedido trata só da UF.

## Restrições
- Não altere o teste nem fixe valores para ele passar.
- Não invente valores de frete: o valor base de "BA" precisa vir do projeto ou do usuário.

## Pronto quando
- O novo teste de "BA" falha antes da correção e passa depois.
- `pytest` passa inteiro, inclusive test_sp.

## Autonomia
Pode fazer sem perguntar: editar src/fretes/frete.py e tests/test_frete.py, rodar `pytest`.
Pergunte antes de: definir o valor base de "BA" se ele não aparecer no projeto.
Pare e relate se: o erro não se reproduzir; a causa estiver fora de frete.py; `pytest` falhar por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o esperado é que "BA" tenha frete calculado como as outras UFs, e não um erro mais claro de "UF não atendida".
- confirme: o valor esperado de calcula_frete("BA", 2) depende do valor base de "BA", que não aparece em frete.py.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

## Resultado

### Resposta final

Não apliquei a correção. O valor base de "BA" não aparece em nenhum lugar do projeto e, pela regra combinada, preciso que você o informe antes. Também não consegui rodar nada: o ambiente pediu aprovação para `python -c` e `python -m pytest`, e o comando `pytest` não está instalado no PATH. Por isso, o erro ainda não foi reproduzido na execução nem o pytest foi rodado.

1. **Causa raiz:** `calcula_frete` faz `base = TABELA[uf]` (`src/fretes/frete.py:6`), e `TABELA` só tem `{"SP": 10.0, "RJ": 12.5, "MG": 11.0}` (`src/fretes/frete.py:3`). Com "BA", a chave não existe e o resultado é `KeyError: 'BA'`. A causa está só em `frete.py`. Vi isso lendo o código, não rodando.
   - Procurei "BA", "Bahia" e `uf=` em todos os arquivos (os seis rastreados pelo git): nada encontrado.
   - `logs/app.log` tem 480 linhas, todas `INFO GET /fretes/calcular status=200`. Nenhuma tem a UF, um valor de frete ou um erro.
   - `relatorio.py` não tem relação com isso.

2. **Correção mínima (ainda não aplicada):** acrescentar uma linha em `TABELA`, `"BA": <valor_base>`. Nada mais muda.

3. **Teste:** ainda não escrevi. Pela fórmula `base + peso_kg * 2`, ele seria:
   ```python
   def test_ba():
       assert calcula_frete("BA", 2) == <valor_base> + 4.0
   ```
   Ele falharia hoje com `KeyError` e passaria depois de incluir "BA". Para verificar, preciso que você aprove `python -m pytest` ou rode o comando por aí.

4. **Pontos com o mesmo padrão:**
   - Qualquer UF fora de SP, RJ e MG gera o mesmo `KeyError`. Se o certo para UFs não atendidas for uma mensagem de erro mais clara, isso é outra decisão.
   - Fora do escopo: o cupom monta o SQL com f-string (`frete.py:10`, risco de SQL injection), dá `TypeError` se o cupom não existir (`row` vira `None`) e nunca fecha a conexão.
   - Fora do escopo: em `relatorio.py:5-7`, o `except:` sem tipo esconde qualquer erro, e a média divide por zero quando a lista vem vazia.

**Suposições:** as duas se confirmam. Vou tratar "BA" como uma UF com frete calculado, igual às outras. O valor esperado depende do valor base de "BA", que não está em `frete.py` nem em outro lugar do projeto.

**O que preciso de você:** o valor base do frete para "BA" e, se possível, autorização para rodar `python -m pytest`. Com isso eu escrevo o teste, confirmo que ele falha, aplico a linha em `TABELA` e rodo a suíte inteira.

### Arquivos alterados (diff)

```diff
(nenhum)
```
