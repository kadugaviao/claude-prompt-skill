**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função `calcula_frete` em `src/fretes/frete.py` atrás de problemas de segurança.

## Contexto
- Lib de frete da loja, Python 3.12 (`requires-python = ">=3.12"` no `pyproject.toml`), testes com pytest em `tests/`.
- O `cupom` vem do usuário.
- `src/fretes/frete.py` tem 13 linhas. `calcula_frete` vai da linha 5 à 12 e usa a constante `TABELA` (linha 3).

## Insumos
Arquivos a ler: `src/fretes/frete.py`

## Tarefa e escopo
Revise `calcula_frete` linha por linha atrás de problemas de segurança causados por entrada controlada pelo usuário. Investigue cada achado antes de afirmar e separe o que foi confirmado do que é só suspeita. Reporte todos os achados.
Fora do escopo: os outros arquivos (`src/fretes/relatorio.py`, `tests/`, `logs/`), porque o pedido se limita a `src/fretes/frete.py`.

## Restrições
- Não altere código nem testes, e não crie arquivos (inclusive banco de dados), porque a tarefa é só de leitura.

## Pronto quando
- Cada achado tem o número da linha em `src/fretes/frete.py` e um exemplo concreto de entrada (valores de `uf`, `peso_kg` e/ou `cupom`) que quebra a função ou explora a falha.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: `uf` e `peso_kg` também podem vir do usuário e entram na revisão, não só o `cupom`.
- confirme: entrada que derruba a função (exceção) ou produz um frete errado que alguém pode explorar conta como achado, além das falhas clássicas de segurança.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | problema | entrada que quebra | como corrigir (descreva a correção, sem aplicar).
2. Suspeitas não confirmadas (até 5), cada uma com a linha.
```

**O que mudou:**
- Adicionei a coluna "entrada que quebra" na tabela, já que o seu "Pronto quando" pede esse exemplo em cada achado, e uma seção para as suspeitas não confirmadas.
- Incluí `uf`/`peso_kg` como possíveis entradas do usuário e a proibição de criar arquivos. As duas estão em Suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
