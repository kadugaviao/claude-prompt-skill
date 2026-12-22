**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `def calcula_frete(uf, peso_kg, cupom=None)`. O total é `TABELA[uf] + peso_kg * 2`. Se houver `cupom`, subtrai um valor fixo lido do SQLite (`fretes.db`, tabela `cupons`). O retorno é `round(total, 2)`.
- Único teste: `tests/test_frete.py::test_sp`, que chama `calcula_frete("SP", 1)` e espera `12.0`.
- Projeto Python >=3.12, pytest >=8 no extra `dev`, `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para confirmar se chama `calcula_frete`).

## Tarefa e escopo
1. Acrescente à assinatura um parâmetro opcional de desconto percentual, com default que não muda o resultado das chamadas atuais.
2. Aplique o desconto ao total antes do `round`.
3. Acrescente testes em `tests/test_frete.py` para: sem desconto (resultado igual ao de hoje), com desconto válido, desconto combinado com cupom (se der para testar sem `fretes.db`, por exemplo com monkeypatch) e valor inválido.
Fora do escopo: refatorar a consulta de cupom e o acesso ao SQLite, porque o pedido é só o desconto.

## Restrições
- Não altere nem apague `test_sp`.
- Mantenha posição e nome de `uf`, `peso_kg` e `cupom`, para que as chamadas atuais continuem funcionando.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Não adicione dependências.

## Pronto quando
- `pytest` passa, com `test_sp` inalterado e os testes novos passando.
- `calcula_frete("SP", 1)` continua retornando `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`. · Pergunte antes de: mexer em outros arquivos, criar ou alterar `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: o nome do parâmetro é `desconto_pct`, só keyword, com default `0`, em pontos percentuais (10 = 10%).
- confirme: o desconto incide sobre o total depois de subtrair o cupom.
- confirme: valor fora de 0–100 levanta `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Acrescentei o que as leituras mostraram: a assinatura atual, o único teste (`test_sp` == `12.0`) e o comando `pytest`. "Sem quebrar os testes" virou critério verificável.
- O nome do parâmetro, a ordem em relação ao cupom e a validação ficaram em Suposições, para você confirmar.
- Deixei de fora do escopo a consulta de cupom. Ela monta o SQL com f-string usando `cupom` direto, o que permite SQL injection. Isso é um problema que já existia e merece uma tarefa à parte.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
