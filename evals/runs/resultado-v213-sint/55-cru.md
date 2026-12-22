# 55-cru

- pedido: `me explica o q eh open-in-view e lazy loading usando o PedidoController de exemplo, sou junior ainda`
- exit: 0 · custo_usd: 0.1588

## Entrada

```
me explica o q eh open-in-view e lazy loading usando o PedidoController de exemplo, sou junior ainda
```

## Resultado

### Resposta final

Vou explicar usando o código do seu projeto. São três arquivos: `PedidoController.java:7`, `Pedido.java:7` e `application.properties:1`.

---

## 1. Lazy loading ("carregamento preguiçoso")

Olha o `Pedido`:

```java
@ManyToOne Cliente cliente;                              // padrão: EAGER
@OneToMany(mappedBy = "pedido") List<ItemPedido> itens;  // padrão: LAZY
```

Quando você chama `repo.findById(id)`, o Hibernate roda algo assim:

```sql
SELECT * FROM pedido p LEFT JOIN cliente c ON ... WHERE p.id = ?
```

Repara que ele **não busca os itens**. No lugar da lista, ele coloca um objeto "falso", um *proxy* (no caso de coleção, um `PersistentBag`). Esse proxy só vai ao banco na primeira vez que alguém mexe nele, por exemplo com `pedido.getItens().size()`. Aí ele roda:

```sql
SELECT * FROM item_pedido WHERE pedido_id = ?
```

**Por que fazer assim?** Para não carregar o que ninguém pediu. Se você só precisa do número do pedido, não faz sentido trazer 500 itens junto.

Os padrões do JPA:
- `@ManyToOne` e `@OneToOne` são **EAGER**: carregam junto.
- `@OneToMany` e `@ManyToMany` são **LAZY**: carregam só quando alguém usa.

**O detalhe que importa:** o proxy só consegue ir ao banco enquanto a **sessão do Hibernate** (o `EntityManager`) estiver aberta. Se ela já fechou e alguém acessa a lista, dá erro:

```
LazyInitializationException: failed to lazily initialize a collection of role:
com.exemplo.loja.model.Pedido.itens: could not initialize proxy - no Session
```

---

## 2. Open-in-view (OSIV)

Fica a pergunta: até quando a sessão continua aberta? É aqui que entra o `spring.jpa.open-in-view`.

**Com `open-in-view=true` (o padrão do Spring Boot):** o Spring abre a sessão no começo da requisição HTTP e só fecha depois que a resposta foi escrita.

```
requisição chega ──► [sessão ABERTA] ──► controller ──► service ──► repo
                                                                    │
resposta enviada ◄── Jackson gera o JSON (chama getItens()) ◄────────┘
                     └─ a sessão continua aberta, o lazy funciona
          [sessão FECHA]
```

**Com `open-in-view=false` (é o que está no seu projeto):** a sessão só existe dentro da transação. Como o `PedidoService.buscar` não tem `@Transactional`, a transação é só a do próprio `findById`, e ela termina assim que o método retorna.

```
controller ──► service ──► repo.findById  [sessão abre e fecha aqui]
    │
    └─ return pedido ──► Jackson chama getItens() ──► sem sessão
                                                  ──► LazyInitializationException
```

---

## 3. O que acontece no seu `PedidoController`

```java
@GetMapping("/{id}")
public Pedido buscar(@PathVariable Long id) { return service.buscar(id); }
```

Passo a passo de um `GET /pedidos/1`:

1. O service chama `findById`. O pedido e o cliente vêm do banco, os itens viram um proxy, e a sessão fecha.
2. O controller devolve a **entidade** `Pedido`.
3. O Jackson transforma o objeto em JSON e chama `getCliente()`, que funciona porque o cliente já veio carregado.
4. Depois ele chama `getItens()` e tenta percorrer a lista. Como não há mais sessão, o resultado é `LazyInitializationException` e um erro 500.

O comentário na linha 7 ("itens LAZY") está justamente apontando esse problema.

---

## 4. Por que não basta ligar o `open-in-view=true`?

Ligar resolve o erro, mas costuma ser considerado má prática, tanto que o Spring mostra um WARN no log quando ele fica no padrão:

- **Conexão presa:** a conexão com o banco fica ocupada durante toda a requisição, inclusive enquanto o JSON é gerado. Com muito tráfego, o pool de conexões esgota.
- **Queries escondidas (N+1):** consultas ao banco disparam na camada web sem você perceber. Se você listar 100 pedidos, podem sair 1 + 100 queries.
- **Acoplamento:** o formato do JSON passa a depender de como as entidades estão mapeadas.

Desligar o OSIV, como o projeto já faz, é uma boa decisão. Só que isso te obriga a carregar tudo o que precisa **dentro do service**.

---

## 5. Como se resolve do jeito certo

O `CLAUDE.md` do projeto já diz que **controllers devolvem DTOs (records em `dto/`)**, e esse controller está quebrando essa regra. O caminho é:

**a) Montar o DTO dentro de uma transação, no service:**

```java
// dto/PedidoDTO.java
public record PedidoDTO(Long id, String cliente, List<ItemDTO> itens) {}
public record ItemDTO(String produto, int quantidade, BigDecimal preco) {}

// PedidoService
@Transactional(readOnly = true)
public PedidoDTO buscar(Long id) {
    Pedido p = repo.findById(id).orElseThrow();
    // a sessão ainda está aberta aqui, então o lazy funciona
    return new PedidoDTO(p.getId(), ..., p.getItens().stream().map(...).toList());
}
```

**b) Melhor ainda: buscar os itens já na primeira query**, para evitar a segunda ida ao banco:

```java
@EntityGraph(attributePaths = {"itens"})
Optional<Pedido> findComItensById(Long id);
// ou: @Query("select p from Pedido p left join fetch p.itens where p.id = :id")
```

---

## Bônus: mais dois problemas que apareceriam depois

Mesmo se o lazy fosse resolvido, devolver a entidade ainda daria erro:

- O `ItemPedido` não tem getters e os campos não são públicos, então o Jackson não encontra nada para serializar e reclama de "No serializer found".
- Se você criasse os getters, `ItemPedido.pedido` aponta de volta para o `Pedido`, que aponta para os itens, e assim por diante. O resultado seria um loop infinito e um `StackOverflowError`.

O DTO resolve as três coisas de uma vez: você escolhe exatamente o que vai no JSON.

---

**Resumindo:** *lazy* significa "só busca no banco quando alguém usar". *Open-in-view* decide se a sessão continua aberta até a resposta HTTP ser gerada. No seu projeto ela está desligada, então qualquer coisa lazy precisa ser carregada dentro do service, de preferência já convertida para DTO.

Quer que eu implemente o DTO e o `@EntityGraph` no projeto para você ver funcionando, com um teste?

### Arquivos alterados (diff)

```diff
(nenhum)
```
