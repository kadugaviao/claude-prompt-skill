**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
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

**O que mudou:**
- Acrescentei esperado e obtido, critérios de pronto com `./mvnw test`, e a regra de mostrar um teste que falha antes e passa depois.
- Deixei no stack trace só as linhas do projeto e anotei fatos do `pom.xml` (Security e a mistura JUnit 4/5) que podem afetar o teste.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
