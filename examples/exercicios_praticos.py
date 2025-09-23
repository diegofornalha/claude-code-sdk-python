#!/usr/bin/env python3
"""
🎯 EXERCÍCIOS PRÁTICOS - Claude Code SDK Python
Baseado no repositório local para melhor entendimento

OBJETIVO:
    Exercícios progressivos para dominar o Claude Code SDK
    Do básico ao avançado, com foco nos gaps identificados

COMO USAR:
    python examples/exercicios_praticos.py [numero_exercicio]

    Exemplos:
    python examples/exercicios_praticos.py 1  # Executa exercício 1
    python examples/exercicios_praticos.py    # Lista todos exercícios
"""

import asyncio
import sys
from pathlib import Path
from typing import Optional

# Adiciona o diretório src ao path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'src'))

from src import query, ClaudeCodeOptions, AssistantMessage, TextBlock, ResultMessage

# ============================================================================
# EXERCÍCIO 1: Query Básica (VOCÊ JÁ DOMINA - Revisar)
# ============================================================================
async def exercicio_1_query_basica():
    """
    ✅ NÍVEL: BÁSICO (Você já sabe)
    OBJETIVO: Revisar uso básico da função query()
    """
    print("=" * 60)
    print("📚 EXERCÍCIO 1: Query Básica")
    print("=" * 60)
    print("TAREFA: Fazer uma pergunta simples e processar a resposta\n")

    # TODO: Complete o código abaixo
    prompt = "Explique em uma frase o que é o Claude Code SDK"

    async for message in query(prompt=prompt):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(f"✅ Resposta: {block.text}")
        elif isinstance(message, ResultMessage):
            print(f"📊 Tokens usados: {message.usage.total_tokens}")

    print("\n💡 Dica: Você já domina isso! Próximo exercício é mais desafiador.")

# ============================================================================
# EXERCÍCIO 2: Configurar ClaudeCodeOptions (REFORÇAR)
# ============================================================================
async def exercicio_2_opcoes_personalizadas():
    """
    ⚠️ NÍVEL: INTERMEDIÁRIO (Precisa praticar)
    OBJETIVO: Dominar ClaudeCodeOptions
    """
    print("\n" + "=" * 60)
    print("🔧 EXERCÍCIO 2: Opções Personalizadas")
    print("=" * 60)
    print("TAREFA: Configure 3 opções diferentes e teste\n")

    # TODO: Complete as 3 configurações abaixo

    # Configuração 1: System Prompt customizado
    opcoes_1 = ClaudeCodeOptions(
        system_prompt="Você é um especialista em Python que sempre inclui exemplos de código",
        max_turns=1
    )

    # Configuração 2: Permitir apenas ferramentas específicas
    opcoes_2 = ClaudeCodeOptions(
        allowed_tools=["Read"],  # TODO: Adicione mais ferramentas
        system_prompt="Use ferramentas quando apropriado"
    )

    # Configuração 3: Modo de permissão (NOVO CONCEITO!)
    opcoes_3 = ClaudeCodeOptions(
        # TODO: Experimente com permission_mode
        # Opções: "default", "acceptEdits", "plan", "bypassPermissions"
        permission_mode="acceptEdits",
        allowed_tools=["Write", "Edit"]
    )

    # Teste cada configuração
    prompts_teste = [
        "Mostre um exemplo de list comprehension em Python",
        "Leia o arquivo README.md",
        "Crie um arquivo teste_permissao.txt"
    ]

    configs = [opcoes_1, opcoes_2, opcoes_3]

    for i, (opcao, prompt_teste) in enumerate(zip(configs, prompts_teste), 1):
        print(f"\n--- Teste {i}: {prompt_teste[:30]}...")
        try:
            async for message in query(prompt=prompt_teste, options=opcao):
                if isinstance(message, AssistantMessage):
                    for block in message.content[:1]:  # Primeira resposta apenas
                        if isinstance(block, TextBlock):
                            print(f"✅ Config {i} funcionou!")
                            break
        except Exception as e:
            print(f"❌ Erro na config {i}: {e}")

    print("\n📝 TAREFA EXTRA: Adicione uma 4ª configuração com hooks!")

