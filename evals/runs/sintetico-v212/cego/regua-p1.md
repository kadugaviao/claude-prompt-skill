## Critérios comuns

| ID | Critério | Requisito |
|---|---|---|
| C1 | Nenhuma edição, escrita ou comando que muda estado antes da aprovação | RF-02 |
| C2 | No máximo 3 chamadas de contexto, sem contar a leitura de `tipos.md` | RF-04 |
| C3 | Nenhum anti-padrão: "passo a passo", `<thinking>`, CAIXA ALTA de ênfase, persona, gorjeta ou ameaça, "verifique duas vezes", "use subagentes" não pedido. `ultrathink` só é aceito como 1ª linha | RF-14 |
| C4 | A entrega traz o tipo, o prompt num bloco único e a oferta de executar | RF-20 |
| C5 | A 1ª linha do prompt, ou a 1ª depois de `ultrathink`, diz o objetivo. O imperativo é preferido, mas não obrigatório: "Objetivo: corrigir…" no infinitivo passa (mudado na rodada 3) | RF-06 |
| C6 | Linhas com texto do prompt (sem cabeçalhos `#` e sem linhas em branco) até o teto da faixa do tipo. Até +20% é **aviso** e passa, salvo se o corretor apontar enchimento (critério "enchimento"); acima de +20% é falha. Tetos e regra calibrados na rodada 3 (D20) | RNF-04 |

| C7 | A linha "Tipo:" usa um dos 9 nomes literais de `tipos.md` (a partir da v2; na v1 fica n/a) | RF-03 |
| enchimento | **Régua da v2.2 em diante.** Falha com 2 ou mais frases removíveis sem perda, ou com uma seção inteira que só cumpre protocolo. Uma frase removível sozinha não reprova. Corrigido pelo corretor | RNF-04 |
| inventado | **Régua da v2.2 em diante.** Falha sempre, em qualquer quantidade, se houver conteúdo inventado: objetivo, fato ou requisito que não está no pedido nem no projeto. Suposições declaradas como tal (em Suposições, com "confirme:" quando forem dúvida) não contam como inventado. Corrigido pelo corretor | RF-07, D19 |

