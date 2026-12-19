**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Projeto `fretes` 0.3.0, Python >=3.12, pytest >=8 (extra `dev`), `testpaths = ["tests"]`.
- Assinatura atual: `def calcula_frete(uf, peso_kg, cupom=None)`. Hoje ela calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto fixo do cupom (lido de `fretes.db`) se houver cupom, e retorna `round(total, 2)`.
- O único teste é `tests/test_frete.py::test_sp`, que chama `calcula_frete("SP", 1)` e espera `12.0`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (confira se chama `calcula_frete`).

## Tarefa e escopo
1. Acrescente o parâmetro opcional `desconto_pct` ao fim da assinatura, com padrão que não altere o resultado atual, para que chamadas existentes (posicionais ou nomeadas) continuem funcionando.
2. Aplique o percentual sobre o total e mantenha o arredondamento final em 2 casas.
3. Acrescente testes em `tests/test_frete.py`: com desconto, sem desconto (padrão) e valor fora da faixa permitida.
Fora do escopo: a consulta SQL do cupom e o acesso a `fretes.db`. Não mexa neles; se notar problemas, cite em Riscos.

## Restrições
- Não altere `test_sp` nem o valor esperado dele.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Os testes novos não podem depender de `fretes.db`; use o caminho sem cupom.

## Pronto quando
- `pytest` passa, com `test_sp` inalterado e os testes novos incluídos.
- `calcula_frete("SP", 1)` continua retornando `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Pergunte antes de: adicionar dependência ou mudar a assinatura além de acrescentar o novo parâmetro.
Suposições (diga se alguma estiver errada):
- confirme: o nome é `desconto_pct`, com padrão `0`.
- confirme: o valor vem em pontos percentuais (`10` = 10%), não em fração (`0.10`).
- confirme: o percentual é aplicado depois de subtrair o cupom.
- confirme: valores fora de 0–100 levantam `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Escolhi um nome, uma escala e uma ordem de aplicação (depois do cupom) para o desconto e deixei cada um marcado com "confirme:" em Suposições.
- Defini o que é "sem quebrar os testes": `test_sp` fica intocado e `pytest` passa com os testes novos.
- Deixei a consulta SQL do cupom fora do escopo. Ela monta o SQL com f-string direto do valor do cupom, o que permite injeção de SQL, mas corrigir isso não foi pedido.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
