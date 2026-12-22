**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Revise a segurança do `AuthController` e reporte os bugs graves (crítico e alto) em detalhe.

## Contexto
- Spring Boot 3.3.5, Java 21. O `pom.xml` inclui `spring-boot-starter-security`, `spring-boot-starter-data-jpa` e o driver `postgresql`.
- O `AuthController` expõe `POST /auth/login`, que recebe `email` e `senha` por `@RequestParam`, consulta `ClienteRepository.findFirstByEmail` e devolve um `Map` com `token`.
- Não existe classe de configuração de segurança em `src/main/java` (pastas atuais: controller, service, repository, model).

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java (alvo)
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/resources/application.properties
- pom.xml

## Tarefa e escopo
Audite o fluxo de login do `AuthController` quanto a autenticação, armazenamento e comparação de senha, geração e validade do token, vazamento de informação em erros e respostas, enumeração de usuários, força bruta, transporte das credenciais e o efeito da configuração de segurança do Spring (ou da falta dela) nesse endpoint.
Fora do escopo: `PedidoController` e `PedidoService`. Só entram se um achado do login afetar diretamente esses arquivos, e aí em uma linha.

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade. Separe o confirmado da suspeita e investigue no código antes de afirmar.

## Pronto quando
- Cada achado crítico ou alto tem arquivo:linha e evidência tirada do código ou da configuração lida.
- Nenhum achado foi omitido: os de severidade média ou baixa aparecem em "Outros achados".

## Autonomia
Suposições: "graves" = crítico e alto (confirme:). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela só com crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados: uma linha cada, sem omitir nenhum.
4. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Tirei o "URGENTE" (o pedido não dá um prazo concreto) e o "pensa passo a passo", que virou Esforço alto com `ultrathink`.
- "Só os graves" agora significa crítico e alto em detalhe, mais uma seção "Outros achados" para não sumir nenhum problema.
- Acrescentei critérios de auditoria, os arquivos relacionados, a regra de não alterar código e um critério de pronto verificável.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
