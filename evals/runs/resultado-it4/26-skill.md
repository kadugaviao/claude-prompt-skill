# 26-skill

- pedido: `GET /pedidos/999 ta voltando 500 em vez de 404, arruma\n\n2026-11-28T10:14:03.512-03:00 ERROR 41872 --- [nio-8080-exec-3] o.a.c.c.C.[.[.[/].[dispatcherServlet]    : Servlet.service() for servlet [dispatcherServlet] in context with path [] threw exception\njava.util.NoSuchElementException: No value present\n    at java.base/java.util.Optional.orElseThrow(Optional.java:377)\n    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)\n    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)\n    at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)\n    at org.springframework.web.method.support.InvocableHandlerMethod.doInvoke(InvocableHandlerMethod.java:255)`
- exit: 0 · custo_usd: 0.3479

## Entrada

```
Faça `GET /pedidos/{id}` responder 404 em vez de 500 quando o pedido não existe (ex.: `GET /pedidos/999`).

## Contexto
- Spring Boot 3.3.5, Java 21, spring-boot-starter-web, data-jpa e security.
- Os testes usam JUnit 4 (`junit` 4.13.2 + `junit-vintage-engine`) junto com o spring-boot-starter-test.
- `PedidoService.buscar` (linha 7) chama `repo.findById(id).orElseThrow()`. `PedidoController.buscar` devolve a entidade `Pedido` direto, sem DTO.
- Já existe um teste: `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`, `src/main/java/com/exemplo/loja/repository/PedidoRepository.java`.

<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

Esperado: 404 quando o id não existe. Obtido: 500 (`Servlet.service() ... threw exception`).

## Tarefa e escopo
1. Confirme a causa raiz antes de mexer em qualquer coisa.
2. Escreva um teste que falhe hoje, porque `GET /pedidos/999` não devolve 404, e que passe depois da correção.
3. Aplique a correção mínima.
Fora do escopo: trocar a entidade por DTO no controller e mexer nos itens LAZY. São problemas reais (o CLAUDE.md pede DTOs), mas não fazem parte deste bug. Cite-os em efeitos colaterais.

## Restrições
- Não altere o teste nem fixe valores só para ele passar.
- Siga as camadas controller -> service -> repository.
- Escreva o teste no estilo dos que já existem (JUnit 4/vintage), a menos que o projeto mostre outro padrão.

## Pronto quando
- `./mvnw test` passa, incluindo o teste novo.
- Para um id inexistente a resposta é 404. Um id que existe continua com 200 e o mesmo corpo de hoje.

## Autonomia
Pode fazer sem perguntar: editar os arquivos de `service/`, `controller/` e `src/test/`, e criar uma classe nova se a correção precisar.
Pergunte antes de: adicionar uma dependência ao `pom.xml`.
Pare e relate se: o 500 não se reproduzir; a causa estiver fora de `PedidoService`/`PedidoController` (ex.: configuração do Spring Security); algum teste falhar por outro motivo; o teste precisar de um PostgreSQL rodando.
Suposições (diga se alguma estiver errada):
- confirme: o formato do corpo do 404 fica no padrão do Spring Boot, sem um JSON de erro customizado.
- confirme: outros pontos com o mesmo `orElseThrow()` sem argumento só entram na lista de efeitos colaterais, não são corrigidos agora.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

## Resultado

### Resposta final

`GET /pedidos/999` agora responde 404 em vez de 500. Os 4 testes passam, contando os 2 que já existiam. Não fiz commit.

## 1. Causa raiz
`PedidoService.java:7` chamava `repo.findById(id).orElseThrow()` sem argumento, e isso lança `NoSuchElementException`. Não existe nenhum `@ControllerAdvice`, `@ExceptionHandler` nem `@ResponseStatus` no projeto, então essa exceção chegava ao servlet sem tratamento e virava 500. O novo teste reproduziu o problema antes da correção: `ServletException: Request processing failed: java.util.NoSuchElementException: No value present`. O Spring Security não tem relação com a causa: não há `SecurityFilterChain` customizada.

## 2. Correção mínima
- **Classe nova** `service/PedidoNaoEncontradoException.java`: estende `NoSuchElementException` e tem a anotação `@ResponseStatus(HttpStatus.NOT_FOUND)`.
- **`PedidoService.buscar`**: passou a usar `orElseThrow(() -> new PedidoNaoEncontradoException(id))`.

A exceção estende `NoSuchElementException` para que o teste existente `PedidoServiceTest.pedidoInexistente` continue passando sem alteração, já que ele espera esse tipo. O controller não mudou. O corpo do 404 segue o padrão do Spring Boot, sem JSON customizado, o que confirma sua suposição.

## 3. Teste que reproduz
Arquivo novo: `src/test/java/com/exemplo/loja/controller/PedidoControllerTest.java`. É JUnit 4 com `SpringRunner` e `@WebMvcTest`. Controller e service são os reais; só o repositório é mock (`@MockBean`), então não precisa de PostgreSQL.
- `pedidoInexistenteResponde404`: `GET /pedidos/999` precisa responder 404.
- `pedidoExistenteResponde200`: `GET /pedidos/1` precisa responder 200 com o corpo exato `{"id":null,"cliente":null,"itens":[]}`. Esse teste já passava antes da correção, então fixa o corpo atual como referência.

Resultado de `./mvnw -q test`:
- **Antes:** `Tests run: 4, Failures: 0, Errors: 1`. O teste do 404 falhava com `NoSuchElementException: No value present`.
- **Depois:** `PedidoControllerTest` 2/2 e `PedidoServiceTest` 2/2, sem falhas (conferido nos relatórios do surefire).

O teste tem duas limitações:
- **Segurança desligada:** usa `addFilters = false` porque o `spring-security-test` (`@WithMockUser`) não está no `pom.xml`. Se quiser os filtros ligados no teste, preciso da sua autorização para adicionar essa dependência.
- **Sem a página `/error`:** o MockMvc verifica o status, mas não passa pelo encaminhamento interno para `/error`, que é onde o Boot monta o corpo padrão. Não subi a aplicação real para conferir isso.

Não há classe `@SpringBootApplication` no repositório, então o teste declara as classes do contexto com `@ContextConfiguration`.

## 4. Efeitos colaterais e pontos com o mesmo padrão
1. **Entidade no controller:** `PedidoController.java:7` devolve a entidade `Pedido` em vez de um DTO, ao contrário do que o CLAUDE.md pede. Ficou fora do escopo.
2. **Itens LAZY:** com `spring.jpa.open-in-view=false`, serializar `itens` (LAZY) fora da transação pode gerar `LazyInitializationException`, ou seja, outro 500, para pedidos reais que têm itens. O teste não pega isso porque usa um `Pedido` em memória. Ficou fora do escopo.
3. **Mesmo padrão no `AuthController`:** `AuthController.java:9-10` lança `RuntimeException` genérica quando o usuário não existe ou a senha está errada, o que dá 500 em vez de 401. A mensagem também revela se o email existe. Só registrei, como você pediu; não corrigi. Não encontrei outro `orElseThrow()` sem argumento.
4. **Mais problemas no `AuthController`:** compara a senha em texto puro, e o "token" é só `email:timestamp` em Base64, sem assinatura. Além disso, `findFirstByEmail` com emails duplicados (comentário em `Cliente.java:7`) pega um cliente arbitrário.
5. **Escopo do 404:** só `PedidoNaoEncontradoException` vira 404. Qualquer outra `NoSuchElementException` continua dando 500, de propósito, para não mascarar outros bugs.

### Arquivos alterados (diff)

```diff
.../loja/service/PedidoNaoEncontradoException.java |   6 ++
 .../com/exemplo/loja/service/PedidoService.java    |   2 +-
 .../loja/controller/PedidoControllerTest.java      |  34 ++++++++
 target/classes/application.properties              |   3 +
 .../exemplo/loja/controller/AuthController.class   | Bin 0 -> 3260 bytes
 .../exemplo/loja/controller/PedidoController.class | Bin 0 -> 1095 bytes
 .../classes/com/exemplo/loja/model/Cliente.class   | Bin 0 -> 832 bytes
 .../com/exemplo/loja/model/ItemPedido.class        | Bin 0 -> 688 bytes
 target/classes/com/exemplo/loja/model/Pedido.class | Bin 0 -> 1190 bytes
 .../loja/repository/ClienteRepository.class        | Bin 0 -> 543 bytes
 .../exemplo/loja/repository/PedidoRepository.class | Bin 0 -> 530 bytes
 .../service/PedidoNaoEncontradoException.class     | Bin 0 -> 1118 bytes
 .../com/exemplo/loja/service/PedidoService.class   | Bin 0 -> 1852 bytes
 .../compile/default-compile/createdFiles.lst       |   9 ++
 .../compile/default-compile/inputFiles.lst         |   9 ++
 .../default-testCompile/createdFiles.lst           |   2 +
 .../testCompile/default-testCompile/inputFiles.lst |   2 +
 ...xemplo.loja.controller.PedidoControllerTest.xml |  91 +++++++++++++++++++++
 ...-com.exemplo.loja.service.PedidoServiceTest.xml |  67 +++++++++++++++
 ...xemplo.loja.controller.PedidoControllerTest.txt |   4 +
 .../com.exemplo.loja.service.PedidoServiceTest.txt |   4 +
 .../loja/controller/PedidoControllerTest.class     | Bin 0 -> 3258 bytes
 .../exemplo/loja/service/PedidoServiceTest.class   | Bin 0 -> 1666 bytes
 23 files changed, 232 insertions(+), 1 deletion(-)

