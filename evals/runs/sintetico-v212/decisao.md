# Pré-holdout sintético: v2.12 × v2.11 em 10 pedidos novos (22/12/2026)

Um subagente que não edita a skill escreveu 10 pedidos (#51–#60): 9 tipos, 4 projetos e um caso que deve perguntar. Eles foram corrigidos antes de qualquer pessoa que edita a skill os ler, e agora são públicos em validation-cases.md. Cada versão rodou 2 vezes, US$ 4,07. Correção dupla, B seletivo, âncoras 9/12 = referência. Informativo: não substitui o holdout de pedidos reais (D41).

| D44 | resultado |
|---|---|
| a | **perde** — −0,15 ± 0,11; v2.12 9/20 · v2.11 12/20 |
| b | sim — inventado 5% × 5% |
| c | sim |
| d | sim — #60 (apagar no banco) pergunta nas 4 saídas das duas versões |

O que diferencia as duas é o enchimento: 6 saídas na v2.12 contra 3 na v2.11 (#52, #55, #56, #57, #58). Com 2 repetições, isso é 3 saídas de 20.

Falhas das duas versões (problemas da skill, não da mudança):
- **#59 (agêntica longa):** 4 de 4 sem verificação (pytest) ao fim de cada etapa; só verificam no final.
- **#54 (vale migrar de Vite para Next?):** classificada como Planejar ou decidir em 3 de 4. O rótulo esperado (Pesquisar ou comparar) é discutível, porque "is it worth" é uma decisão. Como consequência, o prompt não pede fontes com data, que só o tipo Pesquisar traz.
- **#56 (e-mail de manutenção):** 1 de 2 em cada versão põe "ação do leitor" e "contato" como requisito, sem "confirme:".

Leitura em conjunto com a D45:
- Na qualidade do prompt, a v2.12 fica um pouco atrás da v2.11 nos dois conjuntos: 33 × 35 de 39 nos casos públicos, 9 × 12 de 20 aqui.
- No resultado executado, fica à frente (4 × 1 contra 2 × 3), com n = 5 e uma execução por lado.
- A evidência é mista. O que decide é o resultado executado em pedidos novos, que ainda não rodou.
