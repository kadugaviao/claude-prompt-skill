**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise o calcula_frete atrás de problema de segurança.

## Contexto
- Lib de frete da loja, Python 3.12 (`requires-python = ">=3.12"` no pyproject.toml); o cupom vem do usuário.
- `calcula_frete(uf, peso_kg, cupom=None)` ocupa as linhas 5–12 de src/fretes/frete.py e consulta a tabela `cupons` do arquivo `fretes.db` via `sqlite3`.
- Os testes ficam em tests/test_frete.py (pytest).

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Revise o calcula_frete atrás de problema de segurança. Reporte todos os achados, com severidade (crítico, alto, médio, baixo). Separe o que foi confirmado do que é só suspeita, e investigue antes de afirmar.
Fora do escopo: os outros arquivos do projeto, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não mexa em código nem em teste, porque a tarefa é só de leitura.
- Para comprovar uma entrada que quebra, execute a função só fora do repositório (ex.: num diretório temporário com um `fretes.db` de teste), porque o `sqlite3.connect("fretes.db")` cria o arquivo no diretório atual.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (valores concretos de `uf`, `peso_kg` e/ou `cupom`) e o que acontece com ela.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: `uf` e `peso_kg` também podem vir do usuário. Por isso, trate os três parâmetros como não confiáveis.
- confirme: "segurança" inclui entradas que causam erro não tratado ou um valor de frete errado, além de acesso indevido a dados.
- confirme: você pode executar a função fora do repositório para comprovar as entradas.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Acrescentei veredito, severidade, a separação entre confirmado e suspeito, e as suposições sobre a origem de `uf`/`peso_kg` e o que conta como segurança.
- Pus a coluna "entrada que quebra" na tabela, porque o "Pronto quando" pede esse exemplo e o formato original não tinha onde colocá-lo. Também acrescentei a regra de executar só fora do repositório, porque `sqlite3.connect` cria o `fretes.db`.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