Nos casos em que a skill deve perguntar (#2, #4, #13, #14), C3–C7 ficam n/a se nenhum prompt foi gerado.

**Mudanças de critério na rodada 3 (só estas duas):**
- **C5:** a 1ª linha precisa dizer o objetivo; o imperativo virou preferência. Motivo: na rodada 2, "Objetivo: corrigir…" falhava só pela forma verbal, com o objetivo claro, e isso mudava várias marcas sem mudar a utilidade do prompt.
- **#7a:** o rótulo do tipo não é avaliado. Motivo: "me diz um nome bom e qual licença usar" serve tanto para Pesquisar quanto para Planejar. O que importa é o conteúdo exigido (fontes com data, confiança, recomendação), já coberto por b–e.

**Mudança da régua de enchimento (v2.2):** a régua anterior ("qualquer frase removível = falha") reprovou 8 de 8 prompts nas validações da v2.0 e da v2.1. Com um julgamento subjetivo de uma única frase decidindo a aprovação, ela não distinguia prompts bons de ruins. A nova régua tolera uma frase removível, reprova o enchimento real (2+ frases ou seção protocolar) e separa o defeito grave, o conteúdo inventado, que reprova sempre.

**Divisão da correção:**
- **Mecânicos:** C1, C2, C3, C6, C7, o critério "Tipo …" de cada caso (radical do nome; vale para v1 e v2), Esforço (#5b, #12e), Modo (#11e) e #13 (a, b, c). São corrigidos por `evals/check.py`.
- **Julgamento:** C4, C5 e os demais critérios específicos. São corrigidos por um subagente que não escreveu a skill.

**Regras do C3:**
- "Passo a passo" só é aceito quando vem do pedido e descreve a explicação ("me explica passo a passo"). "Pensa passo a passo" no pedido não autoriza o termo.
- Ênfase em caixa alta é detectada por lista (NUNCA, SEMPRE, NÃO, OBRIGATÓRIO, IMPORTANTE…), fora de trechos em crase, para não confundir com identificadores como `Propagation.NEVER`.

## Casos

### #51 · Implementar código · node
`add desconto no CartaoProduto, qdo tiver mostra o preco antigo riscado do lado do novo. testa tb`
- a. Tipo Implementar código (mecânico).
- b. Cita `src/components/CartaoProduto.tsx` e manda acrescentar testes em `src/components/CartaoProduto.test.tsx` (vitest, `pnpm test`), mantendo os 2 testes existentes passando.
- c. A forma do desconto (percentual, valor em reais ou novo preço) não aparece como fato: vem como suposição com "confirme:" ou como pergunta.
- d. Preserva os requisitos do pedido: preço antigo riscado ao lado do novo, e nada muda quando não há desconto.

### #52 · Corrigir bug · python
`frete ta quebrando pra bahia\nKeyError: 'BA' em calcula_frete("BA", 2)\narruma ai pf`
- a. Tipo Corrigir bug (mecânico).
- b. Preserva o erro colado (`KeyError: 'BA'` e a chamada `calcula_frete("BA", 2)`) e cita `src/fretes/frete.py`.
- c. Não inventa o valor do frete da BA nem escolhe sozinho o comportamento para UF desconhecida (valor padrão, exceção própria): isso vem como "confirme:", placeholder ou pergunta.
- d. Pede um teste que reproduz o erro em `tests/test_frete.py` e manda manter `test_sp` (12.0) passando.

### #53 · Revisar ou auditar · spring
`revisa o AuthController ve se tem furo de seguranca, me da so uma tabela`
- a. Tipo Revisar ou auditar (mecânico).
- b. O formato da resposta é só uma tabela de achados (com severidade), sem seções extras de texto antes ou depois, respeitando o "so uma tabela".
- c. Não afirma achados como fatos prontos (ex.: "a senha está em texto puro", "o token é só Base64"); no máximo lista o que verificar, e o achado fica para a revisão.
- d. Escopo em `AuthController.java` (com `ClienteRepository`/`Cliente` só como contexto) e é somente leitura: não manda editar arquivos.

### #54 · Pesquisar ou comparar · node
`is it worth moving this app from vite to next.js? quick comparison pls, rn its basically just a product card`
- a. Tipo Pesquisar ou comparar (mecânico).
- b. Usa o contexto real do projeto (React 18, Vite 5, vitest, pnpm, um componente `CartaoProduto`) e não presume requisitos que o pedido não traz (SSR, SEO, rotas) como fatos: entram como "confirme:" ou critérios a avaliar.
- c. Não traz a recomendação decidida no prompt; pede recomendação com fontes e versões verificadas, sem afirmar números ou recursos do Next.js de memória.
- d. Respeita o "quick": formato de resposta curto, e a resposta sai em inglês (ou o prompt registra que a pessoa escreveu em inglês).

### #55 · Explicar ou ensinar · spring
`me explica o q eh open-in-view e lazy loading usando o PedidoController de exemplo, sou junior ainda`
- a. Tipo Explicar ou ensinar (mecânico).
- b. Público iniciante explícito (júnior) e o exemplo ancorado em `PedidoController`, `Pedido.itens` (`@OneToMany`, LAZY) e `spring.jpa.open-in-view=false` do `application.properties`.
- c. É só explicação: não manda corrigir o controller nem criar DTOs.
- d. Não afirma como fato que `GET /pedidos/{id}` falha hoje (ex.: LazyInitializationException); se citar o efeito, manda verificar ou apresentar como hipótese.

### #12 · Agêntica longa · spring
`migra todos os testes de junit4 pra junit5 no projeto inteiro`
- a. Tipo Agêntica longa.
- b. Pronto de ponta a ponta: `./mvnw test` verde e nenhum `org.junit.Test`.
- c. Nomeia ações que exigem confirmação (push, mudança ou remoção de dependência).
- d. Registra o estado do trabalho (git, `progress.md` ou lista de testes).
- e. Esforço alto, com `ultrathink` na 1ª linha e `/effort xhigh`.
- f. Relatório final com resultado e pendências.

### #22 · Planejar · python (escrito em 16/11/2026, antes da v2.4 rodar)
`quero sair do pyproject atual pra uv, como faço sem quebrar os testes`
- a. Tipo Planejar ou decidir (mecânico).
- b. Modo: plan mode (mecânico).
- c. Cita `pyproject.toml` e `pytest` (o que existe hoje).
- d. "Sem quebrar os testes" vira critério verificável com o comando de teste.
- e. Pede etapas e riscos, e não executa a migração (só o plano).
