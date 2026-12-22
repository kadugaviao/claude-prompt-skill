**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione à função `calcula_frete` em `src/fretes/frete.py` um parâmetro opcional de desconto percentual, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto em valor fixo do cupom (lido de `fretes.db`) e retorna `round(total, 2)`.
- Hoje só `tests/test_frete.py` chama a função (`calcula_frete("SP", 1) == 12.0`), com argumentos posicionais.
- Projeto Python >=3.12, pytest configurado em `pyproject.toml` (`testpaths = ["tests"]`).

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py`

## Tarefa e escopo
1. Acrescente o parâmetro no fim da assinatura, com valor padrão que não aplica desconto, para que as chamadas atuais deem o mesmo resultado.
2. Aplique o percentual sobre o total antes do `round` final.
3. Acrescente testes em `tests/test_frete.py` para: sem desconto (resultado igual ao de hoje), com desconto (ex.: 10%) e com valor inválido.
Fora do escopo: a consulta SQL do cupom (montada com f-string) e o uso de `sqlite3` dentro da função, porque o pedido trata só do desconto percentual. Cite o problema em Riscos se achar relevante.

## Restrições
- Não altere o resultado das chamadas atuais nem os asserts existentes.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, com os testes antigos sem alteração e os novos cobrindo os três casos acima.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Suposições (diga se alguma estiver errada):
- confirme: o nome do parâmetro é `desconto_pct`, com padrão `0`, e o valor é em pontos percentuais (10 = 10%).
- confirme: com cupom, o percentual entra depois de subtrair o cupom (`(base + peso - cupom) * (1 - pct/100)`).
- confirme: valor fora de 0–100 gera `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Defini o nome do parâmetro, o valor padrão (que mantém o resultado de hoje), a ordem em relação ao cupom e a validação. Tudo está em Suposições com "confirme:" para você revisar.
- Usei `pytest` como critério de pronto e pedi testes novos para o desconto.
- Deixei fora do escopo a consulta SQL do cupom, que é montada com f-string e fica vulnerável a injeção de SQL. O executor só cita o problema, sem corrigir.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
