#!/usr/bin/env python3
"""
🎯 query() vs ClaudeSDKClient - Quando usar cada um?
Exemplos práticos mostrando a diferença fundamental
Criado para o bootcamp de Diego Fornalha
"""

import asyncio
from claude_code_sdk import query, ClaudeSDKClient, ClaudeCodeOptions

print("="*70)
print("📚 QUERY vs CLIENT - ENTENDA A DIFERENÇA")
print("="*70)

# ==================================================================
# PARTE 1: query() - STATELESS (Sem memória)
# ==================================================================

async def exemplo_query_stateless():
    """
    query(): Para interações SIMPLES, UNIDIRECIONAIS, STATELESS

    ✅ USE query() quando:
    - Pergunta única com resposta única
    - Não precisa lembrar contexto anterior
    - Tarefas independentes
    - Scripts automatizados
    - Processamento em batch
    """

    print("\n" + "="*70)
    print("1️⃣ QUERY() - Interações Simples e Independentes")
    print("="*70)

    print("\n📝 Exemplo 1.1: Pergunta Simples (One-shot)")
    print("-" * 40)

    # Cada query é INDEPENDENTE - não lembra da anterior
    async for msg in query("Qual a capital do Brasil?"):
        if hasattr(msg, 'content'):
            for block in msg.content:
                if hasattr(block, 'text'):
                    print(f"Resposta: {block.text[:100]}...")

    print("\n📝 Exemplo 1.2: Processamento com Ferramentas")
    print("-" * 40)

    options = ClaudeCodeOptions(
        allowed_tools=["Read", "Write"],
        temperature=0.2  # Baixa para precisão
    )

    prompt = """
    Leia o arquivo README.md e crie um resumo em RESUMO.txt
    com no máximo 3 linhas.
    """

    print("Executando tarefa com ferramentas...")
    async for msg in query(prompt, options=options):
        if hasattr(msg, 'content'):
            print("✅ Tarefa concluída")
            break

    print("\n📝 Exemplo 1.3: Múltiplas Queries Independentes")
    print("-" * 40)

    # Cada pergunta é ISOLADA - sem contexto compartilhado
    perguntas = [
        "Traduza 'hello' para português",
        "Qual é 15 * 23?",
        "Escreva um haiku sobre Python"
    ]

    for pergunta in perguntas:
        print(f"\nPergunta: {pergunta}")
        async for msg in query(pergunta):
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"→ {block.text[:50]}...")
                        break
                break

    print("\n⚠️ IMPORTANTE: Cada query() é ISOLADA - não tem memória!")
    print("Se perguntar 'qual foi minha pergunta anterior?', Claude não saberá!")

# ==================================================================
# PARTE 2: ClaudeSDKClient - STATEFUL (Com memória)
# ==================================================================

async def exemplo_client_stateful():
    """
    ClaudeSDKClient: Para conversas INTERATIVAS, BIDIRECIONAIS, COM ESTADO

    ✅ USE ClaudeSDKClient quando:
    - Conversa com múltiplos turnos
    - Precisa manter contexto/memória
    - Chat interativo
    - Debugging passo a passo
    - Sessões de pair programming
    """

    print("\n" + "="*70)
    print("2️⃣ CLAUDESDKCLIENT - Conversas com Contexto")
    print("="*70)

    print("\n💬 Exemplo 2.1: Conversa com Memória")
    print("-" * 40)

    options = ClaudeCodeOptions(
        system_prompt="Você é um assistente que lembra de toda a conversa"
    )

    # Cliente mantém ESTADO da conversa
    async with ClaudeSDKClient(options=options) as client:

        # Primeira pergunta
        print("\nEu: Me chamo Diego e estou aprendendo Claude Code SDK")
        await client.query("Me chamo Diego e estou aprendendo Claude Code SDK")

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"Claude: {block.text[:100]}...")
                        break
                break

        # Segunda pergunta - Claude LEMBRA do contexto!
        print("\nEu: Qual é meu nome e o que estou aprendendo?")
        await client.query("Qual é meu nome e o que estou aprendendo?")

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"Claude: {block.text[:100]}...")
                        break
                break

        print("\n✅ Veja! O Claude lembrou que você é Diego e está aprendendo SDK!")

    print("\n💬 Exemplo 2.2: Construção Incremental")
    print("-" * 40)

    async with ClaudeSDKClient() as client:

        # Passo 1
        print("\nPasso 1: Criando função")
        await client.query("Crie uma função Python para calcular fatorial")

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("✅ Função criada")
                break

        # Passo 2 - baseado no passo anterior
        print("\nPasso 2: Melhorando a função")
        await client.query("Agora adicione type hints e docstring nessa função")

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("✅ Type hints adicionados")
                break

        # Passo 3 - continua melhorando
        print("\nPasso 3: Otimizando")
        await client.query("Adicione memoização para otimizar performance")

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("✅ Memoização adicionada")
                break

        print("\n🎯 Claude manteve contexto de toda a evolução da função!")

    print("\n💬 Exemplo 2.3: Debugging Interativo")
    print("-" * 40)

    async with ClaudeSDKClient() as client:

        print("\nDebug Session iniciada...")

        # Mostra erro
        await client.query("""
        Tenho este erro no meu código:
        TypeError: query() missing 1 required positional argument: 'prompt'
        """)

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("Claude: Vejo o erro. Vamos resolver...")
                break

        # Continua o debug
        await client.query("Meu código é: query()")

        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("Claude: O problema é que query() precisa de um prompt...")
                break

        print("\n✅ Session de debug mantém todo o contexto do problema!")

