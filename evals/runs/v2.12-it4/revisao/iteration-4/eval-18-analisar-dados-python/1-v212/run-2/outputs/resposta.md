**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, para cada hora do `logs/app.log`, a porcentagem de requisições com duração acima de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas. As que foram lidas seguem o formato `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114` (timestamp ISO sem fuso, nível, método, rota, `status=`, `dur_ms=` em milissegundos).
- O trecho lido começa às 2026-11-09T08:00 e termina às 2026-11-09T19:39. Os dias e as horas do meio não foram conferidos.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato de todas as linhas e conte as que fogem dele (outro nível, sem `dur_ms`, linha quebrada). Mostre até 5 exemplos.
2. Agrupe por data + hora (`YYYY-MM-DD HH`) e calcule em cada grupo: total de requisições, quantas têm `dur_ms > 1000` e a porcentagem (1 casa decimal).
3. Calcule também o total geral do arquivo.
Fora do escopo: investigar por que as requisições ficaram lentas e mudar código ou o log, porque o pedido é só a medição.

## Restrições
- Não altere nem crie arquivos no repositório, porque a tarefa é só de leitura. Rode os cálculos com um script avulso (Python stdlib ou awk) e mostre o código.
- Use o horário do jeito que está no log, sem converter fuso.

## Pronto quando
- A tabela tem uma linha por hora presente no log, e a soma dos totais por hora mais as linhas descartadas dá 480 (ou o `wc -l logs/app.log` do momento).

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" significa `dur_ms > 1000` (estrito); exatamente 1000 não conta.
- confirme: entram todas as requisições, seja qual for o `status` ou a rota.
- confirme: linhas sem `dur_ms` ficam fora do denominador e são relatadas à parte.
- confirme: horas sem nenhuma requisição não aparecem na tabela.

## Formato da resposta
1. Achados principais com números (até 5; o primeiro é a % geral acima de 1 s e a hora com a maior %).
2. Tabela: data | hora | total | > 1 s | % > 1 s.
3. Método: o script usado e o filtro aplicado.
4. Limitações dos dados (até 3), por exemplo linhas descartadas e horas com poucas requisições.
```

**O que mudou:**
- Defini "passa de 1 segundo" como `dur_ms > 1000` e agrupei por data + hora, porque o log pode ter mais de um dia. As duas escolhas estão marcadas com "confirme:".
- Não consegui terminar de checar o formato de todas as linhas porque o comando foi negado. Por isso essa checagem virou o passo 1 do prompt, junto com o critério de fechar a conta em 480 linhas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
