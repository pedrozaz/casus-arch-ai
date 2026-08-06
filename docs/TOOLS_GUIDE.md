# 🛠️ Guia de Desenvolvimento de Ferramentas (Skills) do Casus

Este guia ensina como criar novas ferramentas (skills) para o **Casus**.

Graças ao sistema de **Auto-Discovery**, qualquer nova classe criada dentro do diretório `src/casus/tools/` que herde de `BaseTool` será automaticamente detectada e registrada pelo sistema ao iniciar.

---

## 📌 Estrutura de uma Ferramenta

Para criar uma ferramenta, basta criar um arquivo Python na pasta `src/casus/tools/` (ex: `src/casus/tools/exemplo.py`) com a seguinte estrutura:

```python
"""Exemplo de ferramenta customizada para o Casus."""

from typing import Any

from casus.tools.base import BaseTool


class MinhaNovaFerramentaTool(BaseTool):
    """Descrição breve da ferramenta."""

    name = "minha_ferramenta"
    description = (
        "Explique de forma clara o que a ferramenta faz. "
        "Exemplo: Obtém a previsão do tempo para uma cidade."
    )
    parameters = {
        "type": "object",
        "properties": {
            "cidade": {
                "type": "string",
                "description": "Nome da cidade a consultar (ex: 'São Paulo').",
            }
        },
        "required": ["cidade"],
    }

    def execute(self, cidade: str, **kwargs: Any) -> str:
        try:
            return f"A previsão do tempo para {cidade} é de 25°C e ensolarado."
        except Exception as e:
            return f"Erro ao executar ferramenta: {e}"
```

---

## 🔍 Regras e Boas Práticas

1. **Nome da Variável de Esquema**: Use estritamente o nome `parameters` (com **e**) na sua classe.
2. **Retorno em Texto**: O método `execute` deve **sempre retornar uma `str`**. A LLM usará essa string de retorno para compor a resposta final ao usuário em linguagem natural.
3. **Erros Amigáveis**: Trate exceções dentro de um bloco `try/except` e retorne mensagens de erro claras em caso de falhas de execução.
4. **Sem Registro Manual**: Não é necessário importar sua nova ferramenta no `main.py`. O `ToolRegistry.discover_tools()` cuida de tudo automaticamente.
