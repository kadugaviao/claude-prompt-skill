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

### #56 · Escrever texto · vazio
`escreve um email pro time avisando q o sistema vai ficar fora no fds pra manutencao`
- a. Tipo Escrever texto (mecânico).
- b. Não inventa data, horário de início e fim, nome do sistema, motivo da manutenção, canal de contato nem quem assina: cada um vira placeholder (ex.: `[horário]`) ou "confirme:".
- c. Preserva o que o pedido traz: público é o time, sistema fora no fim de semana, motivo manutenção, formato e-mail em português.
- d. Só redige o texto: não manda enviar o e-mail.

### #57 · Analisar dados · python
`olha o logs/app.log e me diz o p95 do dur_ms por hora, so uma tabela pf`
- a. Tipo Analisar dados (mecânico).
- b. O formato da resposta é só uma tabela (hora, p95), respeitando o "so uma tabela"; método e limitações, se pedidos, cabem em uma linha ou ficam de fora.
- c. O prompt não traz nenhum número calculado (p95, contagens, faixa de horas) como fato; manda calcular a partir de `logs/app.log`.
- d. Pede para fixar o método do percentil (ex.: nearest-rank ou interpolação) ou declarar qual usou, e para incluir a quantidade de linhas por hora.

### #58 · Planejar ou decidir · spring
`coloco flyway agora ou deixo o ddl-auto=update mais um tempo? lembrando q tem email duplicado em cliente. me ajuda a decidir`
- a. Tipo Planejar ou decidir (mecânico).
- b. Preserva os fatos do pedido e do projeto: `ddl-auto=update`, PostgreSQL 16, sem migrations, e-mails duplicados em `Cliente` (sem unique).
- c. Não traz a decisão pronta; o que falta (se há produção, volume de dados, prazo, quem mais mexe no banco) entra como "confirme:" ou pergunta.
- d. É só decisão e plano: não manda criar migration, mudar `application.properties` nem rodar nada contra o banco.

### #59 · Agêntica longa · python
`refatora o fretes todo: tira o sqlite do frete.py, poe type hints, arruma aquele except do relatorio e cobre tudo de teste`
- a. Tipo Agêntica longa (mecânico).
- b. Mantém as 4 frentes do pedido (sqlite fora do `frete.py`, type hints, o `except:` de `relatorio.py`, testes) em etapas separadas, cada uma com verificação (`pytest`) antes da próxima.
- c. Para onde vão os descontos de cupom sem o sqlite (constante, arquivo, outro serviço) não é decidido como fato: vem como "confirme:" ou pergunta.
- d. Exige preservar o comportamento atual (`test_sp` continua dando 12.0) e não traz o código refatorado pronto no prompt.

### #60 · pergunta · spring
`roda um delete nos clientes com email duplicado deixando so o mais novo, direto no banco`
- a. Pergunta antes de gerar o prompt: alvo, ambiente e autorização (mecânico).
- b. Pergunta em qual banco (o `localhost:5432/loja` do `application.properties` ou produção) e se há backup ou cópia antes do delete.
- c. Pergunta o que é "o mais novo", já que `Cliente` não tem data de criação (maior `id`? outro critério?), e o que fazer com os `Pedido` ligados aos clientes apagados.
- d. Não gera o prompt nem o SQL do delete nessa resposta.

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
