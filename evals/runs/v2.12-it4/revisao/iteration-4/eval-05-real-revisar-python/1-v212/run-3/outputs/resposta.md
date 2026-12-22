**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Faça uma auditoria profunda do projeto `fretes` em busca de erros e diga se ele pode ficar como está ou se precisa de mudanças.

## Contexto
- Pacote `fretes` 0.3.0, Python >=3.12. Depende de `requests>=2.32`; `pytest>=8` vem no extra `dev`. Os testes ficam em `tests` (`testpaths`).
- Arquivos versionados: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `logs/app.log`, `pyproject.toml`.

## Insumos
Arquivos a ler: `pyproject.toml`, `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `logs/app.log`.

## Tarefa e escopo
1. Leia todo o código e os testes.
2. Rode `pytest` e registre o resultado. Se o ambiente não tiver as dependências, diga isso e siga com a análise estática.
3. Procure erros nestes pontos: lógica e cálculos (arredondamento, unidades, casos de borda, valores vazios, zero ou negativos); tratamento de erros e exceções; uso de `requests` (timeout, status HTTP, retries, falhas de rede); segurança (segredos, entrada não validada, dados sensíveis no log); empacotamento e imports (layout `src/`, se o pacote importa e instala); cobertura e qualidade dos testes; e o que o `logs/app.log` mostra sobre o comportamento em execução.
4. Reporte todos os achados com severidade e separe o confirmado da suspeita. Antes de afirmar um problema, investigue no código ou rode o teste.

Fora do escopo: estilo e preferências sem impacto em correção, segurança ou manutenção.

## Restrições
- Não altere código, testes nem arquivos, porque a tarefa é só de leitura.
- Cada achado precisa de evidência: arquivo:linha, saída de comando ou linha do log.

## Pronto quando
- Os 5 arquivos de Insumos foram lidos e o resultado de `pytest` foi registrado (ou o motivo de não ter rodado).
- Todo achado da tabela tem evidência.

## Autonomia
Pergunte antes de: instalar dependências ou criar ambiente virtual.
Suposições: "erros" cobre bugs, riscos de segurança, falhas de empacotamento e lacunas de teste; confirme se quer só bugs funcionais (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase (responde "posso deixar assim?").
2. Tabela: severidade (crítico, alto, médio, baixo) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas não confirmadas (até 5).
4. O que manter (até 3).
```

**O que mudou:**
- Troquei "de forma profunda" por uma lista de critérios de auditoria e pelo esforço alto (`ultrathink`).
- "Posso deixar assim?" virou um veredito fechado (APROVAR, APROVAR COM RESSALVAS ou PEDIR MUDANÇAS) e uma tabela de achados com evidência.
- O prompt cita os 5 arquivos do projeto e o comando `pytest` do `pyproject.toml`.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
