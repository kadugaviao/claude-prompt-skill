# Próximos passos (18/12/2026, pelo ciclo do skill-creator)

**Encerrado em 22/12/2026:** nos pedidos novos (#51–#59), o pedido cru venceu a v2.12 e a v2.13 por 7 × 2 e a v3.0 enxuta por 5 × 2 (2 empates), e a regra de parada gravada antes do último teste foi acionada (`evals/runs/resultado-v30-sint/decisao.md`). A v2.12 fica instalada só para uso manual. O que vem abaixo é histórico.

**Estado em 22/12/2026:** os passos 2 a 4 foram feitos. A iteração 3 foi reprovada, e a iteração 4 foi adotada como v2.12 (D45). Faltam o passo 1 (a revisão do usuário, em `evals/runs/v2.12-it4/revisao/revisao-it4.html`) e o passo 5 (o holdout do inbox).

Situação: a v2.11 está instalada (D41) e ganha da v2.7 em todos os totais. As iterações 1 e 2 da v2.12 trocaram um defeito por outro: cada correção mirou um caso e criou falha em outro. O skill-creator dá três razões para isso e um caminho.

## Por que as versões não fecham

1. **Remendo por caso.** Cada versão acrescenta ou ajusta uma frase para o caso que falhou (#44, #31, #06...). O skill-creator alerta: a skill vai rodar milhares de vezes em pedidos que não estão nos testes, e frase "overfit" puxa efeito colateral. A iteração 2 mostrou o mecanismo: a lista de exemplos da regra (desculpas, compensação, contato...) foi copiada para dentro do prompt, duas vezes.
2. **A régua mede proxies, e o usuário nunca revisou.** O centro do ciclo do skill-creator é a revisão humana das saídas no visualizador. Aqui, todas as decisões vieram de corretores automáticos que concordam entre si de 50% a 67% no enchimento e no inventado. Nunca houve um `feedback.json`.
3. **Nunca medimos o que importa: o prompt gerado dá resultado melhor que o pedido cru?** O skill-creator sempre compara com a linha de base `without_skill`. Hoje só comparamos versões da skill entre si.

## O que fazer, em ordem

### 1. Revisão humana (usuário, 15 min, US$ 0)
Abrir `evals/runs/v2.12-it2/revisao/revisao-it2.html` (traz a iteração 1 ao lado), comentar só o que incomoda e clicar em "Submit All Reviews". O `feedback.json` define o que é "bom" com as palavras do usuário. Comentário vazio = aprovado. Sem isso, as próximas iterações continuam otimizando o corretor, não a skill.

### 2. Iteração 3: mudança geral, não por caso (~US$ 3)
Partir da v2.11 e trocar remendos por uma ideia que vale para todo pedido, com o porquê:
- **Autorrevisão final** no passo de entrega: "antes de entregar, leia o prompt como quem vai executá-lo. Cada instrução aparece uma vez. O que o pedido não traz está só em Suposições. Uma frase que serviria a qualquer tarefa sai." Isso ataca enchimento e inventado juntos, porque os dois nascem de escrever sem reler.
- **Tirar as listas de exemplos** das regras (a do Escrever e as "Contém:"), mantendo o porquê: a lista vira conteúdo do prompt.
- Manter o que a iteração 2 provou: sem `requirements.txt` (zerou os erros de ferramenta).
- Ler os transcritos (`raw/*.jsonl`), não só as respostas, procurando trabalho repetido ou desperdiçado.
- Testar nos 12 casos da iteração 1 (incluem o #06 e o #27), com 3 repetições.

### 3. Régua de decisão no padrão do benchmark (decisão do usuário: muda a D40)
Proposta de D44: decidir pela taxa de acerto por critério, com média ± desvio do `benchmark.json`, e não pela contagem de saídas inteiras com 3 repetições. Uma versão nova vence quando a diferença passa do desvio. Casos instáveis (que passam em só parte das repetições) ganham 5 repetições. Isso para de reprovar por ruído.

### 4. Teste de resultado: com a skill × sem a skill (~US$ 4)
Em 5 tarefas reais nas fixtures, rodar o Claude Code duas vezes: uma com o pedido cru, outra com o prompt que a skill gerou. Um comparador cego (`agents/comparator.md` do skill-creator) julga qual resultado ficou melhor, sem saber qual é qual. É o único teste que responde se a skill vale a pena. Se o prompt gerado não ganhar do pedido cru, nenhuma melhoria de régua resolve.

### 5. Holdout do inbox e Release
Com 10 pedidos reais no `evals/inbox.md` (privado, fora do git), um subagente sorteia o holdout. A versão que passar vira Release e plugin `kea`.

## Quando parar
O skill-creator manda parar quando: o usuário está satisfeito, o feedback vem vazio, ou não há progresso real. Regra prática: se a iteração 3 e uma 4 não ganharem da v2.11 no benchmark, a v2.11 fica como final. A partir daí, a skill só muda por pedido real que deu errado, anotado no inbox.