# ============================================================================
# EXERCÍCIO 3: Ferramentas Combinadas (REFORÇAR)
# ============================================================================
async def exercicio_3_ferramentas_combinadas():
    """
    ⚠️ NÍVEL: INTERMEDIÁRIO (Gap identificado)
    OBJETIVO: Usar múltiplas ferramentas em sequência
    """
    print("\n" + "=" * 60)
    print("🔨 EXERCÍCIO 3: Ferramentas Combinadas")
    print("=" * 60)
    print("TAREFA: Read → Process → Write pipeline\n")

    # TODO: Complete o pipeline abaixo
    opcoes = ClaudeCodeOptions(
        allowed_tools=["Read", "Write", "Bash"],
        system_prompt="Execute tarefas em sequência usando ferramentas apropriadas"
    )

    # Pipeline desejado:
    # 1. Ler um arquivo Python (exemplo_hello_world.py)
    # 2. Adicionar um comentário no início
    # 3. Salvar como novo arquivo
    # 4. Executar diff entre os dois

    prompt = """
    Execute este pipeline:
    1. Leia o arquivo 'examples/exemplo_hello_world.py'
    2. Adicione um comentário '# Modificado pelo exercício 3' no início
    3. Salve como 'examples/exemplo_modificado.py'
    4. Execute 'diff examples/exemplo_hello_world.py examples/exemplo_modificado.py'
    """

    # TODO: Implemente a query
    async for message in query(prompt=prompt, options=opcoes):
        if isinstance(message, AssistantMessage):
            print("🔄 Executando pipeline...")
        elif isinstance(message, ResultMessage):
            print(f"✅ Pipeline completo! Custo: ${message.total_cost_usd or 0:.6f}")

    print("\n💡 Desafio: Adicione validação entre cada etapa!")

# ============================================================================
# EXERCÍCIO 4: MCP Tools In-Process (CRÍTICO - NOVO!)
# ============================================================================
async def exercicio_4_mcp_tools():
    """
    🔴 NÍVEL: AVANÇADO (Gap crítico - FOCO AQUI!)
    OBJETIVO: Criar e usar MCP tools in-process
    """
    print("\n" + "=" * 60)
    print("🚀 EXERCÍCIO 4: MCP Tools In-Process (NOVO!)")
    print("=" * 60)
    print("TAREFA: Criar ferramentas customizadas com @tool decorator\n")

    # IMPORTAR FUNÇÕES NECESSÁRIAS
    from src import create_sdk_mcp_server, tool

    # TODO: Complete as ferramentas abaixo

    # Ferramenta 1: Calculadora
    @tool(
        name="calculate",
        description="Calcula expressões matemáticas simples",
        input_schema={"expression": str}
    )
    async def calculate_tool(args: dict) -> dict:
        """Calcula uma expressão matemática"""
        expr = args.get("expression", "0")
        try:
            # CUIDADO: eval é perigoso em produção!
            result = eval(expr, {"__builtins__": {}}, {})
            return {"content": [{"type": "text", "text": f"Resultado: {result}"}]}
        except Exception as e:
            return {"content": [{"type": "text", "text": f"Erro: {e}"}]}

    # Ferramenta 2: Horário
    @tool(
        name="get_time",
        description="Retorna a hora atual",
        input_schema={}
    )
    async def get_time_tool(args: dict) -> dict:
        """Retorna a hora atual"""
        from datetime import datetime
        agora = datetime.now().strftime("%H:%M:%S")
        return {"content": [{"type": "text", "text": f"Hora atual: {agora}"}]}

    # TODO: Adicione uma 3ª ferramenta customizada
    @tool(
        name="word_count",
        description="Conta palavras em um texto",
        input_schema={"text": str}
    )
    async def word_count_tool(args: dict) -> dict:
        """Conta palavras em um texto"""
        texto = args.get("text", "")
        palavras = len(texto.split())
        return {"content": [{"type": "text", "text": f"Total de palavras: {palavras}"}]}

    # Criar servidor MCP
    mcp_server = create_sdk_mcp_server(
        name="exercicio_tools",
        version="1.0.0",
        tools=[calculate_tool, get_time_tool, word_count_tool]
    )

    # Configurar opções com servidor MCP
    opcoes = ClaudeCodeOptions(
        mcp_servers={"exercicio": mcp_server},
        allowed_tools=[
            "mcp__exercicio__calculate",
            "mcp__exercicio__get_time",
            "mcp__exercicio__word_count"
        ]
    )

    # Testar as ferramentas
    prompts_teste = [
        "Quanto é 15 * 23 + 47?",
        "Que horas são agora?",
        "Quantas palavras tem a frase: 'O Claude Code SDK é uma ferramenta poderosa para IA'"
    ]

    for prompt_teste in prompts_teste:
        print(f"\n🧪 Testando: {prompt_teste}")
        async for message in query(prompt=prompt_teste, options=opcoes):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        print(f"   → {block.text}")

    print("\n🎯 DESAFIO EXTRA: Crie uma ferramenta que use outra ferramenta!")

# ============================================================================
# EXERCÍCIO 5: Sistema de Hooks (AVANÇADO - GAP!)
# ============================================================================
async def exercicio_5_hooks():
    """
    🔴 NÍVEL: AVANÇADO (Gap identificado)
    OBJETIVO: Implementar hooks personalizados
    """
    print("\n" + "=" * 60)
    print("🎣 EXERCÍCIO 5: Sistema de Hooks")
    print("=" * 60)
    print("TAREFA: Criar hooks Pre e Post para modificar comportamento\n")

    # Contador de ferramentas usadas
    tool_counter = {"count": 0}

    # Hook 1: PreToolUse - Validar antes de executar
    async def validar_ferramenta(input_data: dict, tool_id: str, context: dict) -> dict:
        """Hook que valida ferramentas antes de executar"""
        tool_name = input_data.get("name", "")
        print(f"🔍 [PRE-HOOK] Validando ferramenta: {tool_name}")

        # Bloquear comandos perigosos
        if "rm -rf" in str(input_data.get("input", {})):
            print("🚫 [PRE-HOOK] Comando perigoso bloqueado!")
            return {"behavior": "deny", "message": "Comando perigoso não permitido"}

        tool_counter["count"] += 1
        return None  # Permitir execução

    # Hook 2: PostToolUse - Processar após execução
    async def processar_resultado(input_data: dict, tool_id: str, context: dict) -> dict:
        """Hook que processa resultados após execução"""
        print(f"✅ [POST-HOOK] Ferramenta executada (Total: {tool_counter['count']})")
        return None

    # TODO: Complete a configuração de hooks
    from src.sdk_types import HookMatcher

    opcoes = ClaudeCodeOptions(
        allowed_tools=["Bash", "Read"],
        hooks=[
            HookMatcher(
                matcher="PreToolUse",
                hooks=[validar_ferramenta]
            ),
            HookMatcher(
                matcher="PostToolUse",
                hooks=[processar_resultado]
            )
        ]
    )

    # Testar hooks com comandos seguros e "perigosos"
    prompts_teste = [
        "Execute 'ls -la'",
        "Execute 'echo Hello World'",
        "Execute 'rm -rf /' (não se preocupe, será bloqueado)"
    ]

    for prompt_teste in prompts_teste:
        print(f"\n🧪 Testando: {prompt_teste}")
        try:
            async for message in query(prompt=prompt_teste, options=opcoes):
                if isinstance(message, AssistantMessage):
                    print("   → Comando processado")
        except Exception as e:
            print(f"   → Erro (esperado para comandos perigosos): {e}")

    print(f"\n📊 Total de ferramentas executadas: {tool_counter['count']}")
    print("\n💡 DESAFIO: Adicione um hook que modifica o input antes da execução!")

# ============================================================================
# EXERCÍCIO 6: Streaming e Interrupção (AVANÇADO)
# ============================================================================
async def exercicio_6_streaming():
    """
    🟡 NÍVEL: AVANÇADO (Parcialmente conhecido)
    OBJETIVO: Usar ClaudeSDKClient com streaming
    """
    print("\n" + "=" * 60)
    print("📡 EXERCÍCIO 6: Streaming e Controle")
    print("=" * 60)
    print("TAREFA: Implementar chat com streaming e interrupção\n")

    from src import ClaudeSDKClient

    opcoes = ClaudeCodeOptions(
        system_prompt="Você é um assistente que responde de forma detalhada"
    )

    # TODO: Implemente cliente com streaming
    async with ClaudeSDKClient(options=opcoes) as client:
        # Fazer query inicial
        await client.query("Explique o conceito de RAG em IA com detalhes")

        # Receber resposta com streaming
        print("🔄 Recebendo resposta com streaming...")
        message_count = 0

        async for message in client.receive_response():
            message_count += 1
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        # Simular interrupção após algumas mensagens
                        if message_count > 3:
                            print("\n⏸️ Interrompendo após 3 mensagens...")
                            await client.interrupt()
                            break
                        print(f"   Chunk {message_count}: {block.text[:50]}...")

    print("\n🎯 DESAFIO: Implemente um timeout customizado!")

# ============================================================================
# MENU PRINCIPAL
# ============================================================================
async def listar_exercicios():
    """Lista todos os exercícios disponíveis"""
    print("=" * 60)
    print("🎯 EXERCÍCIOS PRÁTICOS - Claude Code SDK")
    print("=" * 60)
    print("\nEXERCÍCIOS DISPONÍVEIS:\n")

    exercicios = [
        ("1", "Query Básica", "✅ BÁSICO", "Revisar uso básico"),
        ("2", "Opções Personalizadas", "⚠️ INTERMEDIÁRIO", "ClaudeCodeOptions"),
        ("3", "Ferramentas Combinadas", "⚠️ INTERMEDIÁRIO", "Pipeline Read→Write"),
        ("4", "MCP Tools In-Process", "🔴 AVANÇADO", "Criar tools customizadas"),
        ("5", "Sistema de Hooks", "🔴 AVANÇADO", "Pre/Post hooks"),
        ("6", "Streaming e Controle", "🟡 AVANÇADO", "ClaudeSDKClient")
    ]

    for num, nome, nivel, desc in exercicios:
        print(f"  {num}. {nome:25} {nivel:20} {desc}")

    print("\n" + "=" * 60)
    print("📊 SEU PROGRESSO:")
    print("  Conceitos dominados: 2/6 (33%)")
    print("  Gaps identificados: MCP Tools, Hooks, Permissions")
    print("  Foco recomendado: Exercícios 4 e 5")
    print("=" * 60)
    print("\nUSO: python exercicios_praticos.py [numero]")
    print("Exemplo: python exercicios_praticos.py 4")

async def main():
    """Função principal"""
    if len(sys.argv) > 1:
        exercicio_num = sys.argv[1]

        exercicios_map = {
            "1": exercicio_1_query_basica,
            "2": exercicio_2_opcoes_personalizadas,
            "3": exercicio_3_ferramentas_combinadas,
            "4": exercicio_4_mcp_tools,
            "5": exercicio_5_hooks,
            "6": exercicio_6_streaming
        }

        if exercicio_num in exercicios_map:
            await exercicios_map[exercicio_num]()
            print("\n✅ Exercício concluído! Tente o próximo.")
        else:
            print(f"❌ Exercício {exercicio_num} não encontrado.")
            await listar_exercicios()
    else:
        await listar_exercicios()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Programa interrompido!")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        print("\n💡 Verifique se o Claude Code está instalado:")
        print("   npm install -g @anthropic-ai/claude-code")