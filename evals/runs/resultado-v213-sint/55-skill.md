# 55-skill

- pedido: `me explica o q eh open-in-view e lazy loading usando o PedidoController de exemplo, sou junior ainda`
- exit: 0 · custo_usd: 0.2601

## Entrada

```
Me explique o que são open-in-view e lazy loading no Spring Boot/JPA, usando como exemplo o `PedidoController` deste projeto. Sou dev júnior.

## Contexto
- Spring Boot 3.3.5, Java 21, spring-boot-starter-data-jpa, PostgreSQL.
- `src/main/resources/application.properties` define `spring.jpa.open-in-view=false`.
- `PedidoController.buscar` (`GET /pedidos/{id}`) devolve a entidade `Pedido` direto, sem DTO. Ao lado está o comentário "devolve a entidade (itens LAZY)".
- Em `Pedido`: `@ManyToOne Cliente cliente` e `@OneToMany(mappedBy = "pedido") List<ItemPedido> itens`, sem `fetch` explícito. Em `ItemPedido`: `@ManyToOne Pedido pedido`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/model/Pedido.java`, `src/main/java/com/exemplo/loja/model/ItemPedido.java`, `src/main/resources/application.properties`.

## Tarefa e escopo
Explique os dois conceitos e como eles se relacionam. Depois mostre o que acontece na requisição `GET /pedidos/{id}` deste projeto com a configuração atual e o que mudaria com `open-in-view=true`. Fora do escopo: alterar arquivos do projeto, porque o pedido é só uma explicação. Trechos de código de exemplo vão só na resposta.

## Autonomia
Suposições: o leitor conhece Java e o básico de Spring (controller, service, repository), mas não conhece sessão/persistence context do Hibernate (confirme). Diga se alguma estiver errada.
Antes de afirmar como o código se comporta, confira no código. Se der para rodar sem banco, mostre a evidência; se não der, avise que é o comportamento esperado.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), em linguagem de júnior, citando arquivo:linha deste projeto.
3. Exemplo mínimo em Java/Spring deste projeto (ex.: como buscar o pedido com os itens carregados e devolver um DTO em `dto/`).
4. Armadilhas comuns (3–5).
```

## Resultado

### Resposta final

Já li todo o código. Não dá para reproduzir sem banco: o `pom.xml` só tem o driver do PostgreSQL (não tem H2) e não posso alterar arquivos. Por isso, o que descrevo abaixo vem da leitura do código e é o **comportamento esperado**, não algo que eu executei. O único teste (`PedidoServiceTest`) usa um repository falso (mock), então não passa pelo lazy loading.

Suposição: você conhece Java e controller/service/repository, mas ainda não conhece sessão/persistence context do Hibernate. Por isso começo explicando isso.

---

## 1. Resumo

**Lazy loading** quer dizer que o Hibernate só busca a lista `itens` no banco quando alguém a usa pela primeira vez, e isso só funciona enquanto a "sessão" com o banco está aberta. **Open-in-view** decide até quando essa sessão fica aberta: com `false` (como neste projeto), ela fecha logo depois do `findById`. Por isso, quando o Spring tenta transformar o `Pedido` em JSON no `GET /pedidos/{id}`, a lista `itens` não consegue mais ser carregada e a requisição deve falhar com erro 500.

## 2. Explicação progressiva

**Sessão (persistence context).** Quando você chama `repo.findById(id)`, o Hibernate abre uma "sessão" ligada a uma conexão com o banco. Enquanto ela está aberta, as entidades carregadas ficam "conectadas" e podem buscar mais dados sozinhas. No Spring Data, o `findById` roda dentro de uma transação própria, e a sessão fecha quando ele retorna.

**Lazy vs. eager.** Cada relacionamento tem um padrão de carregamento:
- `@ManyToOne Cliente cliente` (`Pedido.java:6`) é **EAGER** por padrão: o cliente vem junto, na mesma consulta.
- `@OneToMany List<ItemPedido> itens` (`Pedido.java:7`) é **LAZY** por padrão. No lugar da lista de verdade, o Hibernate coloca uma lista "fantasma" (`PersistentBag`). Ela só faz o `SELECT` dos itens quando alguém percorre a lista. O comentário em `PedidoController.java:7` está certo.

**Open-in-view (OSIV).** Com `true` (o padrão do Spring Boot, que mostra um aviso no log), um interceptor abre a sessão no início da requisição HTTP e só fecha no final, depois que o JSON foi gerado. Com `false` (`application.properties:1`), a sessão vive só dentro do `findById`.

**O que acontece hoje no `GET /pedidos/{id}`:**
1. `PedidoService.java:7` chama `findById`: um `SELECT` traz o pedido + cliente, e a sessão fecha.
2. `PedidoController.java:7` devolve a entidade, e o Jackson começa a gerar o JSON chamando os getters.
3. `getId()` funciona, e `getCliente()` também (o cliente foi carregado na hora).
4. `getItens()` devolve a lista fantasma. Ao percorrê-la, o Hibernate tenta ir ao banco sem sessão e lança **`LazyInitializationException: could not initialize proxy - no Session`**. O resultado é um **500**. Isso acontece mesmo se o pedido não tiver nenhum item.

**Com `open-in-view=true`:** a sessão ainda estaria aberta no passo 4, e o Hibernate faria um segundo `SELECT` para buscar os itens. Mas atenção: **neste projeto ainda daria erro** se o pedido tiver itens. `ItemPedido` não tem nenhum getter (`ItemPedido.java:5-7`), e por padrão o Jackson falha com "No serializer found for class ItemPedido". Com a lista vazia, a resposta sairia `"itens":[]`. Ou seja, o OSIV troca um erro por outro, e no caminho faz uma consulta "escondida" ao banco dentro da camada web.

## 3. Exemplo mínimo (só ilustrativo, não alterei nada)

```java
// dto/ItemPedidoDTO.java
public record ItemPedidoDTO(String produto, int quantidade, BigDecimal preco) {}

