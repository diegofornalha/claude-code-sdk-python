# End-para-End testes for Claude Code SDK

este diretório contains end-para-end testes aquele executar against the actual Claude API para verificar real-world functionality.

## Requisitos

### API Key (obrigatório)

estes testes require a valid Anthropic API key. The testes will **fail** se `ANTHROPIC_API_KEY` is não set.

Set your API key antes running testes:

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

### Dependencies

instalar the desenvolvimento dependencies:

```bash
pip install -e ".[dev]"
```

## Running the testes

### executar todos e2e testes:

```bash
python -m pytest e2e-tests/ -v
```

### executar com e2e marker only:

```bash
python -m pytest e2e-tests/ -v -m e2e
```

### executar a specific teste:

```bash
python -m pytest e2e-tests/test_mcp_calculator.py::test_basic_addition -v
```

## Cost Considerations

⚠️ **Importante**: estes testes make actual API calls para Claude, qual incur costs based on your Anthropic pricing plan.

- Each teste typically uses 1-3 API calls
- testes use simples prompts para minimize token Uso
- The completo teste suite should cost menos than $0.10 para executar

## teste Coverage

### MCP Calculator testes (`test_mcp_calculator.py`)

testes the MCP (Model Context Protocol) integração com calculator tools:

- **test_basic_addition**: Verifies the adicionar tool executes correctly
- **test_division**: testes division com decimal results
- **test_square_root**: Validates square root calculations
- **test_power**: testes exponentiation
- **test_multi_step_calculation**: Verifies multiple tools can be used in sequence
- **test_tool_permissions_enforced**: Ensures permission system works correctly

Each teste validates:
1. Tools are actually called (ToolUseBlock present in resposta)
2. Correct tool inputs are provided
3. Expected results are returned
4. Permission system is enforced

## CI/CD integração

estes testes executar automatically on:
- Pushes para `main` ramo (via GitHub Actions)
- manual fluxo de trabalho dispatch

The fluxo de trabalho uses `ANTHROPIC_API_KEY` de GitHub Secrets.

## Troubleshooting

### "ANTHROPIC_API_KEY environment variável is obrigatório" erro
- Set your API key: `export ANTHROPIC_API_KEY=sk-ant-...`
- The testes will não skip - they require the key para executar

### testes timing out
- verificar your API key is valid e has quota available
- Ensure rede connectivity para api.anthropic.com

### Permission denied erros
- verificar the `allowed_tools` parâmetro includes the necessary MCP tools
- verificar aquele tool names match the expected format (e.g., `mcp__calc__add`)

## Adding novo E2E testes

quando adding novo e2e testes:

1. Mark testes com `@pytest.mark.e2e` decorator
2. Use the `api_key` fixture para ensure API key is available
3. Keep prompts simples para minimize costs
4. verificar actual tool execution, não just mocked responses
5. Document any special Configuração Requisitos in este README