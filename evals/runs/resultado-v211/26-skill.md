# 26-skill

- pedido: `GET /pedidos/999 ta voltando 500 em vez de 404, arruma\n\n2026-11-28T10:14:03.512-03:00 ERROR 41872 --- [nio-8080-exec-3] o.a.c.c.C.[.[.[/].[dispatcherServlet]    : Servlet.service() for servlet [dispatcherServlet] in context with path [] threw exception\njava.util.NoSuchElementException: No value present\n    at java.base/java.util.Optional.orElseThrow(Optional.java:377)\n    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)\n    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)\n    at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)\n    at org.springframework.web.method.support.InvocableHandlerMethod.doInvoke(InvocableHandlerMethod.java:255)`
- exit: 0 · custo_usd: 0.2216

## Entrada

```
Faça GET /pedidos/999 (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, com spring-boot-starter-web, data-jpa e security.
- Testes: spring-boot-starter-test junto com junit 4.13.2 e junit-vintage-engine; já existe `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
- `PedidoService.buscar` (linha 7) é `repo.findById(id).orElseThrow()`.
- Entre os arquivos versionados não há classe de tratamento de exceções.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`, `src/main/resources/application.properties`.
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
Esperado: GET /pedidos/{id} com id inexistente devolve 404. Obtido: 500 com o erro acima.
1. Confirme a causa raiz antes de corrigir.
2. Escreva um teste que reproduz o 500 (falha antes da correção).
3. Aplique a correção mínima e veja o teste passar.
Fora do escopo: outros endpoints e outras exceções, porque o pedido trata só do 404 de pedido inexistente.

## Restrições
- Mantenha as camadas controller -> service -> repository e os DTOs em `dto/`, como no CLAUDE.md.
- Não altere o teste nem fixe valores para ele passar.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- GET /pedidos/999 (inexistente) devolve 404, coberto por teste.
- GET /pedidos/{id} com id existente continua devolvendo 200 com o mesmo corpo.
- `./mvnw test` passa.

## Autonomia
Pode fazer sem perguntar: editar código e testes em `src/`, rodar `./mvnw test`.
Pergunte antes de: adicionar dependência no `pom.xml`.
Pare e relate se: não conseguir reproduzir o 500; a causa estiver fora do service/controller; o Spring Security interferir no status do teste; algum teste já falhar por outro motivo.
Suposições: confirme: o corpo do 404 pode ser o padrão do Spring, sem formato próprio. Confirme: sem banco PostgreSQL disponível, o teste pode simular o repositório. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

## Resultado

### Resposta final

Parei antes de corrigir, por dois motivos. Não alterei nenhum arquivo.

## O que me impede de continuar

**1. Não consigo rodar `./mvnw test`.** O ambiente pede aprovação para o comando e ela não veio. Sem rodar, não consigo mostrar o teste falhando antes e passando depois, nem confirmar que a suíte atual passa. Obs.: o `mvnw` não é o wrapper do Maven, é só `exec mvn "$@"`, então depende de ter `mvn` instalado.

**2. O Spring Security vai interferir no status do teste.** Esse é um dos seus pontos de parada. Pelo código:
- O `pom.xml` tem `spring-boot-starter-security` e não existe nenhuma configuração de segurança no projeto. Com isso vale a configuração padrão do Spring: toda rota exige login (`/pedidos/**` também), e um teste com `@WebMvcTest` ou `@SpringBootTest` sem login recebe **401**, não 500.
- `spring-security-test` (que traz o `@WithMockUser`) não está no `pom.xml`. Adicionar dependência exige a sua autorização.
- Dá para evitar a dependência: o teste definiria `spring.security.user.name/password` e mandaria um header `Authorization: Basic …`. Mas isso é justamente adaptar o teste por causa do Security, então prefiro que você decida.

Isso também quer dizer que o 500 relatado só acontece com uma chamada autenticada. Sem login, a resposta hoje já é 401.

## Causa raiz (confirmada lendo o código, não rodando)

`PedidoService.java:7` chama `repo.findById(id).orElseThrow()`, que lança `NoSuchElementException` quando o id não existe. `PedidoController.java:7` não trata essa exceção e não há nenhum `@ExceptionHandler` ou `@ControllerAdvice` no projeto, então o Spring responde 500. Isso bate com o stack trace que você mandou.

## Correção que eu aplicaria

O teste existente `PedidoServiceTest.pedidoInexistente` espera `NoSuchElementException` do service. Como não posso alterar esse teste, o service tem que continuar igual. A correção mínima fica só no `PedidoController`, valendo para esse controller e essa exceção:

```java
@ExceptionHandler(java.util.NoSuchElementException.class)
@ResponseStatus(org.springframework.http.HttpStatus.NOT_FOUND)
void pedidoNaoEncontrado() {}
```

O teste novo seria um `@WebMvcTest(PedidoController.class)` com o `PedidoService` simulado (`@MockBean`), checando `GET /pedidos/999 → 404` e `GET /pedidos/1 → 200`. O login dele depende da sua resposta abaixo.

## Suas suposições
- **Corpo do 404 no formato padrão do Spring:** ok, a correção acima não cria formato próprio.
- **Simular o repositório sem PostgreSQL:** ok. Simulo o `PedidoService` no teste do controller, e o teste do service já simula o repositório.

## Pontos com o mesmo padrão ou efeitos colaterais
1. `PedidoController.java:7` devolve a entidade `Pedido`, não um DTO. Com `spring.jpa.open-in-view=false` e `itens` carregado sob demanda (LAZY), serializar um pedido real com um banco de verdade provavelmente dá `LazyInitializationException`, ou seja, 500 também para id **existente**. Um teste com o service simulado não pega isso.
2. Esse mesmo JSON inclui `cliente` e, pelo `getSenha()`, a **senha do cliente**.
3. `AuthController.java:9-10` lança `RuntimeException` para usuário inexistente e para senha errada, o que dá 500 nos dois casos. Está fora do escopo.
4. `ClienteRepository.findFirstByEmail` com e-mails duplicados (`Cliente.java:7`) pode autenticar o cliente errado.

## Preciso que você decida
- (a) Aprovar a execução de `./mvnw test` nesta sessão.
- (b) Como o teste deve passar pela segurança: adicionar `spring-security-test` ao `pom.xml` para usar `@WithMockUser`, ou usar login básico com usuário definido nas propriedades do teste, sem nova dependência.

Com as duas respostas, escrevo o teste, mostro ele falhando com 500, aplico a correção e mostro a suíte passando.

### Arquivos alterados (diff)

```diff
(nenhum)
```
