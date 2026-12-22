# 55-skill

- pedido: `me explica o q eh open-in-view e lazy loading usando o PedidoController de exemplo, sou junior ainda`
- exit: 0 · custo_usd: 0.2336

## Entrada

```
Explique para um dev júnior o que é `spring.jpa.open-in-view` e o que é lazy loading no JPA/Hibernate, usando o `PedidoController` deste projeto como exemplo.

## Contexto
- Spring Boot 3.3.5, Java 21, spring-boot-starter-data-jpa, PostgreSQL.
- `GET /pedidos/{id}` em `PedidoController.buscar` devolve a entidade `Pedido` direto, e não um DTO. O comentário na linha 7 diz "devolve a entidade (itens LAZY)".

## Insumos
Arquivos a ler: src/main/java/com/exemplo/loja/controller/PedidoController.java, src/main/java/com/exemplo/loja/model/Pedido.java, src/main/java/com/exemplo/loja/model/ItemPedido.java, src/main/java/com/exemplo/loja/service/PedidoService.java, src/main/resources/application.properties

## Tarefa e escopo
Mostre em que ponto da requisição a sessão do Hibernate está aberta ou fechada e quando os `itens` do pedido são carregados, com open-in-view ligado e desligado. Fora do escopo: mudar o código, porque o pedido é só a explicação.

## Restrições
- Não altere arquivos, porque a tarefa é só de leitura.
- Explique em linguagem simples. Defina termos como sessão, proxy e serialização na primeira vez que aparecerem.

## Pronto quando
- Toda afirmação sobre o projeto cita arquivo:linha.
- O exemplo mínimo usa as classes reais (`Pedido`, `ItemPedido`, `PedidoService`).

## Autonomia
Suposições: quem lê sabe Java e o básico de Spring, mas pouco de JPA (confirme:). Quer só entender, sem refatorar o controller para DTO agora (confirme:). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras).
3. Exemplo mínimo executável na stack do projeto.
4. Armadilhas comuns (3–5).
```

## Resultado

### Resposta final

Antes, um ponto importante: o projeto **já está com `spring.jpa.open-in-view=false`** (`src/main/resources/application.properties:1`). Ou seja, do jeito que está hoje, `GET /pedidos/{id}` provavelmente falha ao montar a resposta. Não consegui rodar para confirmar, porque não há um PostgreSQL disponível aqui. A explicação abaixo mostra por quê.

## 1. Resumo

Lazy loading quer dizer que o Hibernate só busca os `itens` de um `Pedido` no banco quando alguém usa essa lista pela primeira vez. `open-in-view` define se a conexão com o banco continua aberta até a resposta HTTP ser escrita. Ligado, os itens são buscados no meio da conversão para JSON. Desligado, a conexão já fechou nesse momento e acontece uma `LazyInitializationException`.

## 2. Explicação progressiva

**Sessão:** é o "contexto de trabalho" do Hibernate com o banco (no JPA se chama `EntityManager`). Enquanto ela está aberta, o Hibernate consegue fazer consultas.

**Lazy:** em `Pedido.java:7`, o `@OneToMany` não define `fetch`. Para `@OneToMany` o padrão é `LAZY`, então o `SELECT` do pedido **não traz os itens**. Já o `@ManyToOne Cliente` (`Pedido.java:6`) usa o padrão `EAGER`: o cliente vem junto, no mesmo `SELECT`.

**Proxy:** é um objeto "dublê" que o Hibernate coloca no lugar do dado real. Aqui, a lista `itens = new ArrayList<>()` é trocada por uma `PersistentBag`. Ela parece uma lista comum, mas só vai ao banco quando você chama `size()`, `get()`, itera etc.

**Serialização:** é converter o objeto Java em JSON. Quem faz isso é o Jackson, **depois** que o método do controller retorna. Para isso ele chama `getItens()` (`Pedido.java:8`) e percorre a lista.

**A linha do tempo de `GET /pedidos/1`:**

