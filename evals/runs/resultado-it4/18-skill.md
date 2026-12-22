# 18-skill

- pedido: `quantos % das requisicoes do app.log passam de 1 segundo? quero por hora`
- exit: 0 · custo_usd: 0.3889

## Entrada

```
Calcule, para cada hora coberta por `logs/app.log`, qual a porcentagem das requisições que passa de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas, todas de 2026-11-09, entre 08:00 e 19:39.
- Formato das linhas vistas: `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114` (timestamp ISO sem fuso, nível, método, rota, `status=`, `dur_ms=`).
- Só o começo e o fim do arquivo foram lidos. Pode haver linhas em outro formato, de outros níveis ou rotas, ou sem `dur_ms`.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato de todas as linhas: níveis, rotas, status e linhas sem `dur_ms` ou fora do padrão. Diga quantas há de cada.
2. Agrupe as requisições por hora cheia, pelo timestamp da linha, e calcule em cada hora: total de requisições, quantas têm `dur_ms > 1000` e a porcentagem.
3. Calcule também o total do arquivo.
Use um script descartável (Python ou awk) e não o salve no projeto.
Fora do escopo: investigar a causa da lentidão e mudar código em `src/`.

## Restrições
- Não altere `logs/app.log` nem outros arquivos do projeto, porque a tarefa é só de leitura.

## Pronto quando
- Cada hora presente no log tem uma linha na tabela, e a soma dos totais por hora bate com o número de linhas válidas contado no passo 1.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" é `dur_ms > 1000` (exatamente 1000 não conta).
- confirme: todas as linhas com `dur_ms` contam como requisição, inclusive as com erro (status 4xx/5xx), e a porcentagem também sai por rota caso haja mais de uma.
- confirme: as linhas sem `dur_ms` ficam de fora do cálculo e são contadas à parte.
- confirme: a hora é a do timestamp como está no log, sem converter fuso.
Antes de assumir algo fora desta lista, investigue no arquivo.

## Formato da resposta
1. Achados principais com números (até 5; o primeiro diz a % geral acima de 1 s e as horas com a maior %).
2. Tabela: hora | total | > 1 s | % > 1 s.
3. Método: o script ou os comandos usados e os filtros aplicados.
4. Limitações dos dados (até 3, ex.: linhas descartadas, horas com poucas requisições).
```

## Resultado

### Resposta final

Das 480 requisições, 56 passam de 1 s, ou seja **11,7%**. Todas as lentas estão entre 13h e 16h, com **35,0%** em cada uma dessas quatro horas. Nas outras oito horas a porcentagem é 0%.

## 1. Achados principais
1. **Total: 56 de 480 (11,67%) acima de 1 s.** As horas com a maior porcentagem são 13h, 14h, 15h e 16h, empatadas em 14 de 40 (35,0%). Nas horas 08–12 e 17–19 não há nenhuma.
2. **O formato é uniforme.** As 480 linhas seguem o padrão `timestamp INFO GET /fretes/calcular status=200 dur_ms=N`. Há um só nível (INFO, 480), um só método e rota (GET /fretes/calcular, 480) e um só status (200, 480). Nenhuma linha está sem `dur_ms` ou fora do padrão (0 descartadas).
3. **As lentas seguem um ritmo fixo.** Das 13h às 16h, uma linha em cada três passa de 1 s (minutos :00, :03, :06, … :39), com valores entre 1007 e 2731 ms. As demais linhas dessas horas ficam por volta de 100–240 ms.
4. **Não há valores perto do limite.** Nenhuma linha tem `dur_ms` entre 900 e 1000, então mudar o corte para `>= 1000` não altera nada.
5. **O volume é igual em todas as horas.** Cada hora tem exatamente 40 linhas, todas entre os minutos :00 e :39. Nenhuma linha cai entre :40 e :59.

## 2. Tabela

| hora | total | > 1 s | % > 1 s |
|---|---|---|---|
| 08h | 40 | 0 | 0,0% |
| 09h | 40 | 0 | 0,0% |
| 10h | 40 | 0 | 0,0% |
| 11h | 40 | 0 | 0,0% |
| 12h | 40 | 0 | 0,0% |
| 13h | 40 | 14 | 35,0% |
| 14h | 40 | 14 | 35,0% |
| 15h | 40 | 14 | 35,0% |
| 16h | 40 | 14 | 35,0% |
| 17h | 40 | 0 | 0,0% |
| 18h | 40 | 0 | 0,0% |
| 19h | 40 | 0 | 0,0% |
| **Total** | **480** | **56** | **11,67%** |

A soma dos totais por hora dá 480, igual ao número de linhas válidas do passo 1.

## 3. Método
**Não usei o script Python/awk que você pediu.** Os comandos `python3` e `awk` pediram aprovação e não foram liberados, e a gravação de um script em `/tmp` também foi negada. Fiz todas as contagens com a ferramenta de busca (ripgrep), só leitura. Nenhum arquivo foi criado ou alterado.
- **Validação do formato:** `^2026-11-09T\d{2}:\d{2}:\d{2} [A-Z]+ [A-Z]+ /\S+ status=\d+ dur_ms=\d+$` casou 480 de 480 linhas. A busca por `^\S+ INFO GET /fretes/calcular status=200 dur_ms=` também deu 480, o que confirma que nível, método, rota e status são os mesmos em todas.
- **Acima de 1 s (`dur_ms > 1000`):** `dur_ms=(100[1-9]|10[1-9]\d|1[1-9]\d\d|[2-9]\d{3}|\d{5,})$`. Deu 56 linhas, que listei e contei por hora: 14 em cada hora de 13h a 16h.
- **Total por hora:** uma contagem de `^2026-11-09THH:` para cada hora de 08 a 19, cada uma com 40. Busquei também horas fora de 08–19 e não há nenhuma.
- **Conferências:** `dur_ms=(1000|9\d\d)$` não teve resultado, e `:[4-5]\d:` nos minutos também deu 0.

## 4. Limitações dos dados
1. **Os minutos :40–:59 nunca aparecem.** Cada hora só tem linhas de :00 a :39, uma por minuto. Isso pode ser amostragem ou corte do log, e nesse caso a porcentagem vale só para os primeiros 40 minutos de cada hora.
2. **O log parece sintético ou amostrado.** Há exatamente uma requisição por minuto, um só endpoint, sempre status 200 e lentas a cada 3 linhas. Isso não parece tráfego real, então os números servem mais para mostrar o padrão de 13h–16h do que para medir volume.
3. **As horas são curtas e iguais.** Com 40 requisições por hora, cada linha vale 2,5 pontos percentuais.

**Suposições:** as quatro se confirmam e nenhuma mudou o resultado. Não há status 4xx/5xx nem mais de uma rota, por isso não fiz a quebra por rota. Também não há linhas sem `dur_ms` e nenhuma linha com exatamente 1000. A hora foi usada como está no log, sem fuso.

### Arquivos alterados (diff)

```diff
(nenhum)
```
