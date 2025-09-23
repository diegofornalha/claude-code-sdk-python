#!/usr/bin/env python3
"""
Teste automatizado do Quiz Claude Code SDK
Simula respostas para demonstração
"""

import sys
import os

# Adicionar path do quiz
sys.path.insert(0, os.path.dirname(__file__))

# Importar componentes do quiz
from quiz_claude_sdk import (
    QUESTOES_BASICAS,
    QUESTOES_INTERMEDIARIAS,
    QUESTOES_AVANCADAS,
    QUESTOES_EXPERT,
    QuizGame
)

def testar_quiz():
    """Testa o sistema de quiz com respostas simuladas"""

    print("="*60)
    print("🧪 TESTE DO QUIZ CLAUDE CODE SDK")
    print("="*60)

    # Criar instância do game
    game = QuizGame()

    # Simular algumas respostas
    questoes_teste = [
        QUESTOES_BASICAS[0],    # query vs client
        QUESTOES_INTERMEDIARIAS[0],  # temperature
        QUESTOES_AVANCADAS[0],   # MCP Tools (gap crítico!)
        QUESTOES_AVANCADAS[1],   # MCP return format (gap crítico!)
        QUESTOES_EXPERT[0]       # streaming
    ]

    print("\n📝 Testando 5 questões essenciais:\n")

    for i, questao in enumerate(questoes_teste, 1):
        print(f"Questão {i}: {questao['pergunta'][:50]}...")
        print(f"  Categoria: {questao['categoria']}")
        print(f"  Pontos: {questao['pontos']}")

        # Simular resposta (algumas certas, algumas erradas)
        if i in [1, 3, 5]:  # Acertar questões 1, 3 e 5
            correto = True
            resposta_simulada = questao['resposta']
        else:  # Errar questões 2 e 4
            correto = False
            resposta_simulada = 'A'

        # Adicionar resposta
        game.adicionar_resposta(questao, correto, tempo_resposta=8.5)

        if correto:
            print(f"  ✅ Resposta correta: {resposta_simulada}")
        else:
            print(f"  ❌ Resposta errada. Correta era: {questao['resposta']}")
        print()

    # Gerar relatório
    game.tempo_total = 42.5
    print("="*60)
    print(game.gerar_relatorio())

    # Mostrar gaps identificados
    print("\n🔍 ANÁLISE DE GAPS:")
    print("-"*40)

    if 'mcp_tools' in game.gaps_identificados or 'hooks' in game.gaps_identificados:
        print("🔴 GAPS CRÍTICOS DETECTADOS!")
        print("   Diego precisa focar em:")
        if 'mcp_tools' in game.gaps_identificados:
            print("   • MCP Tools - 3 semanas de estudo")
            print("     → python examples/exercicios_praticos_pt_br.py 4")
        if 'hooks' in game.gaps_identificados:
            print("   • Hooks System - 3 semanas de estudo")
            print("     → python examples/exercicios_praticos_pt_br.py 5")
    else:
        print("✅ Nenhum gap crítico nesta amostra")

    print("\n" + "="*60)
    print("🎯 Recomendação: Execute o quiz completo para avaliação precisa")
    print("   python examples/quiz_claude_sdk.py --completo")
    print("="*60)

if __name__ == "__main__":
    testar_quiz()