**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Revise a segurança de `src/main/java/com/exemplo/loja/controller/AuthController.java` e reporte só os problemas graves.

## Contexto
- Spring Boot 3.3.5, Java 21, Spring Data JPA, PostgreSQL. O `pom.xml` tem `spring-boot-starter-security`.
- `AuthController` expõe `POST /auth/login` com `email` e `senha` em `@RequestParam`, busca o cliente por `ClienteRepository.findFirstByEmail` e devolve um `Map` com `token`.
- Entre os arquivos versionados, não há classe de configuração do Spring Security.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/resources/application.properties`, `src/main/java/com/exemplo/loja/controller/PedidoController.java` (para ver se e como o token é usado).

## Tarefa e escopo
Analise o fluxo de login de ponta a ponta: como a senha é guardada e comparada, como o token é gerado e validado, o que as respostas de erro expõem e como a configuração de segurança se aplica ao endpoint. Investigue no código antes de afirmar algo e separe o que está confirmado do que é suspeita.
Fora do escopo: problemas médios e baixos, estilo e outros controllers, exceto quando forem necessários para mostrar o impacto de um achado no `AuthController`. O pedido limita a revisão aos bugs graves.

## Restrições
- Não altere código, porque a tarefa é só de leitura.

## Pronto quando
- Cada achado tem arquivo:linha e uma evidência tirada do código ou da configuração.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "graves" quer dizer severidade crítica ou alta.
- confirme: a revisão é do código como está na `main`, sem subir a aplicação.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela: severidade (crítico, alto) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas graves não confirmadas (até 5).
```

**O que mudou:**
- "pensa passo a passo" virou Esforço alto, com `ultrathink` na primeira linha.
- Tirei "URGENTE" porque não havia prazo para registrar como fato.
- "só os bugs graves" virou um limite de escopo (crítico e alto) e uma suposição para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
