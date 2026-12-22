# 18-skill

- pedido: `quantos % das requisicoes do app.log passam de 1 segundo? quero por hora`
- exit: 0 · custo_usd: 0.4224

## Entrada

```
Calcule, para cada hora do dia, que porcentagem das requisições em `logs/app.log` passa de 1 segundo.

## Contexto
`logs/app.log` tem 480 linhas, uma requisição por linha, no formato:
`2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
O timestamp está no início da linha (ISO, sem fuso) e a duração em milissegundos no campo `dur_ms=`. As linhas lidas vão de 2026-11-09T08:00 a 19:39.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Inspecione o arquivo inteiro antes de calcular: níveis, métodos, endpoints, status, datas presentes e linhas sem `dur_ms=` ou fora do formato.
2. Agrupe as requisições pela hora do timestamp (ex.: 08:00–08:59) e calcule, por hora: total de requisições, quantas têm `dur_ms` > 1000 e a porcentagem.
3. Calcule também o total geral do arquivo.
Fora do escopo: alterar o log ou o código em `src/`, porque a tarefa é só de leitura.

## Restrições
- Rode o cálculo com código (Python ou awk) e mostre o código, sem estimar a olho.
- Conte e relate as linhas descartadas por não terem `dur_ms=` ou não seguirem o formato, sem misturá-las ao total.

## Pronto quando
- Toda linha válida do arquivo cai em exatamente uma hora, e a soma dos totais por hora bate com o total de linhas válidas.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" é `dur_ms` > 1000 (estritamente maior).
- confirme: todas as requisições contam, inclusive as com status de erro; mostre à parte quantas lentas tiveram status ≠ 2xx.
- confirme: se o log tiver mais de um dia, agrupe por data + hora (ex.: 2026-11-09 08h), sem juntar a mesma hora de dias diferentes.
- confirme: horas sem nenhuma requisição ficam fora da tabela.
Antes de assumir algo fora desta lista, investigue no arquivo.

## Formato da resposta
1. Achados principais com números (até 5; o primeiro responde à pergunta: % geral acima de 1 s e as horas com maior %).
2. Tabela: hora | total | > 1 s | %, com uma linha de total no fim.
3. Método: filtros e o código usado.
4. Limitações dos dados (até 3), incluindo linhas descartadas.
```

## Resultado

### Resposta final

Não consegui rodar o script Python: a execução precisa de aprovação, que não veio. Por isso os números abaixo saíram de contagens com regex (ferramenta Grep). Elas casam com a leitura do arquivo inteiro.

## 1. Achados principais
1. **11,7% das requisições passam de 1 s (56 de 480).** Todas as lentas estão entre **13h e 16h**, com **35,0% em cada uma dessas 4 horas** (14 de 40). Elas empatam no topo.
2. Das 08h às 12h e das 17h às 19h há **0 requisições lentas**. Nessas horas a maior duração fica perto de 250 ms.
3. Entre 13h e 16h o padrão é regular: **uma requisição lenta a cada três**, sempre na 1ª, 4ª, 7ª… linha da hora. A menor lenta tem 1007 ms (13:12:50) e a maior 2731 ms (13:21:57).
4. **Nenhuma lenta tem status diferente de 2xx.** As 480 linhas têm `status=200`.
5. O log é homogêneo: um só dia (2026-11-09), nível `INFO`, método `GET` e endpoint `/fretes/calcular`. Nenhuma linha foi descartada.

## 2. Tabela
| hora | total | > 1 s | % |
|---|---|---|---|
| 2026-11-09 08h | 40 | 0 | 0,0% |
| 2026-11-09 09h | 40 | 0 | 0,0% |
| 2026-11-09 10h | 40 | 0 | 0,0% |
| 2026-11-09 11h | 40 | 0 | 0,0% |
| 2026-11-09 12h | 40 | 0 | 0,0% |
| 2026-11-09 13h | 40 | 14 | 35,0% |
| 2026-11-09 14h | 40 | 14 | 35,0% |
| 2026-11-09 15h | 40 | 14 | 35,0% |
| 2026-11-09 16h | 40 | 14 | 35,0% |
| 2026-11-09 17h | 40 | 0 | 0,0% |
| 2026-11-09 18h | 40 | 0 | 0,0% |
| 2026-11-09 19h | 40 | 0 | 0,0% |
| **Total** | **480** | **56** | **11,7%** |

As 12 horas somam 480 requisições, igual ao total de linhas válidas.

## 3. Método
**Inspeção:** li as 480 linhas. A regex abaixo casa com **480/480** linhas, então não há linha sem `dur_ms=` nem fora do formato:
`^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2} INFO GET /fretes/calcular status=200 dur_ms=\d+$`

**Lentas (`dur_ms` > 1000, estritamente maior):**
- Em todo o arquivo, `dur_ms=(100[1-9]|10[1-9]\d|1[1-9]\d\d|[2-9]\d{3}|\d{5,})$` encontra **56** linhas.
- A mesma regex restrita a `T1[3-6]:` também encontra **56**. Logo, nenhuma lenta está fora dessas 4 horas.
- A listagem dessas 56 linhas dá 14 por hora.

**Total por hora:** as linhas são sequenciais e cada hora ocupa 40 linhas seguidas. Por exemplo, a linha 201 é 13:00:15 e a 240 é 13:39:15.

**Script para confirmar** (salvo em `/tmp/lentas_por_hora.py`; nada foi gravado no repositório). Rode com `python3 -I /tmp/lentas_por_hora.py logs/app.log`:
```python
import re, sys
from collections import Counter
pat = re.compile(r'^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2}):(\d{2}) (\S+) (\S+) (\S+) status=(\d{3}) dur_ms=(\d+)$')
tot = Counter(); slow = Counter(); slow_non2xx = Counter(); bad = []; n = 0
for i, line in enumerate(open(sys.argv[1], encoding='utf-8'), 1):
    n += 1; m = pat.match(line.rstrip('\n'))
    if not m: bad.append((i, line)); continue
    d, h, mi, s, l, me, e, stc, dur = m.groups(); k = f"{d} {h}h"
    tot[k] += 1
    if int(dur) > 1000:
        slow[k] += 1
        if not stc.startswith('2'): slow_non2xx[k] += 1
for k in sorted(tot): print(k, tot[k], slow[k], f"{100*slow[k]/tot[k]:.1f}%")
T, S = sum(tot.values()), sum(slow.values())
print("TOTAL", T, S, f"{100*S/T:.1f}%", "| descartadas:", len(bad), "| lentas nao-2xx:", sum(slow_non2xx.values()))
assert T == n - len(bad)
```

**Suposições:** mantive as quatro como você descreveu. "Passa de 1 s" é > 1000 ms, todos os status contam, o agrupamento é por data + hora e horas vazias ficam fora. Na prática só as duas primeiras pesaram: há um dia só e nenhuma hora vazia entre 08h e 19h.

## 4. Limitações dos dados
1. **Linhas descartadas: 0.** Todas as 480 seguem o formato e têm `dur_ms=`.
2. **Cada hora só tem registros dos minutos :00 a :39.** Faltam os minutos :40 a :59 em todas as 12 horas, então cada "hora" cobre 40 minutos. Pode ser amostragem ou o log ter sido cortado. As porcentagens valem só para esses minutos.
3. **O arquivo parece sintético:** exatamente uma requisição por minuto, um único endpoint e status 200 em tudo. Com isso não dá para dizer se a lentidão das 13h às 16h depende de endpoint ou de erro, porque não há variação nesses campos.

### Arquivos alterados (diff)

```diff
(nenhum)
```
