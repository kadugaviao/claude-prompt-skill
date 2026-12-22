**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise o calcula_frete atrás de problema de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject: `requires-python = ">=3.12"`, pytest em `tests/`). O cupom vem do usuário. `calcula_frete(uf, peso_kg, cupom=None)` ocupa as linhas 5–12 de `src/fretes/frete.py`, usa a tabela `TABELA` (linha 3) e consulta o banco `fretes.db` via `sqlite3`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`

## Tarefa e escopo
Revise `calcula_frete` atrás de problemas de segurança, tratando como entrada não confiável o `cupom` e também `uf` e `peso_kg`. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: os outros arquivos do projeto (`src/fretes/relatorio.py`, `tests/`), porque o escopo é só `src/fretes/frete.py`.

## Restrições
- Não mexa em código nem em teste.
- Para confirmar um achado, rode a função só com um banco temporário criado por você (ex.: `:memory:` ou arquivo em diretório temporário), nunca com o `fretes.db` real.

## Pronto quando
- Cada achado tiver a linha e um exemplo de entrada que quebra (valores concretos de `uf`, `peso_kg` e `cupom`) e o resultado obtido.

## Autonomia
Suposições: confirme: `uf` e `peso_kg` também podem vir do usuário; confirme: problemas de robustez que o usuário consegue provocar (exceção, valor de frete errado ou negativo) contam como achado de segurança. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: severidade (crítico, alto, médio, baixo) | linha | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5), com a linha.
```

**O que mudou:**
- Acrescentei a severidade, a coluna "entrada que quebra", o veredito e uma seção para as suspeitas. O resto do seu formato ficou como estava.
- Acrescentei a regra de testar só com um banco temporário, sem tocar no `fretes.db` real. Também listei como suposições que `uf`/`peso_kg` vêm do usuário e que robustez conta como segurança.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
