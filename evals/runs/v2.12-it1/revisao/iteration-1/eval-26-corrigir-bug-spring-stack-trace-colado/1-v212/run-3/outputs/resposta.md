**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça `GET /pedidos/999` (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, `spring-boot-starter-web`, `-data-jpa` e `-security`.
- `PedidoService.buscar(Long id)` hoje é `repo.findById(id).orElseThrow()`.
- Não há classe de tratamento de exceções (`@ControllerAdvice` ou similar) no projeto.
- Testes: `spring-boot-starter-test` (JUnit 5) junto com JUnit 4.13.2 + `junit-vintage-engine`; já existe `PedidoServiceTest`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
Ache a causa raiz e aplique a correção mínima para que um id inexistente retorne 404. Escreva primeiro um teste que reproduza o 500 (ou a exceção) e falhe, depois corrija.
Fora do escopo: os outros endpoints e o `AuthController`, porque o pedido trata só da busca de pedido por id.

## Restrições
- Siga as camadas controller -> service -> repository do CLAUDE.md.
- Não altere o teste nem fixe valores para ele passar.
- Não adicione abstrações, opções ou dependências não pedidas.

## Pronto quando
- `GET /pedidos/999` com pedido inexistente retorna 404, coberto por teste.
- Um id existente continua retornando 200 com o mesmo corpo de antes.
- `./mvnw test` passa.

## Autonomia
Pode fazer sem perguntar: editar o service, o controller e os testes; criar um teste novo · Pergunte antes de: adicionar dependência ao `pom.xml`; mudar a configuração de segurança.
Pare e relate se: não conseguir reproduzir; a causa estiver fora do service ou do controller; o teste der 401/403 por causa do Spring Security; algum teste já falhar antes da sua mudança por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o corpo do 404 pode ser o padrão do Spring Boot; não há formato de erro definido pelo projeto.
- confirme: a correção vale só para a busca por id, sem padronizar o tratamento de erros da API toda.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Incluí o que li no projeto: a versão do Spring Boot, que não existe nenhum handler de exceções e que o projeto tem duas versões do JUnit ao mesmo tempo.
- Cortei o stack trace até as linhas do projeto e acrescentei: teste que reproduz o erro, critério de pronto com `./mvnw test` e quando parar (incluindo um 401/403 vindo do Spring Security).
- Deixei duas suposições para você confirmar: o formato do corpo do 404 e a correção valer só para este endpoint.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
