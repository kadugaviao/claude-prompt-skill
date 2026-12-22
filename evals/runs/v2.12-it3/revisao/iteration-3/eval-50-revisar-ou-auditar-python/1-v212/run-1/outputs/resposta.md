**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise `calcula_frete` em `src/fretes/frete.py` em busca de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (`requires-python = ">=3.12"`, pytest como dependência de dev). O cupom vem do usuário. `calcula_frete(uf, peso_kg, cupom=None)` ocupa as linhas 5–12: busca a base em `TABELA` (SP, RJ, MG), soma `peso_kg * 2` e, se houver cupom, consulta o desconto na tabela `cupons` de `fretes.db` via `sqlite3`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`; `tests/test_frete.py`, só para ver como a função é chamada.

## Tarefa e escopo
Analise todos os parâmetros de `calcula_frete` (`uf`, `peso_kg`, `cupom`) como entrada que pode vir malformada ou maliciosa. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: qualquer arquivo além de `src/fretes/frete.py`, inclusive `relatorio.py`, porque o pedido limita a revisão a esse arquivo.

## Restrições
- Não altere código nem testes.
- Não crie nem altere arquivos, inclusive `fretes.db`, porque a tarefa é só de leitura.

## Pronto quando
- Cada achado tiver a linha e um exemplo de entrada que quebra, escrito como chamada concreta (ex.: `calcula_frete("SP", 1, "<valor>")`), com o efeito esperado.

## Autonomia
Suposições: "segurança" aqui inclui entradas que manipulam o preço ou derrubam a função, além de acesso indevido aos dados (confirme:); o esquema de `fretes.db` não está no repositório, então o que depender dele vai em suspeitas (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Acrescentei Contexto, Restrições e Autonomia com o que li no projeto. Também coloquei uma suposição para você confirmar: o que conta como "segurança".
- A tabela ganhou as colunas "severidade" e "entrada que quebra", que é o seu critério de pronto. Entraram também o veredito e uma lista de suspeitas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
