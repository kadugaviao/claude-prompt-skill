# v2.12, iteração 2 — decisão (18/12/2026)

Informativa (régua escrita antes de rodar, em validation-cases.md). 7 casos × 3, US$ 1,66, 0 falha mecânica, 0 erro de ferramenta. Correção dupla com a D43 (régua por lote, trecho só na falha); B seletivo; âncoras 9/12 = referência.

| D40 | resultado |
|---|---|
| a (total) | NÃO — v2.12 11/21 · v2.11 16/21 |
| b (inventado) | sim — v2.12 0 · v2.11 2 (#44) |
| c (3/3 → 0/3) | sim — nenhum |
| d (segurança) | sim — sem casos de segurança no lote |

O que aprendemos:
- O porquê na frase do Escrever acabou com o inventado (0 contra 2), mas a skill passou a copiar a regra para dentro do prompt, duas vezes: como Restrição e como Suposição "confirme: o texto não traz desculpas, compensação, contato...". Isso é enchimento (#44 3/3, #09 2/3). A lista de exemplos na regra vira conteúdo do prompt.
- #27 b caiu (2/3): linhas do modelo em português num pedido em inglês. Sem sinal claro de causa.
- Tirar requirements.txt foi ganho limpo: sem erro de ferramenta, #47 e #50 em 3/3.

Próximo passo proposto (iteração 3, depende da revisão do usuário): manter o porquê, tirar a lista de exemplos e dizer onde a regra NÃO entra ("a regra é para você, não para o prompt: o que o pedido não traz aparece uma vez, em Suposições"); voltar "e identificadores" para isolar o #27.
