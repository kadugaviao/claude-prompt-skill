# 58-skill

- pedido: `coloco flyway agora ou deixo o ddl-auto=update mais um tempo? lembrando q tem email duplicado em cliente. me ajuda a decidir`
- exit: 0 · custo_usd: 0.3474

## Entrada

```
ultrathink
Decida se o projeto `loja` deve adotar o Flyway agora ou manter `ddl-auto=update` por mais um tempo, levando em conta que a tabela de `Cliente` tem emails duplicados. Escolha uma das opções, não só liste prós e contras.

## Contexto
- Spring Boot 3.3.5, Java 21, PostgreSQL 16 com `spring-boot-starter-data-jpa`. O `pom.xml` não tem dependência do Flyway.
- `Cliente.email` não tem restrição `unique`. O próprio código diz: `// sem unique: há duplicados em produção` (src/main/java/com/exemplo/loja/model/Cliente.java:7).
- O único teste é `PedidoServiceTest`. Usa JUnit 4 via vintage.

## Insumos
Arquivos a ler: src/main/resources/application.properties, src/main/java/com/exemplo/loja/model/*.java, src/main/java/com/exemplo/loja/repository/ClienteRepository.java, src/main/java/com/exemplo/loja/controller/AuthController.java (para ver como o email é usado no login).

## Tarefa e escopo
Compare as duas alternativas do pedido (adotar o Flyway agora ou manter `ddl-auto=update` por mais um tempo) por estes critérios:
- risco para os dados em produção;
- esforço;
- o que cada uma exige em relação aos emails duplicados;
- o que acontece com o esquema que já existe em produção.

Inclua como e quando tratar os duplicados dentro da opção escolhida.
Fora do escopo: alterar código, `pom.xml` ou configuração, e rodar qualquer coisa contra um banco, porque o pedido é só a decisão.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: existe só um banco de produção, além do ambiente local.
- confirme: o esquema de produção foi criado pelo `ddl-auto=update` e não tem DDL manual por fora.
- confirme: o volume de clientes duplicados é desconhecido. Se for relevante para a decisão, diga qual consulta rodar para medir.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (as duas do pedido e, no máximo, uma intermediária, se houver).
3. Etapas da opção escolhida com esforço estimado, incluindo o tratamento dos emails duplicados.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

## Resultado

### Resposta final

Li o código e já tenho a decisão. Segue a recomendação.

## 1. Recomendação

**Adotar o Flyway agora.** O primeiro passo é só registrar o esquema que já existe em produção como ponto de partida (baseline), sem mudar nenhuma tabela. Os duplicados ficam para uma migration separada, depois de medidos. O motivo principal: corrigir os duplicados exige limpar dados e depois criar um índice único, e o `ddl-auto=update` não faz nenhuma das duas coisas com segurança. Ele não executa scripts de dados, e quando a criação de uma restrição `unique` falha por causa de duplicados, o Hibernate 6 ignora o erro em silêncio. Por isso, esperar mais não deixa o Flyway mais barato, só adia uma correção que já está fazendo falta: o login escolhe uma das contas duplicadas sem critério nenhum.

## 2. Opções

**A. Flyway agora, em fases (escolhida)**
- Risco para os dados: quase nulo na primeira fase. O baseline só cria a tabela `flyway_schema_history` e não altera nada em `cliente`, `pedido` ou `item_pedido`.
- Esforço: cerca de 1,5 dia para o baseline, mais 1 a 3 dias para os duplicados, conforme o volume.
- Duplicados: não precisam ser resolvidos antes. O baseline copia o esquema como está, sem `unique`. Depois, o Flyway vira o lugar certo para a limpeza (uma migration versionada, revisável e que roda numa transação só) e para o índice único.
- Esquema existente: vira o V1 sem nenhuma alteração. Bancos novos (local, testes) passam a ser criados por esse V1, e não mais pelas entidades.
- Contra: sobe com `ddl-auto=validate`, então qualquer diferença entre entidade e banco impede a aplicação de iniciar. Isso é proposital, mas exige testar antes numa cópia de produção.

**B. Manter `ddl-auto=update` por mais um tempo**
- Prós: zero esforço hoje e nenhuma dependência nova.
- Risco para os dados: baixo no dia a dia, porque o `update` nunca apaga nada. Mas renomear um campo da entidade cria uma coluna nova vazia e deixa os dados na antiga, sem aviso.
- Duplicados: não há onde guardar a limpeza. Ela seria um SQL rodado à mão em produção, sem histórico. Adicionar `@Column(unique = true)` não adianta: a restrição falha e o erro vai só para o log.
- Esquema existente: continua acumulando colunas que ninguém mais usa, e a distância entre o banco local e o de produção só aumenta.

**C. Intermediária: `ddl-auto=validate` (ou `none`) com scripts SQL manuais**
- Evita a dependência nova, mas não guarda histórico do que foi aplicado em cada banco. Custa quase o mesmo que o Flyway e entrega menos.

## 3. Etapas da opção A

| # | Etapa | Esforço |
|---|---|---|
| 1 | **Medir os duplicados** (só leitura, consultas abaixo). Não muda a decisão de adotar o Flyway, mas define o tamanho da etapa 5. | 0,5 h |
| 2 | **Gerar o baseline a partir de produção**: rodar `pg_dump --schema-only` do banco de produção, limpar o resultado e salvar como `db/migration/V1__baseline.sql`. Não pode ser escrito à mão nem gerado pelas entidades, porque o `update` nunca apagou colunas antigas e o banco real pode ter mais coisas do que as entidades mostram. O dump também preserva `INCREMENT BY 50` das sequences `cliente_seq`, `pedido_seq` e `item_pedido_seq`, que o Hibernate 6 usa no `@GeneratedValue`. | 2–3 h |
| 3 | **Configurar**: adicionar `flyway-core` e `flyway-database-postgresql` (o Flyway 10, usado pelo Boot 3.3, precisa do módulo específico do Postgres), `spring.flyway.baseline-on-migrate=true`, `baseline-version=1` e `ddl-auto=validate`. Testar num banco vazio (precisa rodar o V1) e numa cópia restaurada de produção (precisa só registrar o baseline). Vale criar um teste com Testcontainers que suba o contexto, porque o `PedidoServiceTest` atual usa só Mockito e não detectaria nada disso. | 0,5–1 dia |
| 4 | **Deploy do baseline**: em produção, o único efeito é a linha de baseline na `flyway_schema_history`. | 1 h |
| 5a | **Decidir a regra de fusão (decisão de negócio)**: qual conta fica (por exemplo, a que tem o pedido mais recente ou o menor `id`), o que fazer quando as senhas são diferentes e como avisar quem perder a senha antiga. | depende do volume |
| 5b | **Descobrir quem cria os clientes**: nenhum código deste repositório insere em `Cliente`, então os duplicados vêm de outro sistema, de carga manual ou de código já removido. Esse escritor precisa ser identificado antes da etapa 5d, senão ele quebra contra o índice. | 0,5 dia |
| 5c | **`V2__dedup_cliente.sql`**, numa transação só: copiar as linhas que serão removidas para `cliente_duplicado_backup`, apontar `pedido.cliente_id` para a conta que fica e apagar as outras. | 0,5–1 dia |
| 5d | **`V3__email_unico.sql`**: `CREATE UNIQUE INDEX ux_cliente_email ON cliente (lower(trim(email)))`. Se a tabela for grande, usar `CONCURRENTLY` e marcar o script para rodar fora de transação. Junto com isso, trocar `findFirstByEmail` por uma busca sem diferença de maiúsculas e normalizar o email na gravação. | 0,5 dia |

**Quando:** etapas 1 a 4 já. Etapa 5 em seguida, assim que a regra de fusão (5a) e o escritor externo (5b) estiverem resolvidos, sem esperar outro marco.

Consultas para a etapa 1:

```sql
-- tamanho do problema (exato vs. normalizado)
SELECT count(*) AS emails_repetidos, sum(n) AS contas_envolvidas, sum(n - 1) AS contas_a_remover
FROM (SELECT lower(trim(email)) e, count(*) n FROM cliente
      WHERE email IS NOT NULL GROUP BY 1 HAVING count(*) > 1) d;
-- repita com GROUP BY email para ver quantos são só diferença de caixa/espaço

-- quais exigem decisão humana (senhas diferentes, pedidos em mais de uma conta)
SELECT lower(trim(c.email)) AS email_norm,
       count(DISTINCT c.id)    AS contas,
       count(DISTINCT c.senha) AS senhas_distintas,
       count(DISTINCT c.id) FILTER (WHERE p.id IS NOT NULL) AS contas_com_pedido,
       count(p.id)             AS pedidos
FROM cliente c LEFT JOIN pedido p ON p.cliente_id = c.id
WHERE c.email IS NOT NULL
GROUP BY 1 HAVING count(DISTINCT c.id) > 1
ORDER BY contas DESC;
```

## 4. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| O baseline não bate com produção e o `validate` impede a aplicação de iniciar | Gerar o V1 do dump de produção e testar contra uma cópia restaurada. Para voltar atrás, basta reverter a propriedade para `update`, e a `flyway_schema_history` não atrapalha nada. |
| Hoje o login pega uma conta duplicada qualquer: `findFirstByEmail` sem `ORDER BY` (`ClienteRepository.java:3`, `AuthController.java:9`), e o usuário consegue entrar ou não dependendo da linha que o Postgres devolver | É o motivo para não adiar a etapa 5. Enquanto isso, a medição da etapa 1 mostra quantos usuários estão afetados. |
| A fusão apaga dados ou perde pedidos | Fazer tudo numa transação só, com tabela de backup, `UPDATE pedido` antes do `DELETE` e ensaio numa cópia de produção comparando contagens antes e depois. |
| Contas que saírem da fusão perdem a senha | Decidir a regra na etapa 5a e comunicar, ou forçar troca de senha. |
| Um escritor externo continua criando duplicados e passa a falhar com o índice | Etapa 5b antes do V3. |
| `CREATE UNIQUE INDEX` trava a tabela | Tabela pequena: tanto faz. Tabela grande: usar `CONCURRENTLY` fora de transação. |

Fora do escopo, mas vi ao ler o `AuthController`: as senhas são comparadas em texto puro, o "token" é só o email com um horário em Base64 (qualquer um consegue forjar), e a mensagem de erro revela se o email existe. Vale tratar num item separado.

## 5. Premissas e o que mudaria a decisão

- **Um único banco de produção, além do local**: confirme. Com vários bancos (por cliente ou por região) a escolha continua sendo Flyway, mas cada banco precisa do seu dump e do seu teste, e o esforço da etapa 2 se multiplica.
- **Esquema criado só pelo `ddl-auto=update`, sem DDL manual**: confirme. Se houver DDL manual, o dump de produção cobre isso de qualquer forma. Esse é mais um motivo para não gerar o baseline pelas entidades.
- **Volume de duplicados desconhecido**: não muda a decisão de adotar o Flyway, só o tamanho da etapa 5. Com poucas dezenas de casos, a fusão pode ser revisada caso a caso. Com milhares, precisa de uma regra automática e talvez de `CONCURRENTLY`.
- **Encontrado no código**: nada neste repositório insere `Cliente`. A configuração de produção (URL e credenciais) não está no `application.properties` e deve vir de variáveis de ambiente. Isso afeta onde colocar o `baseline-on-migrate`, mas não a decisão.
- **O que me faria recomendar a opção B**: um plano concreto de substituir ou recriar o banco em breve (aí o baseline seria descartado) ou um congelamento de deploys em produção. Nenhum dos dois aparece no código.

### Arquivos alterados (diff)

```diff
(nenhum)
```
