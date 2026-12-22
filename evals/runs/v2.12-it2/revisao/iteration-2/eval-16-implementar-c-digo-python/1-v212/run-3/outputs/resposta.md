**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Projeto `fretes` 0.3.0, Python >=3.12, pytest >=8 (extra `dev`), layout `src/`, testes em `tests/`.
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto fixo do cupom (lido do SQLite `fretes.db`) e retorna `round(total, 2)`.
- Único chamador hoje: `tests/test_frete.py` (`test_sp`: `calcula_frete("SP", 1) == 12.0`).

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para ver se usa o cálculo de frete por outro caminho).

## Tarefa e escopo
1. Acrescente o parâmetro opcional `desconto_pct` ao final da assinatura, com padrão que não altere o resultado atual, para que as chamadas existentes continuem iguais.
2. Aplique o percentual sobre o total e mantenha o arredondamento final em 2 casas.
3. Adicione testes em `tests/test_frete.py` para: sem desconto (resultado igual ao atual), com desconto (ex.: 10%), combinado com cupom (se der para testar sem o banco real) e valor inválido.
Fora do escopo: a consulta de cupom (SQL montado com f-string e conexão sem fechar). Não mexa nela agora; cite em Riscos.

## Restrições
- Não altere `test_sp` nem as asserções existentes, porque o pedido é não quebrar os testes.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Não adicione dependências.

## Pronto quando
- `pytest` passa (se o import de `fretes` falhar por causa do layout `src/`, rode `pip install -e ".[dev]"` ou `PYTHONPATH=src pytest`), com `test_sp` intacto e os novos testes passando.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar os testes · Pergunte antes de: alterar a lógica do cupom ou o banco `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, padrão `0`.
- confirme: escala de 0 a 100 (`10` = 10%), e não fração (`0.10`).
- confirme: o percentual vale depois do cupom (cupom primeiro, percentual sobre o que sobra).
- confirme: valores fora de 0–100 lançam `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Defini nome, padrão, escala (0–100), ordem em relação ao cupom e validação como suposições para você confirmar.
- "Sem quebrar os testes" virou critério: `test_sp` fica intacto e `pytest` precisa passar, com testes novos para o desconto.
- Deixei a consulta SQL do cupom fora do escopo. Ela monta o SQL com f-string (risco de injeção), e o prompt pede que isso seja citado nos riscos.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
