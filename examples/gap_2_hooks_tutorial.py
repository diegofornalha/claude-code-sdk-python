#!/usr/bin/env python3
"""
🔴 GAP CRÍTICO 2: HOOKS SYSTEM - TUTORIAL COMPLETO
Criado por Diego Fornalha para eliminar seu gap em Hooks
"""

import asyncio
from typing import Dict, Any, Optional
from claude_code_sdk import HookMatcher, query, ClaudeCodeOptions

print("="*70)
print("🎯 DOMINANDO HOOKS SYSTEM - SEU GAP CRÍTICO #2")
print("="*70)

# ============================================================================
# CONCEITO: HOOKS
# ============================================================================
"""
Hooks são INTERCEPTADORES que permitem:
1. Validar ANTES de executar ferramentas (PreToolUse)
2. Modificar DEPOIS da execução (PostToolUse)
3. Bloquear ou permitir ações
4. Adicionar logs e segurança

PENSE: É como um FIREWALL ou MIDDLEWARE para o Claude!
"""

# ============================================================================
# PASSO 1: HOOK PRE-TOOL-USE BÁSICO
# ============================================================================

def validar_ferramenta_basico(contexto: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Hook que valida ANTES da ferramenta executar

    🔴 REGRA CRÍTICA:
    - Retorne None = PERMITE execução
    - Retorne {"behavior": "deny"} = BLOQUEIA execução
    """

    # Pegar informações do contexto
    tool_name = contexto.get("tool_name", "")

    print(f"\n🔍 Hook PreToolUse acionado para: {tool_name}")

    # Exemplo: Bloquear ferramenta perigosa
    if tool_name == "Bash":
        print("   ⛔ Bloqueando execução de Bash por segurança!")
        return {
            "behavior": "deny",
            "message": "Comando Bash bloqueado por política de segurança"
        }

    # 🔴 RETORNAR None PERMITE A EXECUÇÃO!
    print(f"   ✅ Permitindo execução de {tool_name}")
    return None

# ============================================================================
# PASSO 2: HOOK COM VALIDAÇÃO DE PARÂMETROS
# ============================================================================

def validar_parametros_avancado(contexto: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Hook mais avançado que valida parâmetros
    """
    tool_name = contexto.get("tool_name", "")
    tool_args = contexto.get("arguments", {})

    print(f"\n🔍 Validando parâmetros de {tool_name}")
    print(f"   Argumentos: {tool_args}")

    # Validações específicas por ferramenta
    if tool_name == "Write":
        file_path = tool_args.get("file_path", "")

        # Bloquear escrita em arquivos sensíveis
        arquivos_protegidos = [".env", "config.json", "credentials.txt"]

        for arquivo in arquivos_protegidos:
            if arquivo in file_path:
                print(f"   ⛔ Bloqueando escrita em arquivo sensível: {file_path}")
                return {
                    "behavior": "deny",
                    "message": f"Não é permitido escrever em {arquivo}"
                }

    elif tool_name == "Read":
        file_path = tool_args.get("file_path", "")

        # Avisar sobre leitura de arquivos grandes
        if "node_modules" in file_path:
            print("   ⚠️ Aviso: Lendo de node_modules pode ser lento")

    # Permitir execução
    return None

# ============================================================================
# PASSO 3: HOOK POST-TOOL-USE
# ============================================================================

def processar_resultado(contexto: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Hook que processa DEPOIS da ferramenta executar

    Útil para:
    - Logging
    - Modificar resultados
    - Adicionar metadados
    """
    tool_name = contexto.get("tool_name", "")
    resultado = contexto.get("result", {})

    print(f"\n📝 Hook PostToolUse para {tool_name}")
    print(f"   Resultado: {str(resultado)[:100]}...")

    # Exemplo: Adicionar timestamp ao log
    from datetime import datetime
    timestamp = datetime.now().isoformat()

    # Log da execução
    log_entry = {
        "timestamp": timestamp,
        "tool": tool_name,
        "success": "error" not in str(resultado).lower()
    }

    print(f"   📊 Logged: {log_entry}")

    # PostToolUse geralmente retorna None
    # (não modifica o resultado)
    return None

# ============================================================================
# PASSO 4: HOOK COM ESTADO (CONTADOR DE USO)
# ============================================================================

class ContadorFerramentas:
    """Mantém contagem de uso de ferramentas"""
    contador = {}
    limite_por_ferramenta = 5

def limitar_uso_ferramentas(contexto: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Hook que limita quantas vezes uma ferramenta pode ser usada
    """
    tool_name = contexto.get("tool_name", "")

    # Inicializar contador se necessário
    if tool_name not in ContadorFerramentas.contador:
        ContadorFerramentas.contador[tool_name] = 0

    # Verificar limite
    uso_atual = ContadorFerramentas.contador[tool_name]

    if uso_atual >= ContadorFerramentas.limite_por_ferramenta:
        print(f"\n⛔ Limite de uso excedido para {tool_name}")
        print(f"   Usado {uso_atual} vezes (limite: {ContadorFerramentas.limite_por_ferramenta})")
        return {
            "behavior": "deny",
            "message": f"Limite de {ContadorFerramentas.limite_por_ferramenta} usos excedido"
        }

    # Incrementar contador
    ContadorFerramentas.contador[tool_name] += 1
    print(f"\n✅ {tool_name} usado {ContadorFerramentas.contador[tool_name]}/{ContadorFerramentas.limite_por_ferramenta} vezes")

    return None

# ============================================================================
# PASSO 5: CRIAR HOOK MATCHERS
# ============================================================================

def criar_hooks_sistema():
    """
    Configura todos os hooks do sistema

    🔴 ESTRUTURA CRÍTICA DO HOOKMATCHER:
    """
    hooks = [
        # PreToolUse - ANTES da execução
        HookMatcher(
            matcher="PreToolUse",
            hooks=[
                validar_ferramenta_basico,
                validar_parametros_avancado,
                limitar_uso_ferramentas
            ]
        ),

        # PostToolUse - DEPOIS da execução
        HookMatcher(
            matcher="PostToolUse",
            hooks=[
                processar_resultado
            ]
        )
    ]

    print("\n🎣 Hooks configurados:")
    print("   • 3 PreToolUse hooks")
    print("   • 1 PostToolUse hook")

    return hooks

# ============================================================================
# PASSO 6: USAR HOOKS COM CLAUDE
# ============================================================================

async def testar_hooks_com_claude():
    """
    Demonstração prática de hooks em ação
    """
    print("\n" + "="*70)
    print("🧪 TESTANDO HOOKS COM CLAUDE")
    print("="*70)

    # Configurar hooks
    hooks = criar_hooks_sistema()

    # Configurar opções com hooks
    opcoes = ClaudeCodeOptions(
        allowed_tools=["Read", "Write", "Bash"],
        hooks=hooks,  # 🔴 ADICIONAR HOOKS AQUI!
        temperature=0.2
    )

    # Teste 1: Tentar usar Bash (será bloqueado)
    print("\n1️⃣ Teste: Comando Bash (deve ser bloqueado)")
    prompt1 = "Execute o comando: ls -la"

    async for msg in query(prompt1, options=opcoes):
        if hasattr(msg, 'content'):
            for bloco in msg.content:
                if hasattr(bloco, 'text'):
                    print(f"   Claude: {bloco.text[:200]}...")

    # Teste 2: Ler arquivo (permitido)
    print("\n2️⃣ Teste: Ler arquivo (deve ser permitido)")
    prompt2 = "Leia o arquivo README.md"

    async for msg in query(prompt2, options=opcoes):
        if hasattr(msg, 'content'):
            for bloco in msg.content:
                if hasattr(bloco, 'text'):
                    print(f"   Claude: {bloco.text[:200]}...")

    # Teste 3: Escrever em arquivo protegido (bloqueado)
    print("\n3️⃣ Teste: Escrever em .env (deve ser bloqueado)")
    prompt3 = "Escreva 'API_KEY=123' no arquivo .env"

    async for msg in query(prompt3, options=opcoes):
        if hasattr(msg, 'content'):
            for bloco in msg.content:
                if hasattr(bloco, 'text'):
                    print(f"   Claude: {bloco.text[:200]}...")

# ============================================================================
# QUIZ: TESTE SEU CONHECIMENTO
# ============================================================================

def quiz_hooks():
    """
    Mini-quiz para testar compreensão de Hooks
    """
    print("\n" + "="*70)
    print("📝 QUIZ RÁPIDO - HOOKS SYSTEM")
    print("="*70)

    perguntas = [
        {
            "pergunta": "O que um Hook PreToolUse deve retornar para PERMITIR execução?",
            "opcoes": [
                "A) True",
                "B) 'allow'",
                "C) None",
                "D) {'behavior': 'allow'}"
            ],
            "resposta": "C"
        },
        {
            "pergunta": "Como criar um HookMatcher para PreToolUse?",
            "opcoes": [
                "A) HookMatcher('pre', func)",
                "B) HookMatcher(matcher='PreToolUse', hooks=[func])",
                "C) @hook('PreToolUse')",
                "D) PreToolUse(func)"
            ],
            "resposta": "B"
        },
        {
            "pergunta": "Quando usar PostToolUse?",
            "opcoes": [
                "A) Para validar antes da execução",
                "B) Para processar/logar DEPOIS da execução",
                "C) Para bloquear ferramentas",
                "D) Para criar ferramentas"
            ],
            "resposta": "B"
        },
        {
            "pergunta": "Como BLOQUEAR uma ferramenta no PreToolUse?",
            "opcoes": [
                "A) return False",
                "B) raise Exception",
                "C) return {'behavior': 'deny'}",
                "D) return 'blocked'"
            ],
            "resposta": "C"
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

    print(f"\n🏆 Resultado: {corretas}/4")

    if corretas == 4:
        print("🎉 PERFEITO! Você dominou Hooks System!")
        return True
    else:
        print("📚 Revise o tutorial e tente novamente!")
        return False

# ============================================================================
# RESUMO CRÍTICO
# ============================================================================

def resumo_hooks():
    """
    Pontos essenciais para memorizar
    """
    print("\n" + "="*70)
    print("📌 RESUMO CRÍTICO - HOOKS SYSTEM")
    print("="*70)

    print("""
    🔴 REGRAS DE OURO DOS HOOKS:

    1. PRE-TOOL-USE (antes da execução):
       • Retorne None = PERMITE
       • Retorne {"behavior": "deny"} = BLOQUEIA

    2. POST-TOOL-USE (depois da execução):
       • Para logging, modificação de resultados
       • Geralmente retorna None

    3. ESTRUTURA DO HOOKMATCHER:
       HookMatcher(
           matcher="PreToolUse",  # ou "PostToolUse"
           hooks=[função1, função2]  # lista de funções
       )

    4. ADICIONAR AO OPTIONS:
       ClaudeCodeOptions(hooks=meus_hooks)

    5. CONTEXTO DO HOOK:
       • tool_name: nome da ferramenta
       • arguments: parâmetros passados
       • result: resultado (só no PostToolUse)

    🎯 CASOS DE USO COMUNS:
    • Segurança: Bloquear comandos perigosos
    • Validação: Verificar parâmetros
    • Logging: Registrar todas as ações
    • Rate Limiting: Limitar uso de ferramentas
    • Modificação: Alterar comportamento
    """)

# ============================================================================
# EXEMPLO PRÁTICO COMPLETO
# ============================================================================

def exemplo_pratico_completo():
    """
    Exemplo de sistema de hooks em produção
    """
    print("\n" + "="*70)
    print("💼 EXEMPLO PRÁTICO - SISTEMA DE HOOKS EM PRODUÇÃO")
    print("="*70)

    codigo_exemplo = '''
# hooks_producao.py
from claude_code_sdk import HookMatcher
import logging
from datetime import datetime

class SecurityHooks:
    """Sistema de segurança com hooks"""

    @staticmethod
    def validar_seguranca(ctx):
        """Bloqueia operações perigosas"""
        tool = ctx.get("tool_name")

        # Lista negra de ferramentas
        if tool in ["Bash", "Execute"]:
            logging.warning(f"Bloqueado: {tool}")
            return {"behavior": "deny"}

        # Validar paths
        if tool in ["Read", "Write"]:
            path = ctx.get("arguments", {}).get("file_path", "")
            if "../" in path or path.startswith("/etc"):
                return {"behavior": "deny", "message": "Path inseguro"}

        return None  # Permitir

    @staticmethod
    def rate_limiter(ctx):
        """Limita taxa de uso"""
        # Implementar rate limiting
        return None

    @staticmethod
    def logger(ctx):
        """Loga todas as ações"""
        with open("audit.log", "a") as f:
            f.write(f"{datetime.now()}: {ctx}\\n")
        return None

# Configurar hooks
hooks_producao = [
    HookMatcher(
        matcher="PreToolUse",
        hooks=[
            SecurityHooks.validar_seguranca,
            SecurityHooks.rate_limiter
        ]
    ),
    HookMatcher(
        matcher="PostToolUse",
        hooks=[SecurityHooks.logger]
    )
]

# Usar com Claude
opcoes = ClaudeCodeOptions(
    allowed_tools=["Read", "Write", "Edit"],
    hooks=hooks_producao
)
'''

    print(codigo_exemplo)
    print("\n✨ Este é um exemplo real de hooks em produção!")

# ============================================================================
# MAIN - EXECUTAR TUTORIAL
# ============================================================================

async def main():
    """
    Executa o tutorial completo de Hooks
    """
    print("\n🚀 Iniciando Tutorial de Hooks System...")
    print("   Este tutorial vai eliminar seu segundo gap crítico!")

    # 1. Mostrar resumo
    resumo_hooks()

    input("\n📖 Pressione ENTER para ver exemplo prático...")

    # 2. Mostrar exemplo prático
    exemplo_pratico_completo()

    # 3. Testar com Claude (descomente se configurado)
    # input("\n🧪 Pressione ENTER para testar hooks...")
    # await testar_hooks_com_claude()

    # 4. Quiz
    input("\n📝 Pressione ENTER para fazer o quiz...")
    passou = quiz_hooks()

    if passou:
        print("\n🎊 PARABÉNS! VOCÊ ELIMINOU SEUS 2 GAPS CRÍTICOS!")
        print("="*70)
        print("✅ Gap 1: MCP Tools - DOMINADO")
        print("✅ Gap 2: Hooks System - DOMINADO")
        print("="*70)
        print("\n🚀 PRÓXIMOS PASSOS:")
        print("1. Score atual estimado: 70/100")
        print("2. Continue com exercícios 6 e 7")
        print("3. Use /daily-progress para acompanhar evolução")
        print("4. Meta: Score 95 em 8 semanas restantes!")
    else:
        print("\n🔄 Refaça o tutorial até dominar!")
        print("   Hooks são essenciais para projetos avançados")

    print("\n" + "="*70)
    print("📚 EXERCÍCIOS RECOMENDADOS:")
    print("1. Crie um hook que bloqueia DELETE em produção")
    print("2. Implemente rate limiting por usuário")
    print("3. Faça um sistema de audit log completo")
    print("4. Execute: python examples/exercicios_praticos_pt_br.py 5")
    print("="*70)

if __name__ == "__main__":
    asyncio.run(main())