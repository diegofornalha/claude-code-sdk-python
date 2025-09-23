# Fluxo de Trabalho

```bash
# Lint e estilo
# Verifica problemas e corrige automaticamente
python -m ruff check src/ tests/ --fix
python -m ruff format src/ tests/

# Verificação de tipos (apenas para src/)
python -m mypy src/

# Executa todos os testes
python -m pytest tests/

# Executa arquivo de teste específico
python -m pytest tests/test_client.py
```

# Estrutura da Base de Código

- `src/claude_code_sdk/` - Pacote principal
  - `client.py` - ClaudeSDKClient para sessões interativas
  - `query.py` - Função de consulta única
  - `types.py` - Definições de tipos
  - `_internal/` - Detalhes de implementação interna
    - `transport/subprocess_cli.py` - Gerenciamento de subprocesso CLI
    - `message_parser.py` - Lógica de parsing de mensagens
