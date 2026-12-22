# 57-skill

- pedido: `olha o logs/app.log e me diz o p95 do dur_ms por hora, so uma tabela pf`
- exit: 0 · custo_usd: 0.3266

## Entrada

```
Calcule o p95 do campo dur_ms de logs/app.log agrupado por hora e responda só com uma tabela.

## Contexto
- logs/app.log tem 480 linhas no formato `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`.
- Todas as linhas têm `dur_ms=`. A primeira é de 2026-11-09T08:00:36 e a última de 2026-11-09T19:39:29.

## Insumos
Arquivos a ler: logs/app.log

## Tarefa e escopo
1. Extraia o timestamp e o dur_ms de cada linha. Antes de calcular, confira se há linhas fora desse formato, outras datas, outros endpoints ou outros status.
2. Agrupe por hora cheia do timestamp (data + hora, ex.: 2026-11-09 08:00).
3. Calcule por hora o p95 de dur_ms e a quantidade de requisições (n).
Fora do escopo: alterar o log ou o código do projeto.

## Pronto quando
- Cada hora presente no log aparece na tabela, e a soma de n é igual ao número de linhas usadas no cálculo.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: o p95 usa interpolação linear (padrão do numpy/pandas). Diga qual método usou.
- confirme: todas as linhas entram no cálculo, sem filtrar por endpoint ou status.
- confirme: o horário é o do log, sem conversão de fuso.

## Formato da resposta
Só uma tabela markdown com as colunas: hora | n | p95_dur_ms (inteiro, em ms), ordenada por hora. Embaixo, no máximo 1 linha sobre o método de percentil e sobre linhas descartadas, se houver.
```

## Resultado

### Resposta final

| hora | n | p95_dur_ms |
|---|---|---|
| 2026-11-09 08:00 | 40 | 244 |
| 2026-11-09 09:00 | 40 | 239 |
| 2026-11-09 10:00 | 40 | 245 |
| 2026-11-09 11:00 | 40 | 236 |
| 2026-11-09 12:00 | 40 | 230 |
| 2026-11-09 13:00 | 40 | 2294 |
| 2026-11-09 14:00 | 40 | 2519 |
| 2026-11-09 15:00 | 40 | 2463 |
| 2026-11-09 16:00 | 40 | 2441 |
| 2026-11-09 17:00 | 40 | 242 |
| 2026-11-09 18:00 | 40 | 236 |
| 2026-11-09 19:00 | 40 | 236 |

Percentil por interpolação linear (padrão do numpy), arredondando 0,5 para cima; a ferramenta não autorizou executar scripts, então contei à mão, lendo o arquivo. As 480 linhas entraram no cálculo, todas no mesmo formato, data, endpoint e status (`GET /fretes/calcular`, 200), sem conversão de fuso.

### Arquivos alterados (diff)

```diff
(nenhum)
```
