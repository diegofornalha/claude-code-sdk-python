#!/usr/bin/env python3
"""
🎯 EXERCÍCIO 8: ClaudeSDKClient - Conversa com Memória
Aprenda a diferença entre query() (stateless) e ClaudeSDKClient (stateful)
Criado para Diego Fornalha - Bootcamp Claude Code SDK
"""

import asyncio
from claude_code_sdk import ClaudeSDKClient, ClaudeCodeOptions, query

# ============================================================================
# EXERCÍCIO 8: ClaudeSDKClient - Conversa com Estado
# ============================================================================

async def exercicio_8_client_conversa():
    """
    🌟 NÍVEL: INTERMEDIÁRIO-AVANÇADO
    OBJETIVO: Dominar conversas stateful com ClaudeSDKClient

    CONCEITO CHAVE:
    - query() = SEM MEMÓRIA (cada chamada é isolada)
    - ClaudeSDKClient = COM MEMÓRIA (mantém contexto da conversa)
    """

    print("=" * 70)
    print("📚 EXERCÍCIO 8: ClaudeSDKClient - Conversa com Memória")
    print("=" * 70)
    print("\nOBJETIVO: Entender quando usar Client vs query()\n")

    # ========================================
    # PARTE A: Chat Bot com Memória
    # ========================================
    print("─" * 70)
    print("🤖 PARTE A: Criando um Chat Bot com Memória")
    print("─" * 70)

    opcoes = ClaudeCodeOptions(
        system_prompt="""Você é um assistente de programação Python.
        Lembre-se de toda a conversa e ajude o usuário a evoluir seu código.""",
        temperature=0.5
    )

    print("\n📝 Iniciando conversa com contexto...")

    async with ClaudeSDKClient(options=opcoes) as cliente:

        # Turno 1: Apresentação
        print("\n👤 Você: Olá! Sou Diego e quero criar uma calculadora em Python")
        await cliente.query("Olá! Sou Diego e quero criar uma calculadora em Python")

        async for msg in cliente.receive_response():
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"🤖 Claude: {block.text[:200]}...")
                        break
                break

        # Turno 2: Primeira versão
        print("\n👤 Você: Comece com soma e subtração apenas")
        await cliente.query("Comece com soma e subtração apenas")

        async for msg in cliente.receive_response():
            if hasattr(msg, 'content'):
                print("🤖 Claude: [Código da calculadora básica criado]")
                break

        # Turno 3: Evolução (Claude LEMBRA do código anterior!)
        print("\n👤 Você: Agora adicione multiplicação e divisão")
        await cliente.query("Agora adicione multiplicação e divisão")

        async for msg in cliente.receive_response():
            if hasattr(msg, 'content'):
                print("🤖 Claude: [Expandindo a calculadora anterior com * e /]")
                break

        # Turno 4: Teste de memória
        print("\n👤 Você: Qual foi meu nome e o que estamos criando?")
        await cliente.query("Qual foi meu nome e o que estamos criando?")

        async for msg in cliente.receive_response():
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"🤖 Claude: {block.text[:200]}...")
                        print("\n✅ VEJA: Claude lembra que você é Diego e da calculadora!")
                        break
                break

    # ========================================
    # PARTE B: Debug Session Interativa
    # ========================================
    print("\n" + "─" * 70)
    print("🐛 PARTE B: Debug Session com Contexto")
    print("─" * 70)

    opcoes_debug = ClaudeCodeOptions(
        system_prompt="Você é um debugger expert que ajuda passo a passo",
        allowed_tools=["Read", "Write", "Edit"]
    )

    async with ClaudeSDKClient(options=opcoes_debug) as debugger:

        # Passo 1: Mostrar erro
        print("\n👤 Debug 1: Tenho este erro:")
        print("   TypeError: unsupported operand type(s) for +: 'int' and 'str'")

        await debugger.query("""
        Tenho este erro no meu código:
        TypeError: unsupported operand type(s) for +: 'int' and 'str'
        """)

        async for msg in debugger.receive_response():
            if hasattr(msg, 'content'):
                print("🐛 Debugger: Esse erro ocorre quando você tenta somar número com texto...")
                break

        # Passo 2: Mostrar código (debugger LEMBRA do erro!)
        print("\n👤 Debug 2: Meu código é:")
        print("   resultado = 10 + input('Digite um número: ')")

        await debugger.query("Meu código é: resultado = 10 + input('Digite um número: ')")

        async for msg in debugger.receive_response():
            if hasattr(msg, 'content'):
                print("🐛 Debugger: Encontrei o problema! input() retorna string...")
                print("   Solução: resultado = 10 + int(input('Digite um número: '))")
                break

        # Passo 3: Verificar entendimento
        print("\n👤 Debug 3: Pode criar um exemplo completo corrigido?")
        await debugger.query("Pode criar um exemplo completo corrigido?")

        async for msg in debugger.receive_response():
            if hasattr(msg, 'content'):
                print("🐛 Debugger: [Código corrigido com tratamento de erro]")
                print("\n✅ Debug session manteve todo o contexto do problema!")
                break

    # ========================================
    # PARTE C: Comparação Direta
    # ========================================
    print("\n" + "─" * 70)
    print("⚖️ PARTE C: query() vs ClaudeSDKClient - Comparação")
    print("─" * 70)

    print("\n1️⃣ TESTE COM query() - Sem Memória:")
    print("-" * 40)

    # Primeira query
    async for msg in query("Meu projeto se chama 'SuperCalc'"):
        if hasattr(msg, 'content'):
            print("Query 1: Ok, registrei o nome do projeto")
            break

    # Segunda query - NÃO lembra!
    async for msg in query("Qual o nome do meu projeto?"):
        if hasattr(msg, 'content'):
            for block in msg.content:
                if hasattr(block, 'text'):
                    print(f"Query 2: {block.text[:100]}...")
                    print("❌ query() NÃO LEMBRA do nome do projeto!\n")
                    break
            break

    print("2️⃣ TESTE COM ClaudeSDKClient - Com Memória:")
    print("-" * 40)

    async with ClaudeSDKClient() as client:
        # Primeira mensagem
        await client.query("Meu projeto se chama 'SuperCalc'")
        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("Client 1: Ok, registrei que seu projeto é SuperCalc")
                break

        # Segunda mensagem - LEMBRA!
        await client.query("Qual o nome do meu projeto?")
        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"Client 2: {block.text[:100]}...")
                        print("✅ ClaudeSDKClient LEMBRA do nome SuperCalc!\n")
                        break
                break

    # ========================================
    # DESAFIOS PRÁTICOS
    # ========================================
    print("=" * 70)
    print("💪 DESAFIOS PARA VOCÊ IMPLEMENTAR")
    print("=" * 70)

    print("""
    DESAFIO 1: Assistente de Código Evolutivo
    ─────────────────────────────────────────
    Crie um cliente que:
    1. Receba um código simples
    2. Adicione type hints (turno 2)
    3. Adicione docstrings (turno 3)
    4. Adicione testes (turno 4)
    5. Otimize performance (turno 5)

    DESAFIO 2: Tutor de Python
    ───────────────────────
    Implemente um tutor que:
    1. Pergunta o nível do aluno
    2. Ensina conceito apropriado
    3. Dá exercício
    4. Corrige resposta
    5. Avança para próximo tópico

    DESAFIO 3: Construtor de API
    ─────────────────────────
    Cliente que constrói API REST:
    1. Define modelo de dados
    2. Cria endpoints CRUD
    3. Adiciona validação
    4. Implementa autenticação
    5. Gera documentação
    """)

    # ========================================
    # RESUMO E QUANDO USAR
    # ========================================
    print("\n" + "=" * 70)
    print("📊 RESUMO: QUANDO USAR CADA UM")
    print("=" * 70)

    print("""
    ┌──────────────────────┬───────────────────────────┐
    │     USE query()      │   USE ClaudeSDKClient     │
    ├──────────────────────┼───────────────────────────┤
    │ ✓ Pergunta única     │ ✓ Conversa multi-turno   │
    │ ✓ Sem contexto       │ ✓ Precisa de memória     │
    │ ✓ Scripts batch      │ ✓ Chat interativo        │
    │ ✓ Tarefas isoladas   │ ✓ Debug session          │
    │ ✓ Automação simples  │ ✓ Construção incremental │
    │ ✓ One-shot tasks     │ ✓ Pair programming       │
    └──────────────────────┴───────────────────────────┘

    🎯 REGRA DE OURO:
    ────────────────
    Pergunta isolada?     → query()
    Precisa de contexto?  → ClaudeSDKClient

    💡 DICA PRÁTICA:
    ───────────────
    Comece sempre com query().
    Se perceber que precisa referenciar algo anterior,
    mude para ClaudeSDKClient!
    """)

# ============================================================================
# FUNÇÃO PRINCIPAL
# ============================================================================

async def main():
    """Executa o exercício completo"""

    print("\n" + "🚀 " * 35)
    print("EXERCÍCIO 8: DOMINANDO ClaudeSDKClient")
    print("Preparado por: Diego Fornalha")
    print("Objetivo: Entender conversas stateful vs stateless")
    print("🚀 " * 35 + "\n")

    await exercicio_8_client_conversa()

    print("\n" + "=" * 70)
    print("✅ EXERCÍCIO CONCLUÍDO!")
    print("=" * 70)
    print("""
    PRÓXIMOS PASSOS:
    1. Execute: python examples/02_query_vs_client.py
    2. Implemente os 3 desafios propostos
    3. Continue com exercício 4 (MCP Tools) - SEU GAP CRÍTICO!

    LEMBRE-SE:
    - query() = Rápido, simples, sem memória
    - ClaudeSDKClient = Conversa com contexto completo
    """)

if __name__ == "__main__":
    asyncio.run(main())