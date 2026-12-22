**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Revise a segurança de `src/main/java/com/exemplo/loja/controller/AuthController.java` e reporte os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security` no `pom.xml`.
- Nenhum dos arquivos versionados é uma classe de configuração do Spring Security.
- O `AuthController` expõe `POST /auth/login` e usa `ClienteRepository.findFirstByEmail`.
- Não há teste para o `AuthController`. O único teste é `PedidoServiceTest`.

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/resources/application.properties
- pom.xml

## Tarefa e escopo
Audite o fluxo de login de ponta a ponta. Olhe autenticação, armazenamento e comparação de senha, geração e validade do token, vazamento de informação em mensagens de erro e respostas, enumeração de usuários, proteção contra força bruta, tratamento de exceções e a configuração do Spring Security que vale de fato (padrão ou explícita).
Fora do escopo: `PedidoController` e `PedidoService`, a não ser que o token emitido aqui seja usado para autorizar o acesso a eles.

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade. Separe o confirmado da suspeita e investigue antes de afirmar.

## Pronto quando
- Cada achado tem arquivo:linha e evidência tirada do código ou da configuração.
- `git status` continua limpo.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "graves" quer dizer severidade crítica e alta. Os demais achados aparecem resumidos, sem ser omitidos.
- confirme: o escopo inclui as classes que o `AuthController` usa (`Cliente`, `ClienteRepository`) e a configuração de segurança da aplicação.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela só com os achados críticos e altos: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados: médios e baixos, uma linha cada, sem omitir nenhum.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- Tirei "pensa passo a passo". Ele virou Esforço alto, e o prompt agora começa com `ultrathink`.
- Tirei "URGENTE". Não há um prazo concreto para registrar como fato.
- "Só os graves" agora significa crítico e alto em detalhe, e os outros achados aparecem em uma linha cada, para nenhum ser descartado.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
