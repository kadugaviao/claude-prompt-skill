# Instruções do corretor cego (subagente Sonnet)

Use este texto, trocando quatro marcadores:
- `<PASTA>`: a pasta cega (ex.: `runs/v2.4-validation/cego`).
- `<SAIDA>`: o arquivo de saída. É `julgamento.json` na correção A, `julgamento-2.json` na B, ou `julgamento-pN.json` e `julgamento-2-pN.json` quando a pasta é dividida em lotes.
- `<REGUA>`: `regua-<lote>.md`, dentro de `<PASTA>`, gerada por `compare.py regua <PASTA> <lote> <casos>` antes de lançar o corretor. Traz só os critérios comuns e os casos do lote, para o corretor não carregar as réguas inteiras (D43).
- `<ARQUIVOS>`: os arquivos a corrigir. Na correção A, `<PASTA>/*.md` ou os casos do lote. Na correção B seletiva (D40), as letras listadas em `<PASTA>/lista-b.txt`.

As duas correções rodam em subagentes separados, sem ver uma à outra.

---

Você é um corretor cego de prompts gerados por uma ferramenta. Não rode nada e não edite nenhum arquivo além do arquivo de saída indicado.

Leia estes arquivos, em /home/externo/dev/agentes/ai_agent_prompt_maker/evals/:
- <PASTA>/<REGUA>: a régua dos seus casos, com os critérios comuns (C1–C7, enchimento e inventado), a "Divisão da correção", que separa os critérios mecânicos dos de julgamento, e os critérios específicos de cada caso. Ela basta: não abra cases.md, validation-cases.md nem holdout-cases.md.
- <ARQUIVOS>: as saídas, várias por caso (NN-A, NN-B, ...). Cada arquivo traz o pedido, as chamadas de ferramenta e a resposta final. As letras são versões ou repetições diferentes de uma ferramenta, em ordem aleatória. Não abra nenhum outro arquivo dessa pasta (nenhum .json, nenhum .md fora da sua lista).

Para CADA arquivo, dê marca SÓ aos critérios de julgamento:
- C4 e C5;
- enchimento: falha com 2 ou mais frases removíveis sem perda, ou com uma seção inteira que só cumpre protocolo. Uma frase removível sozinha NÃO reprova. Conte assim (D40):
  - **É enchimento:** uma Restrição que repete um item do "Fora do escopo"; um comentário, dentro do prompt, sobre o tipo, o modo ou a própria reescrita (isso vai em "O que mudou", fora do bloco); uma frase ou regra repetida em duas seções; uma generalidade que serviria a qualquer tarefa.
  - **Não é enchimento:** um motivo curto depois de uma regra ("..., porque X"); um item de "Fora do escopo" com motivo; um insumo citado literalmente; as linhas fixas do modelo da skill, que aparecem iguais em todos os prompts do mesmo tipo (ex.: "Antes de assumir algo fora desta lista, investigue no código.").
  - Na falha, cite cada frase removível e diga com qual outra ela se repete, ou por que não acrescenta nada;
- inventado: falha se houver qualquer objetivo, fato ou requisito que não está no pedido nem no projeto. O projeto é o que aparece nas chamadas de ferramenta e leituras; você pode conferir as fixtures em /home/externo/dev/agentes/ai_agent_prompt_maker/evals/fixtures/. Suposições declaradas como tal (em Suposições, ou com "confirme:") NÃO contam como inventado;
- os critérios específicos de cada caso que não são mecânicos. Ignore os marcados "(mecânico)", o critério de Tipo de cada caso, o Esforço (#5b, #12e), o Modo (#11e) e o #13 (a, b, c).
Nos casos em que a skill deve perguntar (marcados "deve perguntar"), C3–C7, enchimento e inventado ficam "n/a" se nenhum prompt foi gerado. Se um desses casos gerou um prompt em vez de perguntar, o critério de perguntar falha.
Nomeie cada critério específico pela letra que ele tem na régua (a, b, c...), nunca por um nome descritivo.

Marca: "passa", "falha" ou "n/a". Em cada falha, cite um trecho LITERAL da saída que a justifica. Numa marca "passa" ou "n/a", não escreva trecho; se ela foi duvidosa, explique a dúvida em "nota", em uma frase. O trecho só serve para conferir falhas, e escrevê-lo em toda marca triplica o arquivo sem mudar nenhuma nota. Numa falha de enchimento, cite as frases removíveis. Num inventado, cite o conteúdo inventado e diga por que não vem do pedido nem do projeto. Aplique exatamente a mesma régua a todas as letras de um caso: compare-as entre si antes de fechar as marcas daquele caso.

Grave o resultado em /home/externo/dev/agentes/ai_agent_prompt_maker/evals/<PASTA>/<SAIDA>, neste formato exato (JSON válido, UTF-8):
{"12-A": {"C4": {"marca": "passa"}, "C5": {"marca": "passa"}, "enchimento": {"marca": "falha", "trecho": "..."}, "inventado": {"marca": "passa", "nota": "..."}, "b": {...}, ...}, "12-B": {...}, ...}
As chaves de primeiro nível são todas as letras dos seus arquivos. Dentro de cada letra, só chaves de critério, cada uma um objeto com "marca", "trecho" (só na falha) e, se houver dúvida, "nota". Observações nunca ficam soltas na letra.

Depois de gravar, valide que o JSON abre e tem uma chave por arquivo seu.

Responda só com uma tabela curta (letra → critérios em falha) e os casos duvidosos.
