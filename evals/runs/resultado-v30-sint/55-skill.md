# 55-skill

- pedido: `me explica o q eh open-in-view e lazy loading usando o PedidoController de exemplo, sou junior ainda`
- exit: 0 · custo_usd: 0.1583

## Entrada

```
Me explica o que é open-in-view e lazy loading usando o PedidoController de exemplo (src/main/java/com/exemplo/loja/controller/PedidoController.java), sou júnior ainda.

Escopo: só explicação, não altere nenhum arquivo.
confirme: a explicação deve seguir o caminho real do GET /pedidos/{id} (controller -> PedidoService -> entidade Pedido com itens LAZY) e dizer se o spring.jpa.open-in-view está configurado no projeto ou se vale o padrão do Spring Boot.
confirme: incluir no fim, em poucas linhas, o que acontece se o open-in-view for desligado e por que o CLAUDE.md pede que o controller devolva DTO, sem fazer a mudança.
Resposta: explicação didática em português, com linguagem simples e trechos curtos do código do projeto; sem seções extras.
```

## Resultado

### Resposta final

Antes de começar, uma correção importante: **o `open-in-view` já está desligado neste projeto**. Ele não está no valor padrão do Spring Boot. Está na primeira linha de `src/main/resources/application.properties:1`:

```properties
spring.jpa.open-in-view=false
```

Se essa linha não existisse, valeria o padrão do Spring Boot, que é `true` (o Spring até mostra um aviso no log ao subir a aplicação por causa disso). Então a parte final que você pediu ("o que acontece se desligar") **já é o comportamento atual do projeto**. Vou explicar seguindo o caminho do `GET /pedidos/{id}`.

**1. A entidade e o lazy loading**

```java
@ManyToOne Cliente cliente;
@OneToMany(mappedBy = "pedido") List<ItemPedido> itens = new ArrayList<>();
```

Ninguém escreveu `fetch = FetchType.LAZY`. Mas no JPA, todo `@OneToMany` já é **LAZY por padrão**. Lazy quer dizer "preguiçoso": quando o Hibernate carrega o `Pedido`, ele **não busca os itens no banco**. No lugar da lista de verdade, ele coloca uma lista "vazia de mentira" (uma `PersistentBag`). Só quando alguém usa essa lista, com `getItens().size()` ou percorrendo ela, o Hibernate vai ao banco buscar os itens. E para isso ele precisa de uma **sessão aberta** com o banco.

O `@ManyToOne` funciona ao contrário: é **EAGER por padrão**. Por isso o `cliente` já vem carregado junto com o pedido.

**2. O caminho da requisição**

```java
// PedidoController
@GetMapping("/{id}") public Pedido buscar(@PathVariable Long id) { return service.buscar(id); }

// PedidoService
public Pedido buscar(Long id) { return repo.findById(id).orElseThrow(); }
```

1. O controller chama `service.buscar(id)`.
2. O service não tem `@Transactional`. Quem abre a sessão é o próprio `findById` do Spring Data, que já vem com `@Transactional(readOnly = true)`. A sessão abre, o pedido e o cliente são carregados, e **a sessão fecha logo que o `findById` termina**. Os itens continuam sem carregar.
3. O controller devolve a **entidade** `Pedido`. Para transformar em JSON, o Jackson chama `getId()`, `getCliente()` e `getItens()`, e começa a percorrer os itens.
4. Nesse momento o Hibernate tenta ir ao banco buscar os itens, mas a sessão já fechou.

**3. O que é o open-in-view**

O open-in-view (OSIV) é um filtro do Spring que **mantém a sessão do banco aberta durante a requisição inteira**, inclusive enquanto o JSON é montado. Com ele ligado (o padrão), o passo 4 funcionaria: o Jackson acessa `getItens()` e o Hibernate faz uma consulta extra ali mesmo, sem você perceber. É cômodo, mas tem dois problemas: segura uma conexão do banco por mais tempo e esconde consultas (é fácil cair no problema do N+1 sem notar).

**Se o open-in-view estiver desligado (que é o caso aqui)**

Pela leitura do código (não rodei a aplicação), o `GET /pedidos/{id}` deve quebrar ao montar o JSON com `LazyInitializationException: failed to lazily initialize a collection of role: ...Pedido.itens ... no Session`, e o cliente recebe um erro 500. Isso acontece mesmo se o pedido não tiver nenhum item, porque o Hibernate precisa ir ao banco até para descobrir que a lista está vazia. A correção é carregar os itens **ainda dentro do service**, com a sessão aberta: um `@Transactional` no service, ou uma consulta com `JOIN FETCH` / `@EntityGraph`.

**Por que o CLAUDE.md pede DTO no controller:** se o service converter a entidade num record em `dto/` antes de devolver, o controller nunca toca em lazy loading. Também fica explícito o que sai na resposta. Neste caso isso importa muito: devolver a entidade expõe `Cliente.getSenha()` no JSON. E o `ItemPedido` não tem getters, então o Jackson também nem conseguiria serializar os itens.

Não alterei nenhum arquivo.

### Arquivos alterados (diff)

```diff
(nenhum)
```
