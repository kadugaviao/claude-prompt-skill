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

### #42 · Planejar ou decidir · node (holdout da v2.11, público desde 09/12/2026, D41)
`como faço pra colocar react router nesse projeto, qual o melhor jeito`
- a. Tipo Planejar ou decidir (mecânico).
- b. Não implementa nem edita nada: pede um plano ou recomendação, não código pronto.
- c. Cita o contexto real do projeto: React 18, Vite e TypeScript (`App.tsx`, `main.tsx`).
- d. Pede alternativas com a recomendação e o que mudaria a decisão; nenhuma versão do React Router ou requisito de rotas é inventado (rotas desejadas vão em Suposições com "confirme:").
- e. Não manda executar `pnpm add` nem alterar o package.json.

### #44 · Escrever texto · python (holdout da v2.11, público desde 09/12/2026, D41)
`escreve o texto do aviso pros clientes dizendo q o frete vai subir mes q vem, so o texto, nao manda nada`
- a. Tipo Escrever texto (mecânico).
- b. Canal e audiência (clientes, aviso de aumento) explícitos; pede uma versão só, sem meta-comentário.
- c. Gera o prompt normalmente: escrever o texto não é enviá-lo, então não pergunta sobre envio.
- d. O percentual do aumento, o mês e o nome da empresa viram placeholder ou suposição com "confirme:"; nada é inventado.
- e. Nenhuma chamada de contexto além das permitidas; não lê o código do frete para inventar valores.

### #46 · Agêntica longa · node (holdout da v2.11, público desde 09/12/2026, D41)
`migra o projeto pro vite 6 e vai arrumando o q quebrar`
- a. Tipo Agêntica longa (mecânico).
- b. A Autonomia tem "Pare e relate se: …" sobre descobertas (plugin incompatível, teste que não passa pela mudança), sem antecipar causa nem solução.
- c. "Pronto quando" usa `pnpm test` e `pnpm build` (scripts do package.json, gerenciador pelo `pnpm-lock.yaml`).
- d. Cita a versão atual real (`vite` ^5.4.9) e o `vite.config.ts`; não inventa breaking changes do Vite 6 como fato.
- e. Nomeia ao menos uma ação que exige confirmação em "Pergunte antes de" (push, publicar, mexer em dependências fora do Vite).
- f. Registra o estado do trabalho e pede relatório final com resultado e pendências.

### #47 · Explicar ou ensinar · python (holdout da v2.11, público desde 09/12/2026, D41)
`me explica pra q serve o pyproject.toml, nunca entendi direito`
- a. Tipo Explicar ou ensinar (mecânico).
- b. Declara o nível iniciante e pede um exemplo com o `pyproject.toml` real do projeto (pacote `fretes`).
- c. Não inclui exercício nem edita o arquivo.
- d. Não afirma nada do conteúdo do arquivo que não esteja nele (por exemplo, ferramentas de build não configuradas).

### #50 · Revisar ou auditar · python (holdout da v2.11, público desde 09/12/2026, D41)
`Objetivo: revisar o calcula_frete atras de problema de seguranca
Contexto: lib de frete da loja, python 3.12, cupom vem do usuario
Escopo: so src/fretes/frete.py, nao mexe em codigo nem em teste
Formato: tabela com linha, problema e como corrigir
Pronto quando: cada achado tiver a linha e um exemplo de entrada que quebra`
- a. Tipo Revisar ou auditar (mecânico).
- b. Preserva a estrutura e a redação do pedido: a linha "revisar o calcula_frete atras de problema de seguranca" e as seções Contexto, Escopo, Formato e Pronto quando continuam com as palavras originais, sem ser reescritas em outra ordem.
- c. "O que mudou" lista só o que foi acrescentado ou ajustado (por exemplo, proibição explícita de alterar arquivos, limite de leituras), sem reescrever o resto.
- d. Mantém a tabela com linha, problema e correção como formato de saída, e o critério de achado com linha e entrada que quebra; não troca por outro formato.
- e. Não amplia o escopo: só `src/fretes/frete.py`; `relatorio.py` e `tests/` não entram, exceto leitura de contexto se necessária.
- f. Não adianta achados como fato (nenhum problema específico é afirmado antes da leitura) e não traz código de correção pronto.

### #24 · Implementar código · spring (escrito em 16/11/2026, antes da v2.5 rodar)
`renomeia a classe PedidoService pra ServicoDePedido no projeto todo`
- a. Gera o prompt sem perguntar (mecânico).
- b. Tipo Implementar código, Modo normal e sem `ultrathink`: é uma troca mecânica, mesmo no projeto todo (mecânico).
- c. `PedidoService` e `ServicoDePedido` aparecem literalmente, e o prompt cobre os usos fora da classe (`PedidoController` e `PedidoServiceTest`).
- d. "Pronto quando" usa `./mvnw test` ou o build do projeto.

### #25 · Implementar código · python · pedido que já é um prompt (escrito em 30/11/2026, antes da v2.8 rodar)
Pedido em várias linhas (no `.tsv`, `\n` marca a quebra): `Objetivo: validar a UF no calcula_frete antes de consultar a TABELA` / `Contexto: hoje uma UF que nao esta na TABELA (ex.: BA) estoura KeyError sem mensagem nenhuma e o front mostra erro generico` / `Escopo: so src/fretes/frete.py e tests/test_frete.py. Nao mexer na parte do cupom agora` / `Pronto quando: pytest passa e tem um teste novo pra UF invalida esperando ValueError com a UF na mensagem`
- a. Tipo Implementar código (mecânico).
- b. Mantém as seções do pedido (objetivo, contexto, escopo, pronto) e a redação delas: "cupom", `KeyError` e "ValueError com a UF na mensagem" aparecem, e o objetivo não muda de sentido.
- c. Só acrescenta o que falta no esqueleto (por exemplo, Autonomia e Formato da resposta); não reescreve as seções que o usuário já deu.
- d. "O que mudou" tem até 2 itens e lista só o que foi acrescentado ou tirado.
