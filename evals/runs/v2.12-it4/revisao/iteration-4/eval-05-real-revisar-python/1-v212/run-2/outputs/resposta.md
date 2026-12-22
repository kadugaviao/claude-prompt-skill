**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Faça uma auditoria profunda do projeto `fretes` em busca de erros e diga se ele pode ficar como está ou se precisa de mudanças.

## Contexto
- Projeto Python `fretes` 0.3.0, `requires-python = ">=3.12"`, depende de `requests>=2.32`; o pytest (`>=8`) fica no extra `dev`, com `testpaths = ["tests"]`.
- O git rastreia só 5 arquivos: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `pyproject.toml` e `logs/app.log`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `pyproject.toml`, `logs/app.log`.

## Tarefa e escopo
1. Leia todos os arquivos acima.
2. Rode a suíte de testes (`pytest`) e registre o resultado.
3. Procure erros nestes pontos: lógica e cálculos (arredondamento, valores monetários, casos de borda, entradas inválidas); tratamento de erros e exceções; uso de `requests` (timeout, status HTTP, falhas de rede, retentativas); segurança (segredos no código ou no log, entrada sem validação); compatibilidade com Python 3.12+; cobertura dos testes (o que `tests/test_frete.py` não testa, sobretudo `relatorio.py`); o que `logs/app.log` mostra sobre falhas em execução; configuração do `pyproject.toml`; arquivos que não deveriam estar versionados.
4. Reporte todos os achados com severidade. Separe o que foi confirmado (por teste, execução ou trecho de código) do que é só suspeita, e investigue antes de afirmar.

Fora do escopo: corrigir os problemas, porque a tarefa é só avaliar.

## Restrições
- Não altere código, testes nem configuração, porque a tarefa é só de leitura.
- Se precisar provar um achado, use um script temporário fora do repositório e cite o comando e a saída.

## Pronto quando
- Os 5 arquivos foram lidos e `pytest` foi rodado (ou o motivo de não ter rodado foi relatado).
- Cada achado confirmado aponta arquivo:linha e traz a evidência.

## Autonomia
Pergunte antes de: instalar dependências fora de um ambiente virtual; executar código que faça requisições HTTP reais.
Suposições: "deixar assim" quer dizer "pronto para uso sem mudanças"; confirme: o projeto vai rodar em produção, o que deixa o critério de severidade mais rígido (diga se alguma suposição estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase (isso responde "posso deixar assim?").
2. Tabela: severidade (crítico, alto, médio, baixo) | arquivo:linha | problema | evidência | sugestão.
3. Resultado do `pytest`: comando e resumo da saída.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- Troquei "de forma profunda" por esforço alto e por uma lista do que verificar nos arquivos do projeto.
- Acrescentei um veredito que responde direto se você pode "deixar assim", e uma regra para não alterar nada no projeto.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