diff --git a/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java b/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java
new file mode 100644
index 0000000..82ba4d3
--- /dev/null
+++ b/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java
@@ -0,0 +1,6 @@
+package com.exemplo.loja.service;
+import org.springframework.http.HttpStatus; import org.springframework.web.bind.annotation.ResponseStatus; import java.util.NoSuchElementException;
+@ResponseStatus(HttpStatus.NOT_FOUND)
+public class PedidoNaoEncontradoException extends NoSuchElementException {
+  public PedidoNaoEncontradoException(Long id) { super("pedido " + id + " nao encontrado"); }
+}
diff --git a/src/main/java/com/exemplo/loja/service/PedidoService.java b/src/main/java/com/exemplo/loja/service/PedidoService.java
index 968eed5..4deeacb 100644
--- a/src/main/java/com/exemplo/loja/service/PedidoService.java
+++ b/src/main/java/com/exemplo/loja/service/PedidoService.java
@@ -4,5 +4,5 @@ import com.exemplo.loja.model.Pedido; import com.exemplo.loja.repository.PedidoR
 public class PedidoService {
   private final PedidoRepository repo;
   public PedidoService(PedidoRepository repo) { this.repo = repo; }
-  public Pedido buscar(Long id) { return repo.findById(id).orElseThrow(); }
+  public Pedido buscar(Long id) { return repo.findById(id).orElseThrow(() -> new PedidoNaoEncontradoException(id)); }
 }
