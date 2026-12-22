**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`; o total é `TABELA[uf] + peso_kg * 2`, menos o desconto fixo do cupom (lido do SQLite `fretes.db`), com `round(total, 2)` no retorno.
- Teste existente: `tests/test_frete.py` chama `calcula_frete("SP", 1)` e espera `12.0`.
- `src/fretes/relatorio.py` não chama `calcula_frete`.
- Projeto Python >=3.12, pytest>=8 em `[project.optional-dependencies].dev`, `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `pyproject.toml`

## Tarefa e escopo
1. Acrescente o parâmetro de desconto percentual como argumento opcional, depois de `cupom`, com valor padrão que não muda o resultado de quem chama hoje.
2. Aplique o percentual ao total e mantenha o arredondamento com `round(..., 2)`.
3. Rejeite percentuais fora da faixa válida com `ValueError`.
4. Acrescente testes em `tests/test_frete.py` para: sem desconto, desconto válido, desconto combinado com cupom e valor inválido.
Fora do escopo: a consulta SQL do cupom montada com f-string e a conexão aberta a cada chamada, porque o pedido trata só do desconto percentual.

## Restrições
- Não altere a ordem nem o significado de `uf`, `peso_kg` e `cupom`, porque chamadas posicionais existentes dependem deles.
- Não edite as asserções dos testes existentes.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, incluindo `calcula_frete("SP", 1) == 12.0` sem alterações.
- Os novos testes cobrem os quatro casos do passo 4 e passam.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Pergunte antes de: adicionar dependências ou alterar o `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, em pontos percentuais (10 = 10%), padrão `0`.
- confirme: faixa válida de 0 a 100, inclusive.
- confirme: com cupom, o percentual incide sobre o total já descontado do cupom.
- confirme: o teste de cupom usa mock ou um banco temporário, sem tocar o `fretes.db` real.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Acrescentei o comportamento que o pedido não define: nome do parâmetro, faixa válida e ordem em relação ao cupom. Ficaram como "confirme:" nas Suposições.
- "Sem quebrar os testes" virou um critério que dá para conferir: o `pytest` passa, o teste atual continua igual e entram testes novos.
- Deixei fora do escopo a consulta SQL do cupom, que hoje é montada com f-string e fica vulnerável a SQL injection.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
