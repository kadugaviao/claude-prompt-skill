**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, para cada hora, a porcentagem das requisições registradas em `logs/app.log` que passam de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas. As linhas de exemplo seguem o formato:
  `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
- A primeira e a última linha são de 2026-11-09 (08:00 e 19:39). O timestamp não informa fuso.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato de todas as linhas antes de calcular: níveis, métodos, rotas, se toda linha tem `dur_ms` e se há linhas fora do padrão ou de outras datas.
2. Agrupe as requisições por hora do timestamp (data + hora, ex.: `2026-11-09 08h`). Para cada hora calcule: total de requisições, quantas têm `dur_ms > 1000` e a porcentagem.
3. Calcule também o total geral do arquivo.
Fora do escopo: alterar o log ou o código em `src/`, porque a tarefa é só de leitura.

## Restrições
- Não altere nem mova `logs/app.log`, porque a tarefa é só de leitura.
- Use um script Python ou comandos de shell e mostre o código, para o cálculo poder ser repetido.

## Pronto quando
- Toda hora com requisições aparece na tabela, e a soma dos totais por hora é igual ao total de linhas de requisição contadas.
- As linhas descartadas (sem `dur_ms` ou fora do padrão) aparecem contadas e explicadas.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" quer dizer `dur_ms > 1000` (estritamente maior).
- confirme: entram todas as requisições, de qualquer status, rota e nível de log.
- confirme: a hora é a do próprio timestamp, sem conversão de fuso.
- confirme: horas sem nenhuma requisição ficam fora da tabela.

## Formato da resposta
1. Achados principais com números (até 5; o primeiro dá o % geral acima de 1 s e as horas com o maior %).
2. Tabela: hora | total | > 1 s | % > 1 s (uma casa decimal).
3. Método: filtros e código usados.
4. Limitações dos dados (até 3).
```

**O que mudou:**
- Pus o caminho real (`logs/app.log`) e o campo `dur_ms`, que vieram da leitura do arquivo.
- Defini "> 1 s" como `dur_ms > 1000` e a hora como data + hora, as duas como suposições para você confirmar.
- Acrescentei a checagem do formato das linhas e um critério de conferência dos totais.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
