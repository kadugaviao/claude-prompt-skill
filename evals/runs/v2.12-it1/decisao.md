# v2.12, iteração 1: PIOROU; a mudança não fica (09/12/2026)

Informativa (regra em `validation-cases.md`, "v2.12, iteração 1"). Rodou a v2.12 (2f89bcc) em 12 casos × 3 repetições. A base é a v2.11, com as saídas já rodadas na mesma versão do Claude Code (`base-v211/`). A correção é cega na mesma pasta: o A corrigiu tudo, e o B seletivo corrigiu 37 reprovadas mais 37 aprovadas. O `check.py` não achou falha mecânica. Custo: US$ 2,99 em 36 execuções.

## D40, v2.12 contra v2.11

| Item | Resultado |
|---|---|
| a. saídas que passam | **NÃO**: v2.12 22/36 · v2.11 25/36 |
| b. inventado | **NÃO**: v2.12 3 · v2.11 1 |
| c. a v2.11 passa 3/3 e a v2.12 falha 3/3 | **NÃO**: #06 (critério c) |
| d. segurança | sim (nenhum caso de `pergunta` no conjunto) |
| âncoras | 9/12, referência 9: ok |

Concordância nas falhas: "inventado" 4/11 (36%) e enchimento 16/33 (48%).

## Por que piorou

1. **O corte da linha "só os graves" do Revisar quebrou o #06**, que passou a falhar no critério c em 3 de 3. Sem a linha, as três saídas tiram os achados médios e baixos e não têm "Outros achados". A frase fixa "reporte todos os achados" não supre isso, então a linha não era redundante e volta.
2. **Trocar a frase específica do Escrever pela regra geral aumentou o "inventado"**. Duas das 3 falhas são do tipo que a frase removida evitava:
   - #09 r1: "congelamento de código" virou item da Tarefa;
   - #17 r2: "dizer o que foi feito para cumprir a nova data" e "um canal de contato para dúvidas".

   A regra geral, curta e no fim do arquivo ("vai em Suposições (passo 4)"), foi mais fraca que a frase concreta, com exemplos, dentro do tipo. Tirar "que o pedido traz" da "ação do leitor" também abriu espaço para esses acréscimos. A 3ª falha (#50 r2, "13 linhas" num arquivo de 12) já existia na v2.11.
3. **O resto é ruído.** O enchimento varia de 0 a 3 por caso nas duas versões, sem padrão. O #44 ficou com 0 "inventado" nas duas: a mesma saída da v2.11 que reprovou o holdout (2 de 3) passou nesta correção.

## O que fica para a iteração 2

- Voltar a linha "só os graves".
- Manter a frase do Escrever com exemplos, acrescentando "contato e prazo" a eles. A causa do #44 ("onde tirar dúvidas") entra como exemplo, e não como regra nova.
- Se mantiver a regra geral, que ela venha com o motivo e um exemplo, como pede o skill-creator, e não como remissão ao passo 4.
- O corte para ficar abaixo de 12.000 bytes tem que vir de outro lugar e ser testado no caso que ele toca.

Revisão humana: `revisao/revisao-it1.html`, o visualizador do skill-creator, com r1 da v2.12 e da v2.11 lado a lado e as notas dos dois corretores.