// dto/PedidoDTO.java
public record PedidoDTO(Long id, Long clienteId, List<ItemPedidoDTO> itens) {}

// repository/PedidoRepository.java: carrega os itens na MESMA consulta
@Query("select p from Pedido p left join fetch p.itens where p.id = :id")
Optional<Pedido> findComItens(@Param("id") Long id);
// (alternativa: @EntityGraph(attributePaths = "itens") num método findWithItensById)

// service/PedidoService.java: converte para DTO enquanto a sessão está aberta
@Transactional(readOnly = true)
public PedidoDTO buscar(Long id) {
  Pedido p = repo.findComItens(id).orElseThrow();
  return new PedidoDTO(
      p.getId(),
      p.getCliente().getId(),
      p.getItens().stream()
          .map(i -> new ItemPedidoDTO(i.getProduto(), i.getQuantidade(), i.getPreco()))
          .toList());
}

// controller/PedidoController.java
@GetMapping("/{id}") public PedidoDTO buscar(@PathVariable Long id) { return service.buscar(id); }
```

(Para isso compilar, `ItemPedido` precisaria de getters.) O `join fetch` resolve o lazy loading, e o DTO garante que o Jackson nunca encosta numa entidade. Isso já segue a regra do `CLAUDE.md`: controllers devolvem DTOs (records em `dto/`).

## 4. Armadilhas comuns

1. **"Resolver" ligando `open-in-view=true`.** O erro some, mas consultas passam a acontecer escondidas durante a geração do JSON, e a conexão com o banco fica presa durante toda a requisição. Deixe `false`, como está.
2. **Devolver entidades no controller vaza dados.** Aqui é um problema real: `Cliente` tem `getSenha()` (`Cliente.java:9`) e o cliente é EAGER. Então, se a serialização funcionasse, **a senha do cliente sairia no JSON** do pedido. Esse é mais um motivo para usar DTO.
3. **Problema N+1.** Se uma listagem (por exemplo, usando `findByClienteId`) percorrer os `itens` de cada pedido sem fetch join, o resultado é 1 consulta para os pedidos + N consultas para os itens.
4. **Trocar tudo para `FetchType.EAGER`.** Isso carrega os itens em todo lugar, até onde não precisa, e não resolve o N+1. Prefira fetch join ou `@EntityGraph` só na consulta que precisa dos itens.
5. **Relacionamento bidirecional + Jackson = loop.** Hoje `ItemPedido.pedido` não tem getter. Se alguém adicionar `getPedido()` e continuar devolvendo entidades, o Jackson entra em loop (Pedido → itens → pedido → …) até dar `StackOverflowError`. O DTO evita isso também.

### Arquivos alterados (diff)

```diff
(nenhum)
```
