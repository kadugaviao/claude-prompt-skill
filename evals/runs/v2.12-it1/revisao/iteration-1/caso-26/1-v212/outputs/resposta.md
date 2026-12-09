**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça GET /pedidos/999 (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, com spring-boot-starter-web, data-jpa e security.
- Testes: spring-boot-starter-test junto com JUnit 4.13.2 e junit-vintage-engine.
- Hoje `PedidoService.buscar` faz `repo.findById(id).orElseThrow()`.
- Não há classe de tratamento de exceção na árvore de `src/main`. Os testes existentes ficam em `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
Ache a causa raiz e aplique a menor correção que funcione, seguindo as camadas controller -> service -> repository. Escreva um teste que falhe antes da correção e passe depois.
Fora do escopo: outros endpoints com o mesmo padrão (só liste) e a mistura de JUnit 4 e 5 no pom.

## Restrições
- Não altere testes existentes nem fixe valores para eles passarem.
- Não adicione abstrações, opções ou dependências não pedidas.

## Pronto quando
- GET /pedidos/999 responde 404, e um pedido que existe continua respondendo 200.
- `./mvnw test` passa, incluindo o teste novo.

## Autonomia
Pode fazer sem perguntar: editar o código de main e criar testes · Pergunte antes de: adicionar dependência no pom.xml.
Pare e relate se: não conseguir reproduzir o 500; a causa estiver fora de PedidoService e PedidoController; a configuração de security impedir o teste do endpoint; algum teste falhar por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o corpo da resposta 404 pode seguir o padrão do Spring Boot, porque não há formato de erro definido no projeto.
- confirme: o teste pode autenticar ou mockar a security como for preciso para chegar ao endpoint.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei o contexto do pom (versões, security e a mistura de JUnit 4 e 5) e deixei no erro só as linhas do stack trace que importam.
- Acrescentei o critério de pronto (404 para pedido inexistente, 200 para pedido existente e `./mvnw test` passando) e um teste que reproduz o bug.
- Pus outros endpoints e o JUnit fora do escopo e acrescentei quando parar e relatar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
