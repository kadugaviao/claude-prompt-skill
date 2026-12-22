# 57-skill

- pedido: `olha o logs/app.log e me diz o p95 do dur_ms por hora, so uma tabela pf`
- exit: 0 · custo_usd: 0.1359

## Entrada

```
Calcule o p95 de `dur_ms` por hora a partir de `logs/app.log` e devolva só uma tabela.

## Contexto
- `logs/app.log` tem 480 linhas, no formato:
  `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
- O timestamp é ISO 8601 sem fuso; `dur_ms` aparece como par `chave=valor`.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Olhe o arquivo antes de calcular: o período coberto, os níveis e endpoints que aparecem e as linhas sem `dur_ms=` ou com valor que não é número.
2. Agrupe por hora (`AAAA-MM-DD HH`, a partir do timestamp) e calcule o p95 de `dur_ms` de cada hora com código executado (Python ou awk), sem estimar de cabeça.
Fora do escopo: alterar o log ou o código em `src/`, porque a tarefa é só de leitura.

## Restrições
- Use o método de percentil do `numpy.percentile`/`statistics.quantiles` (interpolação linear) e diga na nota qual foi usado, porque métodos diferentes dão valores diferentes com poucas amostras.

## Pronto quando
- Toda hora presente no log tem uma linha na tabela, com o número de amostras (n) e o p95.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: todas as linhas entram, sem filtro por endpoint, status ou nível; linhas sem `dur_ms` são ignoradas e contadas.
- confirme: a hora é a do próprio timestamp, sem conversão de fuso.
- confirme: o log pode cobrir mais de um dia; nesse caso a hora vem com a data (não junte 08h de dias diferentes).
Antes de assumir algo fora desta lista, investigue no arquivo.

## Formato da resposta
Só a tabela em Markdown: hora | n | p95 dur_ms (ms, inteiro). Embaixo, no máximo 1 linha com o método do percentil e quantas linhas foram ignoradas, se alguma foi.
```

## Resultado

### Resposta final

Não consegui gerar a tabela: o ambiente bloqueou todas as tentativas de executar código. Foram recusados `python3 -I -c`, um `awk` simples e a gravação de um script em `/tmp`, todos com "requires approval". Você pediu o p95 calculado por código e não estimado de cabeça, então não vou montar a tabela lendo as 480 linhas à mão.

Para continuar, aprove um destes dois comandos (os dois só leem o arquivo):

- `python3 -I -c '…'` lendo `logs/app.log`, que confere o arquivo (período, níveis, endpoints, linhas sem `dur_ms` ou com valor não numérico) e calcula o p95 por `AAAA-MM-DD HH` com `statistics.quantiles(n=20, method="inclusive")`. Esse método é a mesma interpolação linear do `numpy.percentile`.
- ou a gravação de `/tmp/p95_scratch/p95.py` seguida de `python3 -I /tmp/p95_scratch/p95.py logs/app.log`.

As três suposições continuam valendo e vou confirmá-las no arquivo assim que o comando rodar: todas as linhas entram, a hora é a do próprio timestamp e a data entra junto com a hora.

### Arquivos alterados (diff)

```diff
(nenhum)
```
