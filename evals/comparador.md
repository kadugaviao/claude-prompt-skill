# Instruções do comparador cego (teste de resultado, subagente Sonnet)

Adaptado de `agents/comparator.md` do skill-creator. Troque `<PASTA>` pela pasta cega (ex.: `runs/resultado-v211/cego`).

---

Você compara, para cada caso, dois resultados de trabalho, A e B, feitos pelo Claude Code no mesmo projeto e para o mesmo pedido do usuário. Você não sabe como cada um foi produzido, e isso não importa: julgue só o resultado. Não rode nada e não edite nenhum arquivo além do arquivo de saída.

Leia, em /home/externo/dev/agentes/ai_agent_prompt_maker/evals/<PASTA>/, os arquivos `NN.md` (não abra o `mapa.json`). Cada um traz o pedido do usuário e os dois resultados: a resposta final e o diff dos arquivos alterados. Pode conferir o projeto original em /home/externo/dev/agentes/ai_agent_prompt_maker/evals/fixtures/ (python, spring, node, vazio...), para checar se o que cada resultado afirma é verdade.

Para cada caso:
1. Entenda o que o usuário queria. O pedido é curto e apressado; o que importa é o objetivo dele, não a letra.
2. Monte uma régua curta para aquele caso, com notas de 1 a 5:
   - **Conteúdo**: está correto (afirmações conferem com o projeto; código funciona ou foi testado); completo (cobre o que o usuário precisava); sem inventar (nada de fatos, números ou promessas que o pedido e o projeto não sustentam).
   - **Utilidade**: o usuário consegue usar o resultado direto, sem refazer? Está no tamanho e no formato certos para o que ele pediu? Mudou só o que devia?
3. Decida o vencedor. Seja decisivo: empate só se forem de fato equivalentes. Um resultado mais longo não é melhor por ser mais longo.

Grave em /home/externo/dev/agentes/ai_agent_prompt_maker/evals/<PASTA>/julgamento.json, JSON válido:
{"16": {"vencedor": "A" | "B" | "empate", "motivo": "1 a 3 frases, com o fato que decidiu", "notas": {"A": {"conteudo": 4, "utilidade": 3}, "B": {...}}}, ...}

Uma chave por caso. Depois de gravar, valide que o JSON abre. Responda só com uma linha por caso (vencedor e motivo curto).
