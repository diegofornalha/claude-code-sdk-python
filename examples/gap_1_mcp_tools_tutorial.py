#!/usr/bin/env python3
"""
🔴 GAP CRÍTICO 1: MCP TOOLS - TUTORIAL COMPLETO
Criado por Diego Fornalha para eliminar seu gap em MCP Tools
"""

import asyncio
from typing import Dict, Any
from claude_code_sdk import tool, create_sdk_mcp_server, query, ClaudeCodeOptions

print("="*70)
print("🎯 DOMINANDO MCP TOOLS - SEU GAP CRÍTICO #1")
print("="*70)

# ============================================================================
# CONCEITO: MCP (Model Context Protocol) Tools
# ============================================================================
"""
MCP Tools permitem criar ferramentas CUSTOMIZADAS que o Claude pode usar.
Imagine dar superpoderes personalizados ao Claude!

ESTRUTURA OBRIGATÓRIA:
1. Decorator @tool
2. Função async
3. Retorno específico: {"content": [{"type": "text", "text": "..."}]}
"""

# ============================================================================
# PASSO 1: CRIAR UMA MCP TOOL BÁSICA
# ============================================================================

@tool(
    name="calculadora",
    description="Calcula expressões matemáticas",
    input_schema={
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "Expressão matemática para calcular"
            }
        },
        "required": ["expression"]
    }
)
async def calculadora_tool(args: Dict[str, Any]) -> Dict[str, Any]:
    """
    ⚠️ ATENÇÃO: Esta é a estrutura CORRETA de retorno!
    Você ERROU isso no quiz - vamos corrigir agora!
    """
    try:
        # Pegar a expressão dos argumentos
        expr = args.get("expression", "0")

        # Calcular (cuidado com eval em produção!)
        resultado = eval(expr)

        # 🔴 ESTRUTURA DE RETORNO CRÍTICA - MEMORIZE!
        return {
            "content": [
                {
                    "type": "text",
                    "text": f"Resultado: {resultado}"
                }
            ]
        }
    except Exception as e:
        return {
            "content": [
                {
                    "type": "text",
                    "text": f"Erro ao calcular: {str(e)}"
                }
            ]
        }

# ============================================================================
# PASSO 2: CRIAR FERRAMENTA MAIS COMPLEXA
# ============================================================================

