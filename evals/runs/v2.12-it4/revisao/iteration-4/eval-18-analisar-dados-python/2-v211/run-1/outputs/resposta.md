**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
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

**O que mudou:**
- Coloquei o formato real do log e o campo `dur_ms`, que encontrei lendo o arquivo.
- Deixei as decisões em aberto como suposições para você confirmar: limite > 1000 ms, se requisições com erro entram na conta e se o agrupamento é por data + hora.
- Pedi uma tabela por hora com contagens e porcentagem, e uma checagem de que os totais fecham.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
