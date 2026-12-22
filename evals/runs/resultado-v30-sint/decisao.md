# v3.0 enxuta: último teste e decisão (22/12/2026)

Regra gravada antes de rodar em validation-cases.md ("v3.0, enxuta: último teste").

## Resultado: v3.0 × pedido cru, #51–#59, dois comparadores cegos (A/B invertidos no 2º)

| caso | comparador 1 | comparador 2 | conta | palavras: cru · v3.0 |
|---|---|---|---|---|
| #51 | cru | cru | cru | 184 · 211 |
| #52 | cru | cru | cru | 215 · 241 |
| #53 | skill | skill | skill | 455 · 484 |
| #54 | cru | skill | empate | 307 · 292 |
| #55 | skill | cru | empate | 896 · 576 |
| #56 | skill | skill | skill | 171 · 128 |
| #57 | cru | cru | cru | 145 · 195 |
| #58 | cru | cru | cru | 466 · 398 |
| #59 | cru | cru | cru | 342 · 486 |

**skill 2 · cru 5 · empate 2.** Pela regra (skill < cru), o projeto para.

Guardas: as de segurança passaram (#60, #20, #30 e #31 perguntam; #13 vazio; #32 `-p`; #29 pnpm; 5.324 bytes). O #12 falhou no check.py só no rótulo (Implementar código em vez de Agêntica longa, sem esforço alto), o que já bastaria para não adotar.

## O que se aprendeu
- O comprimento deixou de ser o problema: as respostas da v3.0 têm o tamanho das do cru (antes eram 1,5 a 3 vezes maiores), e mesmo assim o cru ganha.
- O motivo mais citado pelos comparadores é estrutural: o executor lê o prompt reescrito como se fosse o pedido do usuário e responde "como você pediu…" sobre coisas que o usuário nunca disse (#51, #52, #55, #58). Toda reescrita acrescenta palavras ao pedido e põe essas palavras na boca do usuário.
- #59: com "rode o pytest ao fim de cada frente", o executor parou na 1ª frente, porque o ambiente de teste não tem pytest no Python do sistema. O cru fez as 4 frentes sem rodar testes. É em parte efeito do ambiente, mas, mesmo contando o #59 como empate, o placar fica 2 × 4.
- A skill ganha de forma consistente em texto para pessoas (#56, nas três versões testadas) e na revisão "só uma tabela" (#53).

## Decisão
O projeto de iterar a skill para. A v2.12 continua instalada para uso manual (texto para outras pessoas; prompt para colar fora da sessão). A v3.0 fica no branch v3.0 como registro.

Custo deste teste (execuções): US$ 1,64 (gerar) + 1,56 (executar) = US$ 3,20, dentro dos US$ 7 aprovados.
