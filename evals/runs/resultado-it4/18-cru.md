# 18-cru

- pedido: `quantos % das requisicoes do app.log passam de 1 segundo? quero por hora`
- exit: 0 · custo_usd: 0.2158

## Entrada

```
quantos % das requisicoes do app.log passam de 1 segundo? quero por hora
```

## Resultado

### Resposta final

O log fica em `logs/app.log` e cobre um único dia, 09/11/2026, das 08h às 19h. São 480 requisições, 40 por hora, todas `GET /fretes/calcular` com status 200. Contei como lenta toda requisição com `dur_ms > 1000`. Nenhuma tem exatamente 1000.

| Hora | Requisições | > 1s | % | Máx (ms) |
|---|---|---|---|---|
| 08h | 40 | 0 | 0,0% | – |
| 09h | 40 | 0 | 0,0% | – |
| 10h | 40 | 0 | 0,0% | – |
| 11h | 40 | 0 | 0,0% | – |
| 12h | 40 | 0 | 0,0% | – |
| **13h** | 40 | 14 | **35,0%** | 2731 |
| **14h** | 40 | 14 | **35,0%** | 2636 |
| **15h** | 40 | 14 | **35,0%** | 2640 |
| **16h** | 40 | 14 | **35,0%** | 2557 |
| 17h | 40 | 0 | 0,0% | – |
| 18h | 40 | 0 | 0,0% | – |
| 19h | 40 | 0 | 0,0% | – |
| **Total** | 480 | 56 | **11,7%** | |

- **A lentidão fica só entre 13h00 e 16h39.** Fora dessa faixa, nenhuma requisição passa de 1s.
- **Dentro dela, uma em cada três requisições é lenta, sem exceção.** Lentas variam entre 1007 e 2731 ms. Um padrão tão regular sugere algo periódico, como um job, cache expirando ou uma dependência sob carga, e não carga aleatória.
- **A média do dia esconde o problema.** Os 11,7% do total vêm inteiros dessa faixa; à tarde, o número real é 35%.

A permissão para rodar script foi negada, então contei com buscas de padrão no arquivo. As lentas foram listadas uma a uma, e confirmei que todas as linhas têm o mesmo formato. Os 40 por hora vêm de duas evidências: as horas 08, 12, 13, 17 e 19 somam 200 linhas, e cada hora começa exatamente na linha 40n+1. Não contei cada hora separadamente.

### Arquivos alterados (diff)

```diff
(nenhum)
```
