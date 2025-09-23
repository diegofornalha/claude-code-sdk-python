# Claude Code SDK para Python

SDK Python para Claude Code. Consulte a [documentação do Claude Code SDK](https://docs.anthropic.com/en/docs/claude-code/sdk/sdk-python) para mais informações.

## Instalação

```bash
pip install claude-code-sdk
```

**Pré-requisitos:**
- Python 3.10+
- Node.js 
- Claude Code: `npm install -g @anthropic-ai/claude-code`

## Início Rápido

```python
import anyio
from claude_code_sdk import query

async def main():
    async for message in query(prompt="Quanto é 2 + 2?"):
        print(message)

anyio.run(main)
```

## Uso Básico: query()

`query()` é uma função assíncrona para consultar o Claude Code. Ela retorna um `AsyncIterator` de mensagens de resposta. Veja [src/claude_code_sdk/query.py](src/claude_code_sdk/query.py).

```python
from claude_code_sdk import query, ClaudeCodeOptions, AssistantMessage, TextBlock

# Consulta simples
async for message in query(prompt="Olá Claude"):
    if isinstance(message, AssistantMessage):
        for block in message.content:
            if isinstance(block, TextBlock):
                print(block.text)

# Com opções
options = ClaudeCodeOptions(
    system_prompt="Você é um assistente útil",
    max_turns=1
)

async for message in query(prompt="Me conte uma piada", options=options):
    print(message)
```

### Usando Ferramentas

```python
options = ClaudeCodeOptions(
    allowed_tools=["Read", "Write", "Bash"],
    permission_mode='acceptEdits'  # aceita automaticamente edições de arquivo
)

async for message in query(
    prompt="Crie um arquivo hello.py", 
    options=options
):
    # Processa uso de ferramentas e resultados
    pass
```

### Diretório de Trabalho

```python
from pathlib import Path

options = ClaudeCodeOptions(
    cwd="/caminho/para/projeto"  # ou Path("/caminho/para/projeto")
)
```

## ClaudeSDKClient

`ClaudeSDKClient` suporta conversas bidirecionais e interativas com o Claude
Code. Veja [src/claude_code_sdk/client.py](src/claude_code_sdk/client.py).

Diferentemente do `query()`, o `ClaudeSDKClient` permite adicionalmente **ferramentas personalizadas** e **hooks**, ambos podem ser definidos como funções Python.

### Ferramentas Personalizadas (como Servidores MCP SDK em Processo)

Uma **ferramenta personalizada** é uma função Python que você pode oferecer ao Claude, para o Claude invocar conforme necessário.

Ferramentas personalizadas são implementadas em servidores MCP em processo que executam diretamente dentro da sua aplicação Python, eliminando a necessidade de processos separados que servidores MCP regulares requerem.

Para um exemplo completo, veja [MCP Calculator](examples/mcp_calculator.py).

#### Criando uma Ferramenta Simples

```python
from claude_code_sdk import tool, create_sdk_mcp_server, ClaudeCodeOptions, ClaudeSDKClient

# Define uma ferramenta usando o decorador @tool
@tool("greet", "Cumprimentar um usuário", {"name": str})
async def greet_user(args):
    return {
        "content": [
            {"type": "text", "text": f"Olá, {args['name']}!"}
        ]
    }

# Cria um servidor MCP SDK
server = create_sdk_mcp_server(
    name="minhas-ferramentas",
    version="1.0.0",
    tools=[greet_user]
)

# Use com Claude
options = ClaudeCodeOptions(
    mcp_servers={"tools": server},
    allowed_tools=["mcp__tools__greet"]
)

async with ClaudeSDKClient(options=options) as client:
    await client.query("Cumprimente Alice")

    # Extrai e imprime resposta
    async for msg in client.receive_response():
        print(msg)
```

#### Benefícios sobre Servidores MCP Externos

- **Sem gerenciamento de subprocessos** - Executa no mesmo processo da sua aplicação
- **Melhor performance** - Sem overhead de IPC para chamadas de ferramentas
- **Deployment mais simples** - Processo Python único ao invés de múltiplos
- **Debug mais fácil** - Todo código executa no mesmo processo
- **Segurança de tipos** - Chamadas diretas de função Python com type hints

#### Migração de Servidores Externos

```python
# ANTES: Servidor MCP externo (processo separado)
options = ClaudeCodeOptions(
    mcp_servers={
        "calculator": {
            "type": "stdio",
            "command": "python",
            "args": ["-m", "calculator_server"]
        }
    }
)

# DEPOIS: Servidor MCP SDK (em processo)
from my_tools import add, subtract  # Suas funções de ferramenta

calculator = create_sdk_mcp_server(
    name="calculator",
    tools=[add, subtract]
)

options = ClaudeCodeOptions(
    mcp_servers={"calculator": calculator}
)
```

#### Suporte a Servidores Mistos

Você pode usar tanto servidores MCP SDK quanto externos juntos:

```python
options = ClaudeCodeOptions(
    mcp_servers={
        "internal": sdk_server,      # Servidor SDK em processo
        "external": {                # Servidor subprocesso externo
            "type": "stdio",
            "command": "external-server"
        }
    }
)
```

### Hooks

Um **hook** é uma função Python que a *aplicação* Claude Code (*não* o Claude) invoca em pontos específicos do loop do agente Claude. Hooks podem fornecer processamento determinístico e feedback automatizado para o Claude. Leia mais na [Referência de Hooks do Claude Code](https://docs.anthropic.com/en/docs/claude-code/hooks).

Para mais exemplos, veja examples/hooks.py.

#### Exemplo

```python
from claude_code_sdk import ClaudeCodeOptions, ClaudeSDKClient, HookMatcher

async def check_bash_command(input_data, tool_use_id, context):
    tool_name = input_data["tool_name"]
    tool_input = input_data["tool_input"]
    if tool_name != "Bash":
        return {}
    command = tool_input.get("command", "")
    block_patterns = ["foo.sh"]
    for pattern in block_patterns:
        if pattern in command:
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": f"Comando contém padrão inválido: {pattern}",
                }
            }
    return {}

options = ClaudeCodeOptions(
    allowed_tools=["Bash"],
    hooks={
        "PreToolUse": [
            HookMatcher(matcher="Bash", hooks=[check_bash_command]),
        ],
    }
)

async with ClaudeSDKClient(options=options) as client:
    # Teste 1: Comando com padrão proibido (será bloqueado)
    await client.query("Execute o comando bash: ./foo.sh --help")
    async for msg in client.receive_response():
        print(msg)

    print("\n" + "=" * 50 + "\n")

    # Teste 2: Comando seguro que deve funcionar
    await client.query("Execute o comando bash: echo 'Olá do exemplo de hooks!'")
    async for msg in client.receive_response():
        print(msg)
```


## Tipos

Veja [src/claude_code_sdk/types.py](src/claude_code_sdk/types.py) para definições completas de tipos:
- `ClaudeCodeOptions` - Opções de configuração
- `AssistantMessage`, `UserMessage`, `SystemMessage`, `ResultMessage` - Tipos de mensagem
- `TextBlock`, `ToolUseBlock`, `ToolResultBlock` - Blocos de conteúdo

## Tratamento de Erros

```python
from claude_code_sdk import (
    ClaudeSDKError,      # Erro base
    CLINotFoundError,    # Claude Code não instalado
    CLIConnectionError,  # Problemas de conexão
    ProcessError,        # Processo falhou
    CLIJSONDecodeError,  # Problemas de parsing JSON
)

try:
    async for message in query(prompt="Olá"):
        pass
except CLINotFoundError:
    print("Por favor instale o Claude Code")
except ProcessError as e:
    print(f"Processo falhou com código de saída: {e.exit_code}")
except CLIJSONDecodeError as e:
    print(f"Falha ao analisar resposta: {e}")
```

Veja [src/claude_code_sdk/_errors.py](src/claude_code_sdk/_errors.py) para todos os tipos de erro.

## Ferramentas Disponíveis

Veja a [documentação do Claude Code](https://docs.anthropic.com/en/docs/claude-code/settings#tools-available-to-claude) para uma lista completa de ferramentas disponíveis.

## Exemplos

Veja [examples/quick_start.py](examples/quick_start.py) para um exemplo completo e funcional.

Veja [examples/streaming_mode.py](examples/streaming_mode.py) para exemplos abrangentes envolvendo `ClaudeSDKClient`. Você pode até executar exemplos interativos no IPython a partir de [examples/streaming_mode_ipython.py](examples/streaming_mode_ipython.py).

## Licença

MIT