# ==================================================================
# PARTE 3: COMPARAÇÃO DIRETA
# ==================================================================

async def comparacao_direta():
    """Mostra a diferença clara entre os dois"""

    print("\n" + "="*70)
    print("3️⃣ COMPARAÇÃO DIRETA - VEJA A DIFERENÇA")
    print("="*70)

    print("\n🔴 SEM MEMÓRIA - query()")
    print("-" * 40)

    # Duas queries independentes
    async for msg in query("Meu nome é Diego"):
        if hasattr(msg, 'content'):
            print("Query 1: Registrei seu nome")
            break

    async for msg in query("Qual é meu nome?"):
        if hasattr(msg, 'content'):
            for block in msg.content:
                if hasattr(block, 'text'):
                    print(f"Query 2: {block.text[:50]}...")
                    print("❌ Claude NÃO lembra! (stateless)")
                    break
            break

    print("\n🟢 COM MEMÓRIA - ClaudeSDKClient")
    print("-" * 40)

    async with ClaudeSDKClient() as client:
        await client.query("Meu nome é Diego")
        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                print("Cliente 1: Registrei seu nome")
                break

        await client.query("Qual é meu nome?")
        async for msg in client.receive_response():
            if hasattr(msg, 'content'):
                for block in msg.content:
                    if hasattr(block, 'text'):
                        print(f"Cliente 2: {block.text[:50]}...")
                        print("✅ Claude LEMBRA! (stateful)")
                        break
                break

# ==================================================================
# PARTE 4: QUANDO USAR CADA UM
# ==================================================================

def quando_usar():
    """Guia de decisão prático"""

    print("\n" + "="*70)
    print("4️⃣ GUIA DE DECISÃO - QUANDO USAR CADA UM")
    print("="*70)

    print("""
    📌 USE query() QUANDO:
    ────────────────────
    ✅ Tarefa única e isolada
    ✅ Não precisa de contexto anterior
    ✅ Script automatizado
    ✅ Processamento em batch
    ✅ Pipeline de tarefas independentes
    ✅ Análise one-shot
    ✅ Geração de conteúdo simples

    EXEMPLOS:
    - "Traduza este texto"
    - "Analise este arquivo"
    - "Gere 10 nomes de variáveis"
    - "Crie um README.md"

    📌 USE ClaudeSDKClient QUANDO:
    ──────────────────────────────
    ✅ Conversa com múltiplos turnos
    ✅ Precisa lembrar informações anteriores
    ✅ Chat interativo com usuário
    ✅ Debugging passo a passo
    ✅ Construção incremental
    ✅ Pair programming
    ✅ Sessão de tutoria/ensino

    EXEMPLOS:
    - Chat bot interativo
    - Assistente de código que evolui
    - Debug session complexa
    - Tutorial passo a passo
    - Refinamento iterativo

    🎯 REGRA DE OURO:
    ─────────────────
    Precisa de MEMÓRIA? → ClaudeSDKClient
    Tarefa ISOLADA?     → query()
    """)

# ==================================================================
# MAIN - EXECUTA TODOS OS EXEMPLOS
# ==================================================================

async def main():
    """Executa todos os exemplos"""

    print("\n🚀 DEMONSTRAÇÃO COMPLETA: query() vs ClaudeSDKClient")
    print("Preparado por: Diego Fornalha")
    print("Objetivo: Entender quando usar cada abordagem\n")

    # Parte 1: query()
    await exemplo_query_stateless()

    # Pausa
    await asyncio.sleep(1)

    # Parte 2: ClaudeSDKClient
    await exemplo_client_stateful()

    # Pausa
    await asyncio.sleep(1)

    # Parte 3: Comparação
    await comparacao_direta()

    # Parte 4: Guia
    quando_usar()

    print("\n" + "="*70)
    print("✅ RESUMO FINAL")
    print("="*70)
    print("""
    query():           Simples, Stateless, One-shot
    ClaudeSDKClient:   Complexo, Stateful, Multi-turn

    💡 DICA: Comece com query().
            Se precisar de memória, mude para ClaudeSDKClient!
    """)

if __name__ == "__main__":
    # Executa demonstração completa
    asyncio.run(main())