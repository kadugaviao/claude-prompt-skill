**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Projeto Python >=3.12, pytest >=8 (extra `dev`), `testpaths = ["tests"]`.
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto em valor fixo do cupom (lido de `fretes.db`) e devolve `round(total, 2)`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (confira se chama `calcula_frete`).

## Tarefa e escopo
1. Acrescente o parâmetro opcional `desconto_pct` com valor padrão que não muda o resultado de hoje, para que as chamadas atuais continuem iguais.
2. Aplique o percentual ao total e mantenha o arredondamento final em 2 casas.
3. Rejeite valores fora de 0–100 com `ValueError`.
4. Adicione testes em `tests/test_frete.py` para: sem desconto (resultado igual ao atual), desconto válido, combinação com `cupom` e valor inválido.
Fora do escopo: a consulta SQL do cupom e a conexão com `fretes.db`. Se notar algum problema nelas, cite em Riscos sem corrigir.

## Restrições
- Não altere os testes existentes, porque o pedido é não quebrá-los.
- Mantenha a ordem dos parâmetros atuais (`uf, peso_kg, cupom`), para não quebrar chamadas posicionais.
- Não adicione abstrações, opções ou configurabilidade que não foram pedidas.

## Pronto quando
- `pytest` passa com todos os testes, antigos e novos.
- Chamar `calcula_frete` sem `desconto_pct` devolve o mesmo valor de antes.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e acrescentar testes em `tests/test_frete.py`. · Pergunte antes de: adicionar dependência.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, recebido em pontos percentuais (10 = 10%), padrão `0`.
- confirme: o percentual vale sobre o total já com o cupom descontado (e não antes do cupom).
- confirme: fora de 0–100 levanta `ValueError`.
- confirme: os testes com `cupom` podem usar mock em vez de um `fretes.db` real.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Escolhi um nome, um padrão compatível, a ordem de aplicação junto com o cupom e a validação. Tudo isso está em Suposições com "confirme:".
- Deixei a consulta SQL do cupom fora do escopo. Ela monta a query com f-string a partir do `cupom`, mas corrigir isso não foi pedido.
- "Sem quebrar os testes" virou dois critérios: o `pytest` passa e os testes existentes não são alterados.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
