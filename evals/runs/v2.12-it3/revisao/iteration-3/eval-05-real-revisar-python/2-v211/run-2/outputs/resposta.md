**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto (para executar aqui, rode `/effort xhigh` antes de responder sim)

```text
ultrathink
Audite o projeto `fretes` a fundo em busca de erros e diga se ele pode ficar como está ou se precisa de mudanças.

## Contexto
- Pacote Python `fretes` 0.3.0, `requires-python >=3.12`, dependência `requests>=2.32`; `pytest>=8` no extra `dev`, com `testpaths = ["tests"]`.
- Arquivos versionados: `src/fretes/frete.py` (12 linhas), `src/fretes/relatorio.py` (11), `tests/test_frete.py` (4), `logs/app.log` (480), `pyproject.toml`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `pyproject.toml`, `logs/app.log`.

## Tarefa e escopo
1. Leia todo o código e os testes; rode `pytest` (instale com `pip install -e .[dev]` num venv, se preciso).
2. Analise por estes critérios: correção da lógica (cálculos, arredondamento, tipos, casos de borda como valores zero, negativos ou ausentes), tratamento de erros, uso de `requests` (timeout, status HTTP, exceções), segurança (segredos, entradas não validadas), cobertura e qualidade dos testes, empacotamento (`pyproject.toml`: build-system, layout `src/`, versões) e higiene do repositório (o que está versionado).
3. Use `logs/app.log` como evidência de erros em execução real, ligando cada erro do log ao trecho de código responsável.
Fora do escopo: refatorações de estilo sem impacto em comportamento.

## Restrições
- Não altere código, testes nem arquivos do repositório, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade, separe o confirmado (com evidência: arquivo:linha, saída de teste ou linha do log) da suspeita e investigue antes de afirmar.

## Pronto quando
- `pytest` foi rodado e o resultado está relatado (ou o motivo de não ter rodado).
- Todos os arquivos de Insumos foram lidos e cada achado tem evidência.

## Autonomia
Suposições: "deixar assim" significa usar o projeto em produção na versão atual (confirme:); critérios de severidade padrão (crítico, alto, médio, baixo). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: severidade (crítico, alto, médio, baixo) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas não confirmadas (até 5).
4. O que manter (até 3).
```

**O que mudou:**
- Pedi um veredito explícito para responder ao "posso deixar assim", com critérios de auditoria concretos.
- Incluí `logs/app.log` como evidência de erros reais e `pytest` como verificação.
- Defini que a tarefa é só de leitura e que todo achado precisa de evidência.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
