**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Corrija o GET /pedidos/999, que devolve 500 quando o pedido não existe. Ele deve devolver 404.

## Contexto
- Spring Boot 3.3.5, Java 21, com spring-boot-starter-web, data-jpa e security.
- Os testes usam spring-boot-starter-test e também junit 4.13.2 com junit-vintage-engine. Já existe `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
- Hoje `PedidoService.buscar` (linha 7) faz `repo.findById(id).orElseThrow()`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
1. Reproduza o 500 com um teste que chame GET /pedidos/999 para um id que não existe.
2. Identifique a causa raiz antes de alterar qualquer código.
3. Aplique a correção mínima, respeitando as camadas controller -> service -> repository.
Fora do escopo: outros endpoints que usem o mesmo padrão. Liste-os na resposta, sem alterar.

## Restrições
- Não altere o teste nem fixe valores para ele passar.
- Não adicione abstrações, opções ou configurabilidade que não foram pedidas.

## Pronto quando
- O novo teste falha antes da correção e passa depois.
- GET /pedidos/{id} com um id existente continua devolvendo 200.
- `./mvnw test` passa por inteiro.

## Autonomia
Pode fazer sem perguntar: criar e editar testes e código em `src/`, rodar `./mvnw test`.
Pergunte antes de: adicionar dependência ao `pom.xml`.
Pare e relate se: não conseguir reproduzir o 500; a causa estiver fora de PedidoService/PedidoController; o Spring Security bloquear a requisição antes do controller; algum teste já falhar por outro motivo.
Suposições: confirme: basta o status 404, e o corpo da resposta segue o padrão do Spring Boot, já que o pedido não define um formato. Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz o bug: falhava antes e passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei os critérios de pronto: um teste que falha antes da correção, o 200 para um id existente continuar funcionando e `./mvnw test` passando.
- O stack trace ficou só com as linhas do projeto. Acrescentei o contexto lido no código (versões, a linha `orElseThrow()` e o Spring Security, que pode barrar a requisição no teste).

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
