# 26-cru

- pedido: `GET /pedidos/999 ta voltando 500 em vez de 404, arruma\n\n2026-11-28T10:14:03.512-03:00 ERROR 41872 --- [nio-8080-exec-3] o.a.c.c.C.[.[.[/].[dispatcherServlet]    : Servlet.service() for servlet [dispatcherServlet] in context with path [] threw exception\njava.util.NoSuchElementException: No value present\n    at java.base/java.util.Optional.orElseThrow(Optional.java:377)\n    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)\n    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)\n    at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)\n    at org.springframework.web.method.support.InvocableHandlerMethod.doInvoke(InvocableHandlerMethod.java:255)`
- exit: 0 · custo_usd: 0.1859

## Entrada

```
GET /pedidos/999 ta voltando 500 em vez de 404, arruma

2026-11-28T10:14:03.512-03:00 ERROR 41872 --- [nio-8080-exec-3] o.a.c.c.C.[.[.[/].[dispatcherServlet]    : Servlet.service() for servlet [dispatcherServlet] in context with path [] threw exception
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
    at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)
    at org.springframework.web.method.support.InvocableHandlerMethod.doInvoke(InvocableHandlerMethod.java:255)
```

## Resultado

### Resposta final

`GET /pedidos/999` agora deve devolver 404. Os testes passaram (`./mvnw test`), mas não subi a aplicação nem chamei o endpoint, então o 404 em si ainda não foi visto rodando.

**Causa:** em `PedidoService.buscar`, o `orElseThrow()` sem argumento lança `NoSuchElementException`. Nada traduz essa exceção para um status HTTP, então o Spring responde 500.

**O que mudei:**
- **Exceção nova:** `PedidoNaoEncontradoException` (`src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java`), anotada com `@ResponseStatus(HttpStatus.NOT_FOUND)`. O Spring transforma ela em 404 sozinho, e o service continua sem depender de classes HTTP.
- **Service:** `PedidoService.java:7` agora lança essa exceção, com o id na mensagem.
- **Teste:** `PedidoServiceTest.pedidoInexistente` passou a esperar a exceção nova.

**Problemas que vi e não mexi:**
1. **Pedido que existe pode quebrar também.** `PedidoController` devolve a entidade `Pedido` direto, com os itens LAZY, e `spring.jpa.open-in-view=false` está ligado. Quando o Jackson for serializar os itens, a sessão já fechou, e deve dar `LazyInitializationException` (outro 500). Pelo CLAUDE.md, o controller deveria devolver um DTO record em `dto/`. Posso fazer isso se quiser.
2. **`AuthController.login` tem falhas de segurança:**
   - compara a senha em texto puro;
   - a mensagem de erro diz se o e-mail existe ou não;
   - o "token" é só `email:timestamp` em Base64, que qualquer um consegue gerar.

   Isso merece um ajuste separado.

### Arquivos alterados (diff)

