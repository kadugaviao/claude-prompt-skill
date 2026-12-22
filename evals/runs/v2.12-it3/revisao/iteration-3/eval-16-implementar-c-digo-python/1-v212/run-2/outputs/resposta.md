**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto em valor do cupom (lido de `fretes.db` via sqlite3) e retorna `round(total, 2)`.
- Teste atual: `tests/test_frete.py::test_sp` chama `calcula_frete("SP", 1)` só com argumentos posicionais e espera `12.0`.
- Projeto Python >=3.12, pytest configurado em `pyproject.toml` (`testpaths = ["tests"]`).

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (confira se chama `calcula_frete`).

## Tarefa e escopo
1. Acrescente o parâmetro `desconto_pct` ao fim da assinatura, com padrão que não altera o resultado de hoje.
2. Aplique o percentual sobre o total antes do `round`.
3. Adicione testes em `tests/test_frete.py` para: sem desconto (igual a hoje), com desconto (ex.: `calcula_frete("SP", 1, desconto_pct=10) == 10.8`), desconto 0, desconto 100 e valor inválido.
Fora do escopo: mudar a lógica e a query do cupom e a `TABELA`, porque o pedido é só o desconto percentual.

## Restrições
- Mantenha posição e padrão de `uf`, `peso_kg` e `cupom`, porque o teste existente e outros chamadores usam a assinatura atual.
- Não altere `test_sp`.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, com `test_sp` sem alteração e os testes novos incluídos.
- Chamadas sem `desconto_pct` retornam o mesmo valor de antes.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, padrão `0`, valor em pontos percentuais (10 = 10%).
- confirme: o percentual é aplicado depois do desconto do cupom (sobre o total já com o cupom).
- confirme: valor fora de 0–100 levanta `ValueError`.
- confirme: os testes novos não usam cupom, porque o cupom depende de `fretes.db`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Pus no prompt o que li no código (assinatura atual, o `test_sp` posicional e o comando `pytest`) e defini o que conta como "sem quebrar os testes": manter a assinatura e não mexer no `test_sp`.
- Ficaram em Suposições, para você confirmar: o nome e o padrão do parâmetro, a ordem em relação ao cupom e a validação de 0 a 100.
- Notei que a query do cupom monta o SQL com f-string direto do código do cupom, o que abre espaço para SQL injection. Deixei isso fora do escopo; fica melhor numa tarefa separada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
