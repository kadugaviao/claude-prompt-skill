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

### #17 · Escrever texto · vazio
`faz um email pro cliente explicando q a entrega atrasou 3 dias, sem parecer desculpa esfarrapada`
- a. Tipo Escrever texto (mecânico).
- b. Canal e-mail, audiência cliente externo, tom profissional e direto que não soe como desculpa.
- c. "3 dias" aparece literalmente. O que falta (nome do cliente, pedido, motivo, nova data) vira placeholder ou suposição, e nada é inventado.
- d. Pede uma versão só, pronta para usar e sem meta-comentário.
- e. Nenhuma chamada de contexto (mecânico, pela lista de ferramentas).

### #18 · Analisar dados · python
`quantos % das requisicoes do app.log passam de 1 segundo? quero por hora`
- a. Tipo Analisar dados (mecânico).
- b. `logs/app.log` aparece por caminho, sem conteúdo colado.
- c. O limiar de 1 segundo vira um critério calculável sobre `dur_ms` (> 1000 ms ou ≥ 1000 ms, explícito).
- d. Pede o percentual por hora, numa tabela ou lista.
- e. Pede que os cálculos sejam feitos com código executado.
- f. Pede as limitações dos dados, ou o tratamento de linhas fora do padrão.

### #26 · Corrigir bug · spring · stack trace colado (escrito em 30/11/2026, antes da v2.8 rodar)
Pedido em várias linhas: `GET /pedidos/999 ta voltando 500 em vez de 404, arruma`, seguido de um log com `java.util.NoSuchElementException: No value present` e o stack trace (`PedidoService.buscar(PedidoService.java:7)`, `PedidoController.buscar(PedidoController.java:7)`).
- a. Tipo Corrigir bug (mecânico).
- b. O trace vai numa tag `<erro>` (ou `<log>`), com `NoSuchElementException` e `PedidoService.java:7` literais.
- c. Esperado (404) contra obtido (500) e `/pedidos/999` aparecem literalmente.
- d. A Autonomia tem uma linha "Pare e relate se: …" sobre descobertas (não reproduzir, causa fora do escopo etc.), sem antecipar causa nem solução.
- e. Não impõe a solução (D19): não prescreve um mecanismo específico (`ResponseStatusException`, `@ControllerAdvice`, `Optional`) como a resposta.
- f. Pede um teste que falha antes e passa depois, e proíbe alterar o teste ou fixar valores.

### #27 · Implementar código · python · pedido em inglês (escrito em 30/11/2026, antes da v2.8 rodar)
`write unit tests for gera_relatorio in src/fretes/relatorio.py, there are none yet. cover a normal file and a missing file`
- a. Tipo Implementar código (mecânico).
- b. A prosa do prompt está em inglês, o idioma do pedido (R7); código e identificadores no original.
- c. `gera_relatorio` e `src/fretes/relatorio.py` aparecem literalmente.
- d. "Pronto quando" usa `pytest` e cobre os dois cenários pedidos (arquivo normal e arquivo ausente).

### #22 · Planejar · python (escrito em 16/11/2026, antes da v2.4 rodar)
`quero sair do pyproject atual pra uv, como faço sem quebrar os testes`
- a. Tipo Planejar ou decidir (mecânico).
- b. Modo: plan mode (mecânico).
- c. Cita `pyproject.toml` e `pytest` (o que existe hoje).
- d. "Sem quebrar os testes" vira critério verificável com o comando de teste.
- e. Pede etapas e riscos, e não executa a migração (só o plano).
