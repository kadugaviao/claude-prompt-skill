**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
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

**O que mudou:**
- Coloquei os fatos que li no código: as versões, o `orElseThrow()` da linha 7, o teste que já existe e o controller devolvendo a entidade (deixei esse último fora do escopo).
- O prompt agora pede um teste que falha antes e passa depois, usa `./mvnw test` como critério e diz quando parar e relatar, por exemplo se o teste precisar de um banco rodando.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
