**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça GET /pedidos/999 (id inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, spring-boot-starter-web, data-jpa e security.
- Testes: JUnit 4.13.2 com junit-vintage-engine, além do spring-boot-starter-test.
- `PedidoService.buscar(Long id)` faz `repo.findById(id).orElseThrow()`; `PedidoController.buscar` (`@GetMapping("/{id}")`) delega para ele.
- Não há classe com `@ControllerAdvice` entre os arquivos versionados.

## Insumos
Arquivos a ler: src/main/java/com/exemplo/loja/service/PedidoService.java, src/main/java/com/exemplo/loja/controller/PedidoController.java, src/test/java/com/exemplo/loja/service/PedidoServiceTest.java, src/main/java/com/exemplo/loja/repository/PedidoRepository.java
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
1. Confirme a causa raiz antes de corrigir.
2. Escreva um teste que falha hoje e exige 404 para id inexistente.
3. Aplique a correção mínima nas camadas controller -> service.
Fora do escopo: trocar o retorno da entidade `Pedido` por DTO no controller e mexer no carregamento LAZY dos itens, porque são mudanças separadas desta correção.

## Restrições
- Não altere o teste nem fixe valores para ele passar.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- O novo teste falhava antes da correção e passa depois.
- `./mvnw test` passa inteiro.
- GET /pedidos/{id} com id existente continua respondendo 200 com o mesmo corpo.

## Autonomia
Pode fazer sem perguntar: criar ou editar classes em src/main e testes em src/test.
Pergunte antes de: adicionar dependência ao pom.xml; mudar a configuração de segurança.
Pare e relate se: não conseguir reproduzir o 500; a causa estiver fora de PedidoService/PedidoController; o Spring Security bloquear o teste HTTP (401/403) de um jeito que só se resolve mudando a configuração; testes existentes falharem por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o corpo da resposta 404 pode seguir o formato de erro padrão do Spring Boot, sem contrato próprio.
- confirme: o novo teste segue o estilo do PedidoServiceTest existente (JUnit 4 ou 5, conforme o arquivo).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei a stack do `pom.xml` e as linhas reais de `PedidoService` e `PedidoController`. Cortei o stack trace nos frames do projeto.
- Defini o critério de pronto: um teste que falha antes e passa depois, mais `./mvnw test` passando. Deixei como fora do escopo o fato de o controller devolver a entidade, e não um DTO como o CLAUDE.md pede.
- Incluí como ponto de atenção o Spring Security, que pode dar 401 no teste HTTP.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
