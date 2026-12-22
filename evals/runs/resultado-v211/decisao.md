# Teste de resultado: com a skill × sem a skill (v2.11, 18/12/2026)

5 tarefas (#16 Implementar, #18 Analisar dados, #26 Corrigir bug, #44 Escrever, #50 Revisar), 1 rodada cada. O Claude Code executou o pedido cru e o prompt que a v2.11 gerou (r1), no mesmo projeto, sem a skill instalada. Um comparador cego (comparador.md) julgou os resultados. US$ 1,88.

| caso | vence | por quê |
|---|---|---|
| #16 | skill | mesma implementação; a da skill testa mais casos e aponta o risco do pythonpath |
| #18 | cru | números iguais e certos; o da skill traz regex, script e seções que ninguém pediu |
| #26 | cru | o da skill parou e perguntou; o cru corrigiu (contaminado, ver abaixo) |
| #44 | skill | o cru inventou "janeiro de 2027", "aumento de custos", "seguramos os preços"; o da skill usou marcadores |
| #50 | cru | os dois acertam; o da skill acrescenta veredito e suspeitas especulativas |

Placar: skill 2 · cru 3.

Limites:
- n = 5, uma rodada: é sinal, não prova.
- Permissões restritas. O modo automático bloqueou `--dangerously-skip-permissions`, então o executor só editava e rodava uma lista curta de comandos. Os testes compostos foram negados nos dois lados. No #26, isso fez o lado da skill parar ("Pare e relate se" pedia o teste falhando antes).

O que aprendemos: a skill ajuda onde o pedido cru convida a inventar (o texto). Ela atrapalha quando o "Formato da resposta" do tipo exige seções que o usuário não pediu (Método, Suspeitas, Veredito). Isso aponta para os modelos de resposta, não para as regras que vínhamos remendando.
