# Exercício 4.2 — MCP server local (TODO list)

Servidor **MCP** (Model Context Protocol) em Python usando `FastMCP` (transporte `stdio`) que expõe *tools* para gerenciar tarefas consumindo a API REST do Exercício 4.1 (`http://localhost:8000`).

## Arquitetura

```
Agente / LLM ──MCP (stdio)──▶ servidor_mcp.py ──HTTP──▶ API 4.1 (localhost:8000)
```

## Tools expostas

| Tool | Assinatura | Ação na API 4.1 |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | `POST /tarefas` |
| `listar_tarefas` | `listar_tarefas() -> list` | `GET /tarefas` |

## Estrutura

- `servidor_mcp.py` — servidor MCP com `FastMCP`
- `cliente_teste.py` — cliente MCP (`stdio`) que executa as tools e imprime um único JSON no stdout
- `requirements.txt` — dependências (`mcp`, `httpx`)
- `.autograde-exercise` — identificação do exercício (`4.2`)

## Como executar localmente

1. **Terminal A** — suba a API do Exercício 4.1:
   ```bash
   uvicorn app.main:app --port 8000
   ```
2. **Terminal B** — neste repositório:
   ```bash
   pip install -r requirements.txt
   python cliente_teste.py
   ```

Saída esperada (envelope JSON único):

```json
{
  "tools": ["criar_tarefa", "listar_tarefas"],
  "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false},
  "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]
}
```

## Validação com o autograder

Com a API do 4.1 em execução em `http://localhost:8000`:

```bash
autograde validar 4.2
```

## Reflexão

**O que o MCP escondeu?** O MCP tornou irrelevantes para quem chama todos os detalhes de transporte e contrato HTTP da API — endereço base (`localhost:8000`), rotas (`/tarefas`), verbos (`POST`/`GET`), cabeçalhos e serialização JSON — expondo apenas ferramentas tipadas com nome, parâmetros e retorno.