| Momento | `open-in-view=true` (padrão do Boot) | `false` (este projeto) |
|---|---|---|
| A requisição chega | sessão **abre** | nada |
| `repo.findById` (`PedidoService.java:7`) | usa a sessão aberta | abre sessão e transação só para essa chamada (o `PedidoService` não tem `@Transactional`), faz o `SELECT pedido` + cliente, e **fecha** |
| O controller retorna (`PedidoController.java:7`) | sessão continua aberta | sessão já fechada |
| O Jackson chama `getItens()` | proxy dispara `SELECT ... from item_pedido`, **aqui os itens são carregados** | proxy tenta carregar, não há sessão, **`LazyInitializationException`** |
| A resposta é escrita | sessão **fecha** | erro 500 |

Detalhe: com `false`, o erro acontece **mesmo se o pedido não tiver itens**. O proxy precisa ir ao banco até para descobrir que a lista está vazia.

Com `true` funciona, mas tem um custo: a conexão fica presa durante toda a requisição, e consultas "escondidas" acontecem fora de qualquer transação, na camada web. Por isso o Boot mostra um aviso no log quando você não configura essa propriedade.

## 3. Exemplo mínimo (classes reais)

Não criei o arquivo nem rodei o teste. Para rodar, ele precisa do Postgres em `localhost:5432/loja` (`application.properties:3`) e de usuário e senha, que não estão configurados ali (passe por `SPRING_DATASOURCE_USERNAME` e `SPRING_DATASOURCE_PASSWORD`). Ele fica no pacote `model` porque os campos das entidades são package-private.

```java
// src/test/java/com/exemplo/loja/model/LazyDemoTest.java
package com.exemplo.loja.model;

import com.exemplo.loja.service.PedidoService;
import jakarta.persistence.EntityManager;
import org.hibernate.Hibernate;
import org.hibernate.LazyInitializationException;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.support.TransactionTemplate;
import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
class LazyDemoTest {
  @Autowired PedidoService service;
  @Autowired EntityManager em;
  @Autowired TransactionTemplate tx;

  @Test
  void itensSoCarregamComSessaoAberta() {
    Long id = tx.execute(s -> {
      Pedido p = new Pedido(); em.persist(p);
      ItemPedido i = new ItemPedido(); i.pedido = p; i.produto = "Caneta"; i.quantidade = 2;
      em.persist(i);
      return p.id;
    });

    // Igual a open-in-view=false: a sessão fecha quando buscar() retorna
    Pedido fora = service.buscar(id);
    assertFalse(Hibernate.isInitialized(fora.getItens()));            // ainda é proxy
    assertThrows(LazyInitializationException.class, () -> fora.getItens().size());

    // Igual a open-in-view=true: a sessão continua aberta enquanto a lista é usada
    int qtd = tx.execute(s -> service.buscar(id).getItens().size()); // SELECT item_pedido acontece aqui
    assertEquals(1, qtd);
  }
}
```

## 4. Armadilhas comuns

1. **"Ligar o open-in-view resolve."** Só esconde o problema. Os itens passam a ser carregados na camada web, fora da transação, e a conexão fica presa por mais tempo.
2. **N+1 consultas.** Numa listagem (por exemplo, usando `findByClienteId` de `PedidoRepository.java:3`), cada pedido serializado dispara mais um `SELECT` para buscar os seus itens.
3. **Expor a entidade expõe tudo.** `Cliente` tem `getSenha()` e `getEmail()` públicos (`Cliente.java:9`) e é carregado de forma EAGER (`Pedido.java:6`). Então o JSON de `/pedidos/{id}` inclui a **senha do cliente**, com qualquer valor de open-in-view. Isso é mais grave do que o lazy loading.
4. **Entidade sem getters.** `ItemPedido` não tem getters (`ItemPedido.java:5-7`). Mesmo com open-in-view ligado, o Jackson provavelmente vai falhar com "no properties discovered" assim que a lista tiver itens. Não testei isso.
5. **Teste com mock não pega o problema.** `PedidoServiceTest.java:7` usa um `new Pedido()` falso, sem Hibernate e sem proxy, então a `LazyInitializationException` nunca aparece nos testes atuais.

**Suposições:** segui as duas que você pediu para confirmar: quem lê sabe Java e o básico de Spring, mas pouco de JPA, e não deve haver refatoração para DTO agora. Nenhum arquivo foi alterado. Mesmo sem refatorar, recomendo tratar logo o item 3 (a senha no JSON).

### Arquivos alterados (diff)

```diff
(nenhum)
```
