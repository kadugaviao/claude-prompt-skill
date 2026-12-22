# 57-skill

- pedido: `olha o logs/app.log e me diz o p95 do dur_ms por hora, so uma tabela pf`
- exit: 0 · custo_usd: 0.3412

## Entrada

```
Olha o logs/app.log e me diz o p95 do dur_ms por hora, só uma tabela, por favor.

Escopo: só leitura; não crie nem altere arquivos no projeto.
confirme: agrupar pela hora do timestamp como está no log (sem converter fuso).
confirme: p95 com interpolação linear (padrão do numpy/pandas); se outro método der valor diferente, cite numa linha.
Resposta: só a tabela com as colunas hora | n requisições | p95 dur_ms.
```

## Resultado

### Resposta final

| hora | n requisições | p95 dur_ms |
|---|---|---|
| 2026-11-09 08h | 40 | 244,10 |
| 2026-11-09 09h | 40 | 239,30 |
| 2026-11-09 10h | 40 | 245,05 |
| 2026-11-09 11h | 40 | 236,15 |
| 2026-11-09 12h | 40 | 230,20 |
| 2026-11-09 13h | 40 | 2293,50 |
| 2026-11-09 14h | 40 | 2518,80 |
| 2026-11-09 15h | 40 | 2462,50 |
| 2026-11-09 16h | 40 | 2440,95 |
| 2026-11-09 17h | 40 | 242,00 |
| 2026-11-09 18h | 40 | 236,30 |
| 2026-11-09 19h | 40 | 236,00 |

Confirmado: agrupei pela hora como ela aparece no log, sem converter fuso, e usei interpolação linear. Pelo nearest-rank o p95 de cada hora é o 3º maior valor, então muda um pouco: 244, 239, 245, 236, 230, 2292, 2515, 2458, 2435, 242, 236, 236. A maior diferença é de 5,95 ms, às 16h.

O Python foi bloqueado por permissão, então calculei lendo as 480 linhas direto, sem script, e não conferi os valores com numpy. Todas as linhas estão no formato esperado e nenhum arquivo foi criado ou alterado.

### Arquivos alterados (diff)

```diff
(nenhum)
```