@tool(
    name="analisador_codigo",
    description="Analisa complexidade de código Python",
    input_schema={
        "type": "object",
        "properties": {
            "codigo": {"type": "string", "description": "Código Python para analisar"},
            "metrica": {
                "type": "string",
                "enum": ["linhas", "funcoes", "complexidade"],
                "description": "Tipo de análise"
            }
        },
        "required": ["codigo", "metrica"]
    }
)
async def analisador_codigo_tool(args: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ferramenta mais avançada com múltiplas opções
    """
    codigo = args.get("codigo", "")
    metrica = args.get("metrica", "linhas")

    resultado = ""

    if metrica == "linhas":
        linhas = codigo.count('\n') + 1
        resultado = f"O código tem {linhas} linhas"

    elif metrica == "funcoes":
        funcoes = codigo.count('def ')
        classes = codigo.count('class ')
        resultado = f"Encontrei {funcoes} funções e {classes} classes"

    elif metrica == "complexidade":
        # Análise simplificada de complexidade
        ifs = codigo.count('if ')
        loops = codigo.count('for ') + codigo.count('while ')
        complexidade = ifs + loops

        nivel = "Baixa" if complexidade < 5 else "Média" if complexidade < 10 else "Alta"
        resultado = f"Complexidade: {nivel} ({complexidade} pontos)"

    # 🔴 SEMPRE RETORNE NESTE FORMATO!
    return {
        "content": [
            {
                "type": "text",
                "text": resultado
            }
        ]
    }

# ============================================================================
# PASSO 3: FERRAMENTA COM ESTADO (AVANÇADO)
# ============================================================================

class ContadorGlobal:
    """Simula um estado persistente"""
    valor = 0

@tool(
    name="contador",
    description="Contador persistente que mantém estado",
    input_schema={
        "type": "object",
        "properties": {
            "acao": {
                "type": "string",
                "enum": ["incrementar", "decrementar", "resetar", "ver"],
                "description": "Ação no contador"
            },
            "quantidade": {
                "type": "number",
                "description": "Quantidade para incrementar/decrementar",
                "default": 1
            }
        },
        "required": ["acao"]
    }
)
async def contador_tool(args: Dict[str, Any]) -> Dict[str, Any]:
    """
    Exemplo de tool com estado persistente
    """
    acao = args.get("acao")
    quantidade = args.get("quantidade", 1)

    if acao == "incrementar":
        ContadorGlobal.valor += quantidade
        msg = f"Incrementado para {ContadorGlobal.valor}"
    elif acao == "decrementar":
        ContadorGlobal.valor -= quantidade
        msg = f"Decrementado para {ContadorGlobal.valor}"
    elif acao == "resetar":
        ContadorGlobal.valor = 0
        msg = "Contador resetado para 0"
    else:  # ver
        msg = f"Valor atual: {ContadorGlobal.valor}"

    return {
        "content": [{"type": "text", "text": msg}]
    }

# ============================================================================
# PASSO 4: CRIAR SERVIDOR MCP
# ============================================================================

async def criar_servidor_mcp():
    """
    Cria e configura o servidor MCP com todas as ferramentas
    """
    print("\n📡 Criando servidor MCP...")

    # Registrar todas as ferramentas
    ferramentas = [
        calculadora_tool,
        analisador_codigo_tool,
        contador_tool
    ]

    # Criar servidor (exemplo conceitual)
    servidor = await create_sdk_mcp_server(
        name="meu_servidor_mcp",
        tools=ferramentas
    )

    print("✅ Servidor MCP criado com 3 ferramentas customizadas!")
    return servidor

# ============================================================================
# PASSO 5: USAR AS FERRAMENTAS COM CLAUDE
# ============================================================================

async def testar_mcp_tools():
    """
    Demonstração de uso das MCP tools com Claude
    """
    print("\n🧪 TESTANDO MCP TOOLS COM CLAUDE")
    print("-"*50)

    # Configurar opções permitindo nossas ferramentas
    opcoes = ClaudeCodeOptions(
        # 🔴 IMPORTANTE: Permitir as ferramentas customizadas!
        allowed_tools=["calculadora", "analisador_codigo", "contador"],
        temperature=0.2  # Mais determinístico para testes
    )

    # Teste 1: Calculadora
    print("\n1️⃣ Testando Calculadora:")
    prompt1 = "Use a ferramenta calculadora para calcular: 42 * 17 + 99"

    async for msg in query(prompt1, options=opcoes):
        if hasattr(msg, 'content'):
            for bloco in msg.content:
                if hasattr(bloco, 'text'):
                    print(f"   Claude: {bloco.text}")

    # Teste 2: Analisador
    print("\n2️⃣ Testando Analisador de Código:")
    codigo_exemplo = '''
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(fibonacci(i))
'''

    prompt2 = f"Analise a complexidade deste código:\n{codigo_exemplo}"

    async for msg in query(prompt2, options=opcoes):
        if hasattr(msg, 'content'):
            for bloco in msg.content:
                if hasattr(bloco, 'text'):
                    print(f"   Claude: {bloco.text}")

    # Teste 3: Contador
    print("\n3️⃣ Testando Contador Persistente:")
    prompts_contador = [
        "Use o contador para incrementar 5 vezes",
        "Agora decremente 2",
        "Qual o valor atual do contador?"
    ]

    for prompt in prompts_contador:
        print(f"\n   Você: {prompt}")
        async for msg in query(prompt, options=opcoes):
            if hasattr(msg, 'content'):
                for bloco in msg.content:
                    if hasattr(bloco, 'text'):
                        print(f"   Claude: {bloco.text[:100]}...")  # Limitar output

# ============================================================================
# QUIZ: TESTE SEU CONHECIMENTO
# ============================================================================

def quiz_mcp_tools():
    """
    Mini-quiz para testar se você entendeu
    """
    print("\n" + "="*70)
    print("📝 QUIZ RÁPIDO - MCP TOOLS")
    print("="*70)

    perguntas = [
        {
            "pergunta": "Qual decorator usamos para criar uma MCP tool?",
            "opcoes": ["A) @mcp_tool", "B) @tool", "C) @custom_tool", "D) @claude_tool"],
            "resposta": "B"
        },
        {
            "pergunta": "Qual a estrutura de retorno CORRETA de uma MCP tool?",
            "opcoes": [
                "A) return resultado",
                "B) return {'result': valor}",
                "C) return {'content': [{'type': 'text', 'text': 'resultado'}]}",
                "D) return None"
            ],
            "resposta": "C"
        },
        {
            "pergunta": "As funções MCP tool devem ser:",
            "opcoes": ["A) síncronas", "B) assíncronas (async)", "C) generators", "D) classes"],
            "resposta": "B"
        }
    ]

    corretas = 0
    for i, q in enumerate(perguntas, 1):
        print(f"\nPergunta {i}: {q['pergunta']}")
        for opcao in q['opcoes']:
            print(f"  {opcao}")

        resposta = input("Sua resposta: ").upper()
        if resposta == q['resposta']:
            print("✅ Correto!")
            corretas += 1
        else:
            print(f"❌ Incorreto. Resposta certa: {q['resposta']}")

    print(f"\n🏆 Resultado: {corretas}/3")

    if corretas == 3:
        print("🎉 PERFEITO! Você dominou MCP Tools!")
        return True
    else:
        print("📚 Revise o tutorial e tente novamente!")
        return False

# ============================================================================
# RESUMO CRÍTICO
# ============================================================================

def resumo_mcp_tools():
    """
    Os pontos mais importantes para memorizar
    """
    print("\n" + "="*70)
    print("📌 RESUMO CRÍTICO - MCP TOOLS")
    print("="*70)

    print("""
    1. ESTRUTURA DA FERRAMENTA:
       @tool(name="nome", description="desc", input_schema={...})
       async def minha_tool(args: Dict) -> Dict:
           ...

    2. RETORNO OBRIGATÓRIO:
       return {
           "content": [
               {"type": "text", "text": "resultado"}
           ]
       }

    3. PERMITIR NO OPTIONS:
       ClaudeCodeOptions(allowed_tools=["minha_tool"])

    4. SEMPRE ASYNC:
       async def tool() - NUNCA def tool()

    5. ARGUMENTOS:
       args é um dicionário com os parâmetros
    """)

# ============================================================================
# MAIN - EXECUTAR TUTORIAL
# ============================================================================

async def main():
    """
    Executa o tutorial completo
    """
    print("\n🚀 Iniciando Tutorial MCP Tools...")
    print("   Este tutorial vai eliminar seu gap crítico!")

    # 1. Mostrar resumo
    resumo_mcp_tools()

    input("\n📖 Pressione ENTER para ver as ferramentas em ação...")

    # 2. Criar servidor (conceitual)
    # await criar_servidor_mcp()

    # 3. Testar com Claude (descomente se tiver o SDK configurado)
    # await testar_mcp_tools()

    # 4. Quiz
    input("\n📝 Pressione ENTER para fazer o quiz...")
    passou = quiz_mcp_tools()

    if passou:
        print("\n✅ GAP 1 RESOLVIDO! Próximo: Hooks System")
        print("   Execute: python gap_2_hooks_tutorial.py")
    else:
        print("\n🔄 Refaça o tutorial até acertar todas!")
        print("   Este é seu gap crítico - dedique tempo!")

    print("\n" + "="*70)
    print("🎯 PRÓXIMOS PASSOS:")
    print("1. Pratique criando suas próprias MCP tools")
    print("2. Execute: python examples/exercicios_praticos_pt_br.py 4")
    print("3. Revise diariamente por 3 semanas")
    print("="*70)

if __name__ == "__main__":
    asyncio.run(main())