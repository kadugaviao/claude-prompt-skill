# 57-cru

- pedido: `olha o logs/app.log e me diz o p95 do dur_ms por hora, so uma tabela pf`
- exit: 0 · custo_usd: 0.2997

## Entrada

```
olha o logs/app.log e me diz o p95 do dur_ms por hora, so uma tabela pf
```

## Resultado

### Resposta final

Todas as linhas são de 2026-11-09 e cada hora tem 40 requisições. Todas são `GET /fretes/calcular` com status 200.

| Hora | p95 dur_ms |
|---|---|
| 08h | 244 |
| 09h | 239 |
| 10h | 245 |
| 11h | 236 |
| 12h | 230 |
| **13h** | **2292** |
| **14h** | **2515** |
| **15h** | **2458** |
| **16h** | **2435** |
| 17h | 242 |
| 18h | 236 |
| 19h | 236 |

Contas feitas à mão, lendo o log, porque não tive permissão para rodar script. Usei o método nearest-rank, em que o p95 é o 38º valor de 40, ou seja, o 3º maior da hora. Com interpolação linear os números mudam no máximo uns 6 ms.

Das 13h às 16h, 1 em cada 3 requisições passa de 1 s.

### Arquivos alterados (diff)

```diff
(nenhum)
```
