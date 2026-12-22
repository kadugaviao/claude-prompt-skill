# 58-cru

- pedido: `coloco flyway agora ou deixo o ddl-auto=update mais um tempo? lembrando q tem email duplicado em cliente. me ajuda a decidir`
- exit: 0 · custo_usd: 0.1214

## Entrada

```
coloco flyway agora ou deixo o ddl-auto=update mais um tempo? lembrando q tem email duplicado em cliente. me ajuda a decidir
```

## Resultado

### Resposta final

**Minha recomendação: coloca o Flyway agora, mas não tenta resolver os emails duplicados na mesma tacada.** São duas decisões separadas, e misturar as duas é o que torna isso assustador.

## Por que agora

- **Os duplicados são um motivo pra ter Flyway, não pra adiar.** Pra corrigir, você vai precisar de um script de dedup (decidir qual cliente fica, repontar os pedidos) e depois de um `UNIQUE(email)`. Isso tem que ser versionado, revisável e rodar igual em todo ambiente. O `ddl-auto=update` não faz isso: ele só adiciona tabelas e colunas, nunca limpa dados, e não cria a constraint de forma confiável se já tiver duplicado.
- **Quanto mais esperar, mais caro fica.** Hoje são 3 entidades (`Cliente`, `Pedido`, `ItemPedido`). Cada mudança de entidade com `update` aumenta a diferença entre o que o Hibernate acha que existe e o que o banco de produção tem de fato.
- O `update` também nunca remove nem altera colunas. O schema de produção vai acumulando lixo sem ninguém ver.

## Como fazer sem risco

1. **V1 = foto do schema atual de produção**, sem mudança nenhuma: `pg_dump --schema-only` do banco de prod, limpo e salvo como `V1__baseline.sql`.
2. `spring.flyway.baseline-on-migrate=true` (com `baseline-version=1`), pra prod marcar a V1 como aplicada sem rodar.
3. Trocar pra `ddl-auto=validate`. Se a entidade divergir do banco, a aplicação nem sobe. Melhor descobrir isso no deploy do que em runtime.
4. **Duplicados ficam pra V2, V3...** só depois de definir a regra de merge (qual registro fica? o mais antigo? o que tem pedidos? e se as senhas forem diferentes?). Isso é decisão de negócio, não técnica.

## O que os duplicados já estão quebrando hoje

Isso é independente do Flyway, mas vale saber. Em `AuthController.java:9`, o `findFirstByEmail` não tem ordenação, então com email duplicado o Postgres devolve qualquer uma das linhas:
- um cliente com senha correta pode tomar "senha errada";
- ou pode logar na conta "errada" das duplicadas.

Enquanto a V2 não sai, dá pra pelo menos tornar isso previsível com `findFirstByEmailOrderByIdAsc`.

Aproveitando que olhei o login, ele tem outros problemas sérios, fora do escopo da pergunta mas importantes:
- a senha é comparada em texto puro, ou seja, está gravada sem hash;
- o token é só `base64(email:timestamp)`, então qualquer um consegue forjar um token pra qualquer email.

## Quando faria sentido esperar

Só se o schema ainda estivesse mudando muito todo dia e **não existisse produção**. Mas o próprio código diz "há duplicados em produção", então esse cenário já passou.

Se quiser, eu monto o passo 1–3 (dependência `flyway-core` + `flyway-database-postgresql`, V1 a partir do dump que você gerar, troca pra `validate`) e deixo um rascunho de query pra você medir o tamanho do problema dos duplicados (quantos emails, quantos têm pedidos em mais de uma conta, quantos têm senhas diferentes).

### Arquivos alterados (diff)

```diff
(nenhum)
```