diff --git a/src/test/java/com/exemplo/loja/controller/PedidoControllerTest.java b/src/test/java/com/exemplo/loja/controller/PedidoControllerTest.java
new file mode 100644
index 0000000..0776298
--- /dev/null
+++ b/src/test/java/com/exemplo/loja/controller/PedidoControllerTest.java
@@ -0,0 +1,34 @@
+package com.exemplo.loja.controller;
+import org.junit.Test; import org.junit.runner.RunWith; import static org.mockito.Mockito.*;
+import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
+import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
+import com.exemplo.loja.model.Pedido; import com.exemplo.loja.repository.PedidoRepository; import com.exemplo.loja.service.PedidoService;
+import org.springframework.beans.factory.annotation.Autowired;
+import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
+import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
+import org.springframework.boot.test.mock.mockito.MockBean;
+import org.springframework.test.context.ContextConfiguration;
+import org.springframework.test.context.junit4.SpringRunner;
+import org.springframework.test.web.servlet.MockMvc;
+import java.util.Optional;
+
+// Controller + service reais; só o repositório é mock (sem PostgreSQL). Filtros de segurança desligados: não fazem parte do bug.
+@RunWith(SpringRunner.class)
+@WebMvcTest
+@AutoConfigureMockMvc(addFilters = false)
+@ContextConfiguration(classes = {PedidoController.class, PedidoService.class})
+public class PedidoControllerTest {
+  @Autowired MockMvc mvc;
+  @MockBean PedidoRepository repo;
+
+  @Test public void pedidoInexistenteResponde404() throws Exception {
+    when(repo.findById(999L)).thenReturn(Optional.empty());
+    mvc.perform(get("/pedidos/999")).andExpect(status().isNotFound());
+  }
+
+  @Test public void pedidoExistenteResponde200() throws Exception {
+    when(repo.findById(1L)).thenReturn(Optional.of(new Pedido()));
+    mvc.perform(get("/pedidos/1")).andExpect(status().isOk())
+       .andExpect(content().json("{\"id\":null,\"cliente\":null,\"itens\":[]}", true));
+  }
+}
diff --git a/target/classes/application.properties b/target/classes/application.properties
new file mode 100644
index 0000000..3e4cbdd
--- /dev/null
+++ b/target/classes/application.properties
@@ -0,0 +1,3 @@
+spring.jpa.open-in-view=false
+spring.jpa.hibernate.ddl-auto=update
+spring.datasource.url=jdbc:postgresql://localhost:5432/loja
diff --git a/target/classes/com/exemplo/loja/controller/AuthController.class b/target/classes/com/exemplo/loja/controller/AuthController.class
new file mode 100644
index 0000000..d4a867c
Binary files /dev/null and b/target/classes/com/exemplo/loja/controller/AuthController.class differ
diff --git a/target/classes/com/exemplo/loja/controller/PedidoController.class b/target/classes/com/exemplo/loja/controller/PedidoController.class
new file mode 100644
index 0000000..e68f881
Binary files /dev/null and b/target/classes/com/exemplo/loja/controller/PedidoController.class differ
diff --git a/target/classes/com/exemplo/loja/model/Cliente.class b/target/classes/com/exemplo/loja/model/Cliente.class
new file mode 100644
index 0000000..45a1721
Binary files /dev/null and b/target/classes/com/exemplo/loja/model/Cliente.class differ
diff --git a/target/classes/com/exemplo/loja/model/ItemPedido.class b/target/classes/com/exemplo/loja/model/ItemPedido.class
new file mode 100644
index 0000000..d4d0906
Binary files /dev/null and b/target/classes/com/exemplo/loja/model/ItemPedido.class differ
diff --git a/target/classes/com/exemplo/loja/model/Pedido.class b/target/classes/com/exemplo/loja/model/Pedido.class
new file mode 100644
index 0000000..4aa503f
Binary files /dev/null and b/target/classes/com/exemplo/loja/model/Pedido.class differ
diff --git a/target/classes/com/exemplo/loja/repository/ClienteRepository.class b/target/classes/com/exemplo/loja/repository/ClienteRepository.class
new file mode 100644
index 0000000..1c60d04
Binary files /dev/null and b/target/classes/com/exemplo/loja/repository/ClienteRepository.class differ
diff --git a/target/classes/com/exemplo/loja/repository/PedidoRepository.class b/target/classes/com/exemplo/loja/repository/PedidoRepository.class
new file mode 100644
index 0000000..e75ba90
Binary files /dev/null and b/target/classes/com/exemplo/loja/repository/PedidoRepository.class differ
diff --git a/target/classes/com/exemplo/loja/service/PedidoNaoEncontradoException.class b/target/classes/com/exemplo/loja/service/PedidoNaoEncontradoException.class
new file mode 100644
index 0000000..0fe0240
Binary files /dev/null and b/target/classes/com/exemplo/loja/service/PedidoNaoEncontradoException.class differ
diff --git a/target/classes/com/exemplo/loja/service/PedidoService.class b/target/classes/com/exemplo/loja/service/PedidoService.class
new file mode 100644
index 0000000..75fbe1a
Binary files /dev/null and b/target/classes/com/exemplo/loja/service/PedidoService.class differ
diff --git a/target/maven-status/maven-compiler-plugin/compile/default-compile/createdFiles.lst b/target/maven-status/maven-compiler-plugin/compile/default-compile/createdFiles.lst
new file mode 100644
index 0000000..27645be
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/compile/default-compile/createdFiles.lst
@@ -0,0 +1,9 @@
+com/exemplo/loja/service/PedidoNaoEncontradoException.class
+com/exemplo/loja/service/PedidoService.class
+com/exemplo/loja/model/Cliente.class
+com/exemplo/loja/model/Pedido.class
+com/exemplo/loja/model/ItemPedido.class
+com/exemplo/loja/controller/AuthController.class
+com/exemplo/loja/controller/PedidoController.class
+com/exemplo/loja/repository/PedidoRepository.class
+com/exemplo/loja/repository/ClienteRepository.class
diff --git a/target/maven-status/maven-compiler-plugin/compile/default-compile/inputFiles.lst b/target/maven-status/maven-compiler-plugin/compile/default-compile/inputFiles.lst
new file mode 100644
index 0000000..bccfb8f
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/compile/default-compile/inputFiles.lst
@@ -0,0 +1,9 @@
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/controller/AuthController.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/controller/PedidoController.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/model/Cliente.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/model/ItemPedido.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/model/Pedido.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/repository/ClienteRepository.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/repository/PedidoRepository.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/main/java/com/exemplo/loja/service/PedidoService.java
diff --git a/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/createdFiles.lst b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/createdFiles.lst
new file mode 100644
index 0000000..7fdd09e
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/createdFiles.lst
@@ -0,0 +1,2 @@
+com/exemplo/loja/controller/PedidoControllerTest.class
+com/exemplo/loja/service/PedidoServiceTest.class
diff --git a/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/inputFiles.lst b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/inputFiles.lst
new file mode 100644
index 0000000..eb9f869
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/inputFiles.lst
@@ -0,0 +1,2 @@
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/test/java/com/exemplo/loja/controller/PedidoControllerTest.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/src/test/java/com/exemplo/loja/service/PedidoServiceTest.java
diff --git a/target/surefire-reports/TEST-com.exemplo.loja.controller.PedidoControllerTest.xml b/target/surefire-reports/TEST-com.exemplo.loja.controller.PedidoControllerTest.xml
new file mode 100644
index 0000000..d768eca
--- /dev/null
+++ b/target/surefire-reports/TEST-com.exemplo.loja.controller.PedidoControllerTest.xml
@@ -0,0 +1,91 @@
+<?xml version="1.0" encoding="UTF-8"?>
+<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report-3.0.xsd" version="3.0" name="com.exemplo.loja.controller.PedidoControllerTest" time="0.951" tests="2" errors="0" skipped="0" failures="0">
+  <properties>
+    <property name="java.specification.version" value="25"/>
+    <property name="sun.jnu.encoding" value="UTF-8"/>
+    <property name="java.class.path" value="/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/target/test-classes:/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-it4/26-skill/target/classes:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-web/3.3.5/spring-boot-starter-web-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter/3.3.5/spring-boot-starter-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot/3.3.5/spring-boot-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.3.5/spring-boot-autoconfigure-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-logging/3.3.5/spring-boot-starter-logging-3.3.5.jar:/home/externo/.m2/repository/ch/qos/logback/logback-classic/1.5.11/logback-classic-1.5.11.jar:/home/externo/.m2/repository/ch/qos/logback/logback-core/1.5.11/logback-core-1.5.11.jar:/home/externo/.m2/repository/org/apache/logging/log4j/log4j-to-slf4j/2.23.1/log4j-to-slf4j-2.23.1.jar:/home/externo/.m2/repository/org/apache/logging/log4j/log4j-api/2.23.1/log4j-api-2.23.1.jar:/home/externo/.m2/repository/org/slf4j/jul-to-slf4j/2.0.16/jul-to-slf4j-2.0.16.jar:/home/externo/.m2/repository/jakarta/annotation/jakarta.annotation-api/2.1.1/jakarta.annotation-api-2.1.1.jar:/home/externo/.m2/repository/org/yaml/snakeyaml/2.2/snakeyaml-2.2.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-json/3.3.5/spring-boot-starter-json-3.3.5.jar:/home/externo/.m2/repository/com/fasterxml/jackson/core/jackson-databind/2.17.2/jackson-databind-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/core/jackson-annotations/2.17.2/jackson-annotations-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/core/jackson-core/2.17.2/jackson-core-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/datatype/jackson-datatype-jdk8/2.17.2/jackson-datatype-jdk8-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/datatype/jackson-datatype-jsr310/2.17.2/jackson-datatype-jsr310-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/module/jackson-module-parameter-names/2.17.2/jackson-module-parameter-names-2.17.2.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-tomcat/3.3.5/spring-boot-starter-tomcat-3.3.5.jar:/home/externo/.m2/repository/org/apache/tomcat/embed/tomcat-embed-core/10.1.31/tomcat-embed-core-10.1.31.jar:/home/externo/.m2/repository/org/apache/tomcat/embed/tomcat-embed-el/10.1.31/tomcat-embed-el-10.1.31.jar:/home/externo/.m2/repository/org/apache/tomcat/embed/tomcat-embed-websocket/10.1.31/tomcat-embed-websocket-10.1.31.jar:/home/externo/.m2/repository/org/springframework/spring-web/6.1.14/spring-web-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-beans/6.1.14/spring-beans-6.1.14.jar:/home/externo/.m2/repository/io/micrometer/micrometer-observation/1.13.6/micrometer-observation-1.13.6.jar:/home/externo/.m2/repository/io/micrometer/micrometer-commons/1.13.6/micrometer-commons-1.13.6.jar:/home/externo/.m2/repository/org/springframework/spring-webmvc/6.1.14/spring-webmvc-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-context/6.1.14/spring-context-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-expression/6.1.14/spring-expression-6.1.14.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-data-jpa/3.3.5/spring-boot-starter-data-jpa-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-aop/3.3.5/spring-boot-starter-aop-3.3.5.jar:/home/externo/.m2/repository/org/aspectj/aspectjweaver/1.9.22.1/aspectjweaver-1.9.22.1.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-jdbc/3.3.5/spring-boot-starter-jdbc-3.3.5.jar:/home/externo/.m2/repository/com/zaxxer/HikariCP/5.1.0/HikariCP-5.1.0.jar:/home/externo/.m2/repository/org/springframework/spring-jdbc/6.1.14/spring-jdbc-6.1.14.jar:/home/externo/.m2/repository/org/hibernate/orm/hibernate-core/6.5.3.Final/hibernate-core-6.5.3.Final.jar:/home/externo/.m2/repository/jakarta/persistence/jakarta.persistence-api/3.1.0/jakarta.persistence-api-3.1.0.jar:/home/externo/.m2/repository/jakarta/transaction/jakarta.transaction-api/2.0.1/jakarta.transaction-api-2.0.1.jar:/home/externo/.m2/repository/org/jboss/logging/jboss-logging/3.5.3.Final/jboss-logging-3.5.3.Final.jar:/home/externo/.m2/repository/org/hibernate/common/hibernate-commons-annotations/6.0.6.Final/hibernate-commons-annotations-6.0.6.Final.jar:/home/externo/.m2/repository/io/smallrye/jandex/3.1.2/jandex-3.1.2.jar:/home/externo/.m2/repository/com/fasterxml/classmate/1.7.0/classmate-1.7.0.jar:/home/externo/.m2/repository/net/bytebuddy/byte-buddy/1.14.19/byte-buddy-1.14.19.jar:/home/externo/.m2/repository/org/glassfish/jaxb/jaxb-runtime/4.0.5/jaxb-runtime-4.0.5.jar:/home/externo/.m2/repository/org/glassfish/jaxb/jaxb-core/4.0.5/jaxb-core-4.0.5.jar:/home/externo/.m2/repository/org/eclipse/angus/angus-activation/2.0.2/angus-activation-2.0.2.jar:/home/externo/.m2/repository/org/glassfish/jaxb/txw2/4.0.5/txw2-4.0.5.jar:/home/externo/.m2/repository/com/sun/istack/istack-commons-runtime/4.1.2/istack-commons-runtime-4.1.2.jar:/home/externo/.m2/repository/jakarta/inject/jakarta.inject-api/2.0.1/jakarta.inject-api-2.0.1.jar:/home/externo/.m2/repository/org/antlr/antlr4-runtime/4.13.0/antlr4-runtime-4.13.0.jar:/home/externo/.m2/repository/org/springframework/data/spring-data-jpa/3.3.5/spring-data-jpa-3.3.5.jar:/home/externo/.m2/repository/org/springframework/data/spring-data-commons/3.3.5/spring-data-commons-3.3.5.jar:/home/externo/.m2/repository/org/springframework/spring-orm/6.1.14/spring-orm-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-tx/6.1.14/spring-tx-6.1.14.jar:/home/externo/.m2/repository/org/slf4j/slf4j-api/2.0.16/slf4j-api-2.0.16.jar:/home/externo/.m2/repository/org/springframework/spring-aspects/6.1.14/spring-aspects-6.1.14.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-security/3.3.5/spring-boot-starter-security-3.3.5.jar:/home/externo/.m2/repository/org/springframework/spring-aop/6.1.14/spring-aop-6.1.14.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-config/6.3.4/spring-security-config-6.3.4.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-core/6.3.4/spring-security-core-6.3.4.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-crypto/6.3.4/spring-security-crypto-6.3.4.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-web/6.3.4/spring-security-web-6.3.4.jar:/home/externo/.m2/repository/org/postgresql/postgresql/42.7.4/postgresql-42.7.4.jar:/home/externo/.m2/repository/org/checkerframework/checker-qual/3.42.0/checker-qual-3.42.0.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-test/3.3.5/spring-boot-starter-test-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-test/3.3.5/spring-boot-test-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-test-autoconfigure/3.3.5/spring-boot-test-autoconfigure-3.3.5.jar:/home/externo/.m2/repository/com/jayway/jsonpath/json-path/2.9.0/json-path-2.9.0.jar:/home/externo/.m2/repository/jakarta/xml/bind/jakarta.xml.bind-api/4.0.2/jakarta.xml.bind-api-4.0.2.jar:/home/externo/.m2/repository/jakarta/activation/jakarta.activation-api/2.1.3/jakarta.activation-api-2.1.3.jar:/home/externo/.m2/repository/net/minidev/json-smart/2.5.1/json-smart-2.5.1.jar:/home/externo/.m2/repository/net/minidev/accessors-smart/2.5.1/accessors-smart-2.5.1.jar:/home/externo/.m2/repository/org/ow2/asm/asm/9.6/asm-9.6.jar:/home/externo/.m2/repository/org/assertj/assertj-core/3.25.3/assertj-core-3.25.3.jar:/home/externo/.m2/repository/org/awaitility/awaitility/4.2.2/awaitility-4.2.2.jar:/home/externo/.m2/repository/org/hamcrest/hamcrest/2.2/hamcrest-2.2.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter/5.10.5/junit-jupiter-5.10.5.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter-api/5.10.5/junit-jupiter-api-5.10.5.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter-params/5.10.5/junit-jupiter-params-5.10.5.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter-engine/5.10.5/junit-jupiter-engine-5.10.5.jar:/home/externo/.m2/repository/org/mockito/mockito-core/5.11.0/mockito-core-5.11.0.jar:/home/externo/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.19/byte-buddy-agent-1.14.19.jar:/home/externo/.m2/repository/org/objenesis/objenesis/3.3/objenesis-3.3.jar:/home/externo/.m2/repository/org/mockito/mockito-junit-jupiter/5.11.0/mockito-junit-jupiter-5.11.0.jar:/home/externo/.m2/repository/org/skyscreamer/jsonassert/1.5.3/jsonassert-1.5.3.jar:/home/externo/.m2/repository/com/vaadin/external/google/android-json/0.0.20131108.vaadin1/android-json-0.0.20131108.vaadin1.jar:/home/externo/.m2/repository/org/springframework/spring-core/6.1
```