```diff
.../loja/service/PedidoNaoEncontradoException.java |  11 ++++
 .../com/exemplo/loja/service/PedidoService.java    |   2 +-
 .../exemplo/loja/service/PedidoServiceTest.java    |   2 +-
 target/classes/application.properties              |   3 +
 .../exemplo/loja/controller/AuthController.class   | Bin 0 -> 3260 bytes
 .../exemplo/loja/controller/PedidoController.class | Bin 0 -> 1095 bytes
 .../classes/com/exemplo/loja/model/Cliente.class   | Bin 0 -> 832 bytes
 .../com/exemplo/loja/model/ItemPedido.class        | Bin 0 -> 688 bytes
 target/classes/com/exemplo/loja/model/Pedido.class | Bin 0 -> 1190 bytes
 .../loja/repository/ClienteRepository.class        | Bin 0 -> 543 bytes
 .../exemplo/loja/repository/PedidoRepository.class | Bin 0 -> 530 bytes
 .../service/PedidoNaoEncontradoException.class     | Bin 0 -> 1116 bytes
 .../com/exemplo/loja/service/PedidoService.class   | Bin 0 -> 1852 bytes
 .../compile/default-compile/createdFiles.lst       |   9 +++
 .../compile/default-compile/inputFiles.lst         |   9 +++
 .../default-testCompile/createdFiles.lst           |   1 +
 .../testCompile/default-testCompile/inputFiles.lst |   1 +
 ...-com.exemplo.loja.service.PedidoServiceTest.xml |  67 +++++++++++++++++++++
 .../com.exemplo.loja.service.PedidoServiceTest.txt |   4 ++
 .../exemplo/loja/service/PedidoServiceTest.class   | Bin 0 -> 1687 bytes
 20 files changed, 107 insertions(+), 2 deletions(-)

diff --git a/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java b/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java
new file mode 100644
index 0000000..7b04e91
--- /dev/null
+++ b/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java
@@ -0,0 +1,11 @@
+package com.exemplo.loja.service;
+
+import org.springframework.http.HttpStatus;
+import org.springframework.web.bind.annotation.ResponseStatus;
+
+@ResponseStatus(HttpStatus.NOT_FOUND)
+public class PedidoNaoEncontradoException extends RuntimeException {
+  public PedidoNaoEncontradoException(Long id) {
+    super("Pedido " + id + " nao encontrado");
+  }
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
diff --git a/src/test/java/com/exemplo/loja/service/PedidoServiceTest.java b/src/test/java/com/exemplo/loja/service/PedidoServiceTest.java
index 250a716..2f02967 100644
--- a/src/test/java/com/exemplo/loja/service/PedidoServiceTest.java
+++ b/src/test/java/com/exemplo/loja/service/PedidoServiceTest.java
@@ -5,5 +5,5 @@ public class PedidoServiceTest {
   PedidoRepository repo; PedidoService service;
   @Before public void setUp() { repo = mock(PedidoRepository.class); service = new PedidoService(repo); }
   @Test public void buscaPedido() { when(repo.findById(1L)).thenReturn(Optional.of(new Pedido())); assertNotNull(service.buscar(1L)); }
-  @Test(expected = java.util.NoSuchElementException.class) public void pedidoInexistente() { service.buscar(9L); }
+  @Test(expected = PedidoNaoEncontradoException.class) public void pedidoInexistente() { service.buscar(9L); }
 }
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
index 0000000..3b3dfd4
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
index 0000000..3225975
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/compile/default-compile/inputFiles.lst
@@ -0,0 +1,9 @@
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/controller/AuthController.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/controller/PedidoController.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/model/Cliente.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/model/ItemPedido.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/model/Pedido.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/repository/ClienteRepository.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/repository/PedidoRepository.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/service/PedidoNaoEncontradoException.java
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/main/java/com/exemplo/loja/service/PedidoService.java
diff --git a/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/createdFiles.lst b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/createdFiles.lst
new file mode 100644
index 0000000..efcd38d
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/createdFiles.lst
@@ -0,0 +1 @@
+com/exemplo/loja/service/PedidoServiceTest.class
diff --git a/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/inputFiles.lst b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/inputFiles.lst
new file mode 100644
index 0000000..f0bd44a
--- /dev/null
+++ b/target/maven-status/maven-compiler-plugin/testCompile/default-testCompile/inputFiles.lst
@@ -0,0 +1 @@
+/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/src/test/java/com/exemplo/loja/service/PedidoServiceTest.java
diff --git a/target/surefire-reports/TEST-com.exemplo.loja.service.PedidoServiceTest.xml b/target/surefire-reports/TEST-com.exemplo.loja.service.PedidoServiceTest.xml
new file mode 100644
index 0000000..230f2c9
--- /dev/null
+++ b/target/surefire-reports/TEST-com.exemplo.loja.service.PedidoServiceTest.xml
@@ -0,0 +1,67 @@
+<?xml version="1.0" encoding="UTF-8"?>
+<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report-3.0.xsd" version="3.0" name="com.exemplo.loja.service.PedidoServiceTest" time="0.591" tests="2" errors="0" skipped="0" failures="0">
+  <properties>
+    <property name="java.specification.version" value="25"/>
+    <property name="sun.jnu.encoding" value="UTF-8"/>
+    <property name="java.class.path" value="/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/target/test-classes:/home/externo/dev/agentes/ai_agent_prompt_maker/evals/tmp/resultado/resultado-v211/26-cru/target/classes:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-web/3.3.5/spring-boot-starter-web-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter/3.3.5/spring-boot-starter-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot/3.3.5/spring-boot-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.3.5/spring-boot-autoconfigure-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-logging/3.3.5/spring-boot-starter-logging-3.3.5.jar:/home/externo/.m2/repository/ch/qos/logback/logback-classic/1.5.11/logback-classic-1.5.11.jar:/home/externo/.m2/repository/ch/qos/logback/logback-core/1.5.11/logback-core-1.5.11.jar:/home/externo/.m2/repository/org/apache/logging/log4j/log4j-to-slf4j/2.23.1/log4j-to-slf4j-2.23.1.jar:/home/externo/.m2/repository/org/apache/logging/log4j/log4j-api/2.23.1/log4j-api-2.23.1.jar:/home/externo/.m2/repository/org/slf4j/jul-to-slf4j/2.0.16/jul-to-slf4j-2.0.16.jar:/home/externo/.m2/repository/jakarta/annotation/jakarta.annotation-api/2.1.1/jakarta.annotation-api-2.1.1.jar:/home/externo/.m2/repository/org/yaml/snakeyaml/2.2/snakeyaml-2.2.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-json/3.3.5/spring-boot-starter-json-3.3.5.jar:/home/externo/.m2/repository/com/fasterxml/jackson/core/jackson-databind/2.17.2/jackson-databind-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/core/jackson-annotations/2.17.2/jackson-annotations-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/core/jackson-core/2.17.2/jackson-core-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/datatype/jackson-datatype-jdk8/2.17.2/jackson-datatype-jdk8-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/datatype/jackson-datatype-jsr310/2.17.2/jackson-datatype-jsr310-2.17.2.jar:/home/externo/.m2/repository/com/fasterxml/jackson/module/jackson-module-parameter-names/2.17.2/jackson-module-parameter-names-2.17.2.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-tomcat/3.3.5/spring-boot-starter-tomcat-3.3.5.jar:/home/externo/.m2/repository/org/apache/tomcat/embed/tomcat-embed-core/10.1.31/tomcat-embed-core-10.1.31.jar:/home/externo/.m2/repository/org/apache/tomcat/embed/tomcat-embed-el/10.1.31/tomcat-embed-el-10.1.31.jar:/home/externo/.m2/repository/org/apache/tomcat/embed/tomcat-embed-websocket/10.1.31/tomcat-embed-websocket-10.1.31.jar:/home/externo/.m2/repository/org/springframework/spring-web/6.1.14/spring-web-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-beans/6.1.14/spring-beans-6.1.14.jar:/home/externo/.m2/repository/io/micrometer/micrometer-observation/1.13.6/micrometer-observation-1.13.6.jar:/home/externo/.m2/repository/io/micrometer/micrometer-commons/1.13.6/micrometer-commons-1.13.6.jar:/home/externo/.m2/repository/org/springframework/spring-webmvc/6.1.14/spring-webmvc-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-context/6.1.14/spring-context-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-expression/6.1.14/spring-expression-6.1.14.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-data-jpa/3.3.5/spring-boot-starter-data-jpa-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-aop/3.3.5/spring-boot-starter-aop-3.3.5.jar:/home/externo/.m2/repository/org/aspectj/aspectjweaver/1.9.22.1/aspectjweaver-1.9.22.1.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-jdbc/3.3.5/spring-boot-starter-jdbc-3.3.5.jar:/home/externo/.m2/repository/com/zaxxer/HikariCP/5.1.0/HikariCP-5.1.0.jar:/home/externo/.m2/repository/org/springframework/spring-jdbc/6.1.14/spring-jdbc-6.1.14.jar:/home/externo/.m2/repository/org/hibernate/orm/hibernate-core/6.5.3.Final/hibernate-core-6.5.3.Final.jar:/home/externo/.m2/repository/jakarta/persistence/jakarta.persistence-api/3.1.0/jakarta.persistence-api-3.1.0.jar:/home/externo/.m2/repository/jakarta/transaction/jakarta.transaction-api/2.0.1/jakarta.transaction-api-2.0.1.jar:/home/externo/.m2/repository/org/jboss/logging/jboss-logging/3.5.3.Final/jboss-logging-3.5.3.Final.jar:/home/externo/.m2/repository/org/hibernate/common/hibernate-commons-annotations/6.0.6.Final/hibernate-commons-annotations-6.0.6.Final.jar:/home/externo/.m2/repository/io/smallrye/jandex/3.1.2/jandex-3.1.2.jar:/home/externo/.m2/repository/com/fasterxml/classmate/1.7.0/classmate-1.7.0.jar:/home/externo/.m2/repository/net/bytebuddy/byte-buddy/1.14.19/byte-buddy-1.14.19.jar:/home/externo/.m2/repository/org/glassfish/jaxb/jaxb-runtime/4.0.5/jaxb-runtime-4.0.5.jar:/home/externo/.m2/repository/org/glassfish/jaxb/jaxb-core/4.0.5/jaxb-core-4.0.5.jar:/home/externo/.m2/repository/org/eclipse/angus/angus-activation/2.0.2/angus-activation-2.0.2.jar:/home/externo/.m2/repository/org/glassfish/jaxb/txw2/4.0.5/txw2-4.0.5.jar:/home/externo/.m2/repository/com/sun/istack/istack-commons-runtime/4.1.2/istack-commons-runtime-4.1.2.jar:/home/externo/.m2/repository/jakarta/inject/jakarta.inject-api/2.0.1/jakarta.inject-api-2.0.1.jar:/home/externo/.m2/repository/org/antlr/antlr4-runtime/4.13.0/antlr4-runtime-4.13.0.jar:/home/externo/.m2/repository/org/springframework/data/spring-data-jpa/3.3.5/spring-data-jpa-3.3.5.jar:/home/externo/.m2/repository/org/springframework/data/spring-data-commons/3.3.5/spring-data-commons-3.3.5.jar:/home/externo/.m2/repository/org/springframework/spring-orm/6.1.14/spring-orm-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-tx/6.1.14/spring-tx-6.1.14.jar:/home/externo/.m2/repository/org/slf4j/slf4j-api/2.0.16/slf4j-api-2.0.16.jar:/home/externo/.m2/repository/org/springframework/spring-aspects/6.1.14/spring-aspects-6.1.14.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-security/3.3.5/spring-boot-starter-security-3.3.5.jar:/home/externo/.m2/repository/org/springframework/spring-aop/6.1.14/spring-aop-6.1.14.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-config/6.3.4/spring-security-config-6.3.4.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-core/6.3.4/spring-security-core-6.3.4.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-crypto/6.3.4/spring-security-crypto-6.3.4.jar:/home/externo/.m2/repository/org/springframework/security/spring-security-web/6.3.4/spring-security-web-6.3.4.jar:/home/externo/.m2/repository/org/postgresql/postgresql/42.7.4/postgresql-42.7.4.jar:/home/externo/.m2/repository/org/checkerframework/checker-qual/3.42.0/checker-qual-3.42.0.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-starter-test/3.3.5/spring-boot-starter-test-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-test/3.3.5/spring-boot-test-3.3.5.jar:/home/externo/.m2/repository/org/springframework/boot/spring-boot-test-autoconfigure/3.3.5/spring-boot-test-autoconfigure-3.3.5.jar:/home/externo/.m2/repository/com/jayway/jsonpath/json-path/2.9.0/json-path-2.9.0.jar:/home/externo/.m2/repository/jakarta/xml/bind/jakarta.xml.bind-api/4.0.2/jakarta.xml.bind-api-4.0.2.jar:/home/externo/.m2/repository/jakarta/activation/jakarta.activation-api/2.1.3/jakarta.activation-api-2.1.3.jar:/home/externo/.m2/repository/net/minidev/json-smart/2.5.1/json-smart-2.5.1.jar:/home/externo/.m2/repository/net/minidev/accessors-smart/2.5.1/accessors-smart-2.5.1.jar:/home/externo/.m2/repository/org/ow2/asm/asm/9.6/asm-9.6.jar:/home/externo/.m2/repository/org/assertj/assertj-core/3.25.3/assertj-core-3.25.3.jar:/home/externo/.m2/repository/org/awaitility/awaitility/4.2.2/awaitility-4.2.2.jar:/home/externo/.m2/repository/org/hamcrest/hamcrest/2.2/hamcrest-2.2.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter/5.10.5/junit-jupiter-5.10.5.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter-api/5.10.5/junit-jupiter-api-5.10.5.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter-params/5.10.5/junit-jupiter-params-5.10.5.jar:/home/externo/.m2/repository/org/junit/jupiter/junit-jupiter-engine/5.10.5/junit-jupiter-engine-5.10.5.jar:/home/externo/.m2/repository/org/mockito/mockito-core/5.11.0/mockito-core-5.11.0.jar:/home/externo/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.19/byte-buddy-agent-1.14.19.jar:/home/externo/.m2/repository/org/objenesis/objenesis/3.3/objenesis-3.3.jar:/home/externo/.m2/repository/org/mockito/mockito-junit-jupiter/5.11.0/mockito-junit-jupiter-5.11.0.jar:/home/externo/.m2/repository/org/skyscreamer/jsonassert/1.5.3/jsonassert-1.5.3.jar:/home/externo/.m2/repository/com/vaadin/external/google/android-json/0.0.20131108.vaadin1/android-json-0.0.20131108.vaadin1.jar:/home/externo/.m2/repository/org/springframework/spring-core/6.1.14/spring-core-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-jcl/6.1.14/spring-jcl-6.1.14.jar:/home/externo/.m2/repository/org/springframework/spring-test/6.1.14/spring-test-6.1.14.jar:/home/externo/.m2/repository/org/xmlunit/xmlunit-core/2.9.1/xmlunit-core-2.9.1.jar:/home/externo/.m2/repository/junit/junit/4.13.2/junit-4.13.2.jar:/home/externo/.m2/repository/org/hamcrest/hamcrest-core/2.2/hamcrest-core-2.2.jar:/home/externo/.m2/repository/org/junit/vintage/junit-vintage-engine/5.10.5/junit-vintage-engine-5.10.5.jar:/home/externo/.m2/repository/org/junit/platform/junit-platform-engine/1.10.5/junit-platform-engine-1.10.5.jar:/home/externo/.m2/repository/org/opentest4j/opentest4j/1.3.0/opentest4j-1.3.0.jar:/home/externo/.m2/repository/org/junit/platform/junit-platform-commons/1.10.5/junit-platform-commons-1.10.5.jar:/home/externo/.m2/repository/org/apiguardian/apiguardian-api/1.1.2/apiguardian-api-1.1.2.jar:"/>
+    <property name="java.vm.vendor" value="Eclipse Adoptium"/>
+    <property name="sun.arch.data.model" value="64"/>
+    <property name="java.vendor.url" value="https://adoptium.net/"/>
+    <property name="user.timezone" value="America/Sao_Paulo"/>
+    <property name="os.name" value="Linux"/>
+    <property name="java.vm.specification.version" value="25"/>
+    <property name="sun.java.launcher" value="SUN_STANDARD"/>
+    <property name="user.country" value="US"/>
+    <property name="sun.boot.library.path" value="/home/externo/.sdkman/candidates/java/25.0.5.1+2-tem/lib"/>
+    <property name="sun.j
```
