**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Revise a segurança de `src/main/java/com/exemplo/loja/controller/AuthController.java` e relate só os problemas graves (severidade crítica ou alta).

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security` no `pom.xml`.
- O `AuthController` expõe `POST /auth/login`, com `email` e `senha` recebidos via `@RequestParam`, e usa `ClienteRepository.findFirstByEmail`.
- Entre os arquivos versionados não há nenhuma classe de configuração de segurança. Também não há teste para o `AuthController`; o único teste é `PedidoServiceTest`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/resources/application.properties`, `pom.xml`.

## Tarefa e escopo
Audite o fluxo de login de ponta a ponta: como as credenciais chegam, como são comparadas e guardadas, como o token é gerado e se ele pode ser validado, o que as respostas de erro expõem e como o endpoint se relaciona com a configuração do Spring Security. Investigue no código antes de afirmar algo. Separe o que está confirmado do que é suspeita.
Fora do escopo: achados de severidade média ou baixa e qualidade de código sem impacto na segurança, porque o pedido é só os bugs graves.

## Restrições
- Não altere código, porque a tarefa é só de leitura.

## Pronto quando
- Cada achado aponta o arquivo e a linha e traz a evidência tirada do código lido.

## Autonomia
Suposições: confirme se "graves" significa severidade crítica ou alta. Confirme também se a revisão inclui os arquivos que o `AuthController` usa (`Cliente`, `ClienteRepository`, `application.properties`) e não só o controller. Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela: severidade (crítico, alto) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Troquei "pensa passo a passo" por Esforço alto (`ultrathink`) e tirei o "URGENTE", porque o pedido não dá um prazo concreto.
- Transformei "só os bugs graves" em um filtro de severidade crítica ou alta e tirei a seção "O que manter" do formato.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
