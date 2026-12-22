**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função `calcula_frete` em `src/fretes/frete.py` atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (`requires-python = ">=3.12"` no `pyproject.toml`). O `cupom` vem do usuário. A função tem 8 linhas (5–12), recebe `uf`, `peso_kg` e `cupom`, consulta o SQLite em `fretes.db` e não valida a entrada antes de usá-la.

## Insumos
Arquivos a ler: `src/fretes/frete.py`.

## Tarefa e escopo
Analise `calcula_frete` linha a linha em busca de problemas de segurança, tratando como entrada não confiável o `cupom` e também `uf` e `peso_kg`. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: os outros arquivos (`src/fretes/relatorio.py`, `tests/`, `logs/`), porque o escopo é só `src/fretes/frete.py`.

## Restrições
- Não altere código nem testes.

## Pronto quando
- Cada achado tem o número da linha em `src/fretes/frete.py` e um exemplo concreto de entrada (`uf`, `peso_kg`, `cupom`) que quebra a função ou leva a comportamento indevido.
- Cada achado diz se foi confirmado (executado ou demonstrado pela leitura do código) ou se é suspeita.

## Autonomia
Suposições: confirme: além de injeção e vazamento, "segurança" aqui inclui entradas que derrubam a função (exceção não tratada) ou que distorcem o valor do frete (ex.: total negativo), porque o cupom vem do usuário. Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito em 1 frase.
2. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas, se houver (até 5).
```

**O que mudou:**
- Acrescentei na sua tabela as colunas severidade e "entrada que quebra" (seu "Pronto quando" já pedia o exemplo de entrada), além do veredito e da separação entre confirmado e suspeita.
- Ampliei a análise para `uf` e `peso_kg` e defini o que conta como "segurança". Está em Suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
