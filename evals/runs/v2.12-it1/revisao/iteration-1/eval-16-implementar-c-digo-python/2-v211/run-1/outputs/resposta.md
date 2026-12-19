**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual em `calcula_frete` (`src/fretes/frete.py`) sem quebrar os testes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto fixo do cupom (lido de `fretes.db` via sqlite3) e retorna `round(total, 2)`.
- Teste existente: `tests/test_frete.py::test_sp` espera `calcula_frete("SP", 1) == 12.0`.
- Projeto Python >=3.12, pytest >=8 no extra `dev`, `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para conferir se há chamadas a `calcula_frete`).

## Tarefa e escopo
1. Acrescente o parâmetro opcional `desconto_pct`, depois de `cupom`, com valor padrão que não muda o resultado das chamadas atuais.
2. Aplique o percentual sobre o total já descontado do cupom, antes do `round`.
3. Valide o valor: fora de 0–100 levanta `ValueError`.
4. Adicione testes em `tests/test_frete.py` para: desconto aplicado (ex.: `calcula_frete("SP", 1, desconto_pct=10) == 10.8`), desconto 0 e valor inválido. Use casos sem `cupom`, porque o caminho do cupom depende de `fretes.db`.
Fora do escopo: a consulta SQL do cupom montada com f-string. Registre em Riscos, sem corrigir.

## Restrições
- Mantenha a ordem e os defaults dos parâmetros existentes, porque há chamadas posicionais como `calcula_frete("SP", 1)`.
- Não altere `test_sp`.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, incluindo `test_sp` sem alteração e os testes novos.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, recebendo número de 0 a 100 (10 = 10%), não fração de 0 a 1.
- confirme: o percentual vale sobre o total depois do cupom, não antes.
- confirme: valor fora de 0–100 levanta `ValueError`, em vez de ser limitado à faixa.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Acrescentei a assinatura atual e o teste existente, e pus o nome do parâmetro, a escala (0–100), a ordem em relação ao cupom e a validação como suposições para você confirmar.
- Defini "sem quebrar os testes" como: `pytest` passa sem mexer em `test_sp`, e a função ganha testes novos para o desconto.
- Deixei a SQL do cupom montada com f-string (risco de injeção) fora do escopo. Ela só aparece como risco na resposta.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
