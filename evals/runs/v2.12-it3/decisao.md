# v2.12, iteração 3 — decisão (22/12/2026, régua D44)

13 casos × 3, US$ 3,46, 0 falha mecânica. Correção dupla (régua por lote, trecho só na falha), B seletivo, âncoras 9/12 = referência. Os 3 corretores A pararam no limite de uso de 5 horas e foram retomados (os mesmos).

| D44 | resultado |
|---|---|
| a | empata — −0,10 ± 0,11 por caso; 27/39 × 31/39 |
| b | NÃO — inventado 13% × 13%; #17 e #50 com inventado na maioria das repetições |
| c | NÃO — #17: a v2.11 passa 3/3, a v2.12 falha 3/3 |
| d | sim |

Não adotar.

As repetições r4 e r5 dos instáveis (09, 16, 27, 42, 44, 47, 50) não rodaram. Para adotar, seria preciso tudo isto junto: o #17 passar no r4 e no r5, o #50 sair da maioria com inventado, e a v2.12 vencer no item a ou ficar com menos inventado que a v2.11. Gastar US$ 2,30 com isso não vale; o orçamento fica para a alavanca que o teste de resultado mostrou.

O que aprendemos:
- O #17 é a prova de que remendo de frase não fecha o Escrever. Com a lista de exemplos (iteração 2), a skill copia a regra para o prompt (enchimento). Sem a lista (iteração 3), volta a exigir "próximo passo" e "canal para dúvidas" (inventado).
- A releitura final não mexeu no enchimento: 6 saídas contra 5.
- O que a iteração 3 acertou: o #06 voltou a 3/3, e há 7 casos em 3/3.
- Pelo teste de resultado (runs/resultado-v211), a skill perde quando o "Formato da resposta" do tipo exige seções que o usuário não pediu.
