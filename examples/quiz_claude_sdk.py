#!/usr/bin/env python3
"""
🎯 Quiz Claude Code SDK - Perguntas Conceituais
Foco em entender conceitos, não sintaxe
Criado por Diego Fornalha para o Bootcamp Claude Code SDK
"""

import random
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List

# ============================================================================
# BANCO DE QUESTÕES
# ============================================================================

QUESTOES_BASICAS = [
    {
        "id": "B1",
        "pergunta": "Qual exemplo ilustra a diferença entre stateless (query) e stateful (ClaudeSDKClient)?",
        "opcoes": [
            "A) query() é mais rápido, Client é mais lento",
            "B) query(): cada pergunta isolada. Client: conversa contínua com contexto",
            "C) query() usa internet, Client funciona offline",
            "D) query() é gratuito, Client é pago"
        ],
        "resposta": "B",
        "explicacao": "query() trata cada pergunta isoladamente sem lembrar anteriores. ClaudeSDKClient mantém o histórico da conversa, lembrando do contexto",
        "pontos": 10,
        "categoria": "conceitos fundamentais",
        "link_exercicio": "python examples/02_query_vs_client.py"
    },
    {
        "id": "B2",
        "pergunta": "Por que Claude Code SDK não usa API keys?",
        "opcoes": [
            "A) É menos seguro",
            "B) Usa autenticação integrada via claude login",
            "C) API keys são obsoletas",
            "D) Para economizar recursos"
        ],
        "resposta": "B",
        "explicacao": "O SDK usa 'claude login' que gerencia a autenticação de forma segura e integrada, eliminando a necessidade de gerenciar API keys",
        "pontos": 10,
        "categoria": "autenticação",
        "link_exercicio": "python examples/01_hello_claude.py"
    },
    {
        "id": "B3",
        "pergunta": "Qual é a principal vantagem de usar ClaudeSDKClient sobre query()?",
        "opcoes": [
            "A) É mais rápido",
            "B) Mantém contexto da conversa",
            "C) Usa menos memória",
            "D) Funciona offline"
        ],
        "resposta": "B",
        "explicacao": "ClaudeSDKClient mantém o contexto entre mensagens, ideal para conversas contínuas onde o histórico é importante",
        "pontos": 10,
        "categoria": "arquitetura",
        "link_exercicio": "python examples/02_query_vs_client.py"
    }
]

QUESTOES_INTERMEDIARIAS = [
    {
        "id": "I1",
        "pergunta": "O que significa 'temperature' no contexto de modelos de linguagem?",
        "opcoes": [
            "A) Controle de velocidade de resposta",
            "B) Balanceamento entre criatividade e precisão",
            "C) Temperatura do processador",
            "D) Tamanho da resposta"
        ],
        "resposta": "B",
        "explicacao": "Temperature controla o balanceamento entre respostas criativas (valores altos) e determinísticas (valores baixos)",
        "pontos": 15,
        "categoria": "conceitos LLM",
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 2"
    },
    {
        "id": "I2",
        "pergunta": "Por que limitar ferramentas com allowed_tools?",
        "opcoes": [
            "A) Para economizar recursos",
            "B) Por segurança e controle de escopo",
            "C) Para acelerar respostas",
            "D) É obrigatório sempre"
        ],
        "resposta": "B",
        "explicacao": "Limitar ferramentas garante que o modelo só use capacidades apropriadas para a tarefa, aumentando segurança e previsibilidade",
        "pontos": 15,
        "categoria": "boas práticas",
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 3"
    },
    {
        "id": "I3",
        "pergunta": "Qual é o conceito de 'system prompt' no Claude Code SDK?",
        "opcoes": [
            "A) Mensagem de erro do sistema",
            "B) Instruções base que guiam o comportamento do modelo",
            "C) Prompt do usuário",
            "D) Configuração do sistema operacional"
        ],
        "resposta": "B",
        "explicacao": "System prompt define o comportamento e personalidade base do assistente, mantendo-se constante durante a conversa",
        "pontos": 15,
        "categoria": "configuração",
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 2"
    }
]

QUESTOES_AVANCADAS = [
    {
        "id": "A1",
        "pergunta": "O que são MCP Tools no contexto do Claude Code SDK?",
        "opcoes": [
            "A) Ferramentas de compilação",
            "B) Ferramentas customizadas que estendem capacidades do modelo",
            "C) Ferramentas de monitoramento",
            "D) Ferramentas de debug"
        ],
        "resposta": "B",
        "explicacao": "MCP Tools são ferramentas customizadas que você pode criar para estender as capacidades do Claude além das ferramentas nativas",
        "pontos": 25,
        "categoria": "extensibilidade",
        "gap_critico": True,
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 4"
    },
    {
        "id": "A2",
        "pergunta": "Qual é o propósito do sistema de Hooks no Claude Code SDK?",
        "opcoes": [
            "A) Criar interfaces visuais",
            "B) Interceptar e controlar execução de ferramentas",
            "C) Conectar com bancos de dados",
            "D) Gerar logs automáticos"
        ],
        "resposta": "B",
        "explicacao": "Hooks permitem interceptar eventos antes e depois do uso de ferramentas, possibilitando validação, logging e controle de execução",
        "pontos": 25,
        "categoria": "controle",
        "gap_critico": True,
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 5"
    },
    {
        "id": "A3",
        "pergunta": "Quando um Hook deve bloquear uma operação?",
        "opcoes": [
            "A) Sempre que possível",
            "B) Quando detecta operação não segura ou não permitida",
            "C) Nunca deve bloquear",
            "D) Apenas em produção"
        ],
        "resposta": "B",
        "explicacao": "Hooks devem bloquear operações quando detectam tentativas de ações não seguras, não autorizadas ou fora do escopo permitido",
        "pontos": 25,
        "categoria": "segurança",
        "gap_critico": True,
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 5"
    }
]

QUESTOES_EXPERT = [
    {
        "id": "E1",
        "pergunta": "O que é streaming no contexto do Claude Code SDK?",
        "opcoes": [
            "A) Transmissão de vídeo",
            "B) Receber respostas incrementais conforme são geradas",
            "C) Upload de arquivos grandes",
            "D) Download de modelos"
        ],
        "resposta": "B",
        "explicacao": "Streaming permite receber partes da resposta conforme são geradas, melhorando a experiência do usuário em respostas longas",
        "pontos": 20,
        "categoria": "performance",
        "link_exercicio": "python examples/exercicio_8_client_stateful.py"
    },
    {
        "id": "E2",
        "pergunta": "Por que async/await é fundamental no Claude Code SDK?",
        "opcoes": [
            "A) É mais moderno",
            "B) Permite operações não-bloqueantes e melhor performance",
            "C) É opcional",
            "D) Apenas por compatibilidade"
        ],
        "resposta": "B",
        "explicacao": "Async/await permite que o código execute outras tarefas enquanto aguarda respostas do modelo, melhorando significativamente a performance",
        "pontos": 20,
        "categoria": "programação assíncrona",
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 1"
    },
    {
        "id": "E3",
        "pergunta": "Qual é a vantagem de usar subagentes especializados?",
        "opcoes": [
            "A) São mais baratos",
            "B) Divisão de tarefas complexas em especialidades",
            "C) Funcionam offline",
            "D) Não precisam de configuração"
        ],
        "resposta": "B",
        "explicacao": "Subagentes especializados permitem dividir tarefas complexas, onde cada agente é otimizado para uma função específica",
        "pontos": 20,
        "categoria": "arquitetura multi-agente",
        "link_exercicio": "python examples/exercicios_praticos_pt_br.py 7"
    }
]

# Combinar todas as questões
TODAS_QUESTOES = QUESTOES_BASICAS + QUESTOES_INTERMEDIARIAS + QUESTOES_AVANCADAS + QUESTOES_EXPERT

# ============================================================================
# SISTEMA SIMPLIFICADO
# ============================================================================

class QuizSimples:
    def __init__(self):
        self.ultima_resposta_correta = False
        self.categoria_atual = None
        self.questoes_respondidas = self.carregar_historico()

    def carregar_historico(self) -> List[str]:
        """Carrega IDs de questões já respondidas"""
        historico_file = Path.home() / '.claude' / 'logs' / 'quiz_simples.json'
        if historico_file.exists():
            try:
                with open(historico_file, 'r') as f:
                    data = json.load(f)
                    return data.get('questoes_respondidas', [])
            except:
                pass
        return []

    def salvar_resposta(self, questao_id: str, correto: bool):
        """Salva resposta no histórico"""
        if questao_id not in self.questoes_respondidas:
            self.questoes_respondidas.append(questao_id)

        historico_file = Path.home() / '.claude' / 'logs' / 'quiz_simples.json'
        historico_file.parent.mkdir(parents=True, exist_ok=True)

        data = {
            'questoes_respondidas': self.questoes_respondidas,
            'ultima_atualizacao': datetime.now().isoformat()
        }

        with open(historico_file, 'w') as f:
            json.dump(data, f, indent=2)

    def obter_proxima_questao(self) -> Dict:
        """Retorna uma questão aleatória não respondida ou menos respondida"""
        # Priorizar questões nunca respondidas
        nao_respondidas = [q for q in TODAS_QUESTOES if q['id'] not in self.questoes_respondidas]

        if nao_respondidas:
            # Questões sobre gaps têm prioridade
            gaps = [q for q in nao_respondidas if q.get('gap_critico')]
            if gaps and random.random() < 0.5:  # 50% chance de questão sobre gap
                return random.choice(gaps)
            return random.choice(nao_respondidas)

        # Se todas foram respondidas, pegar qualquer uma
        return random.choice(TODAS_QUESTOES)

# ============================================================================
# FUNÇÕES DO QUIZ
# ============================================================================

def limpar_tela():
    """Limpa a tela do terminal"""
    print("\033[2J\033[H")

def exibir_questao(questao: Dict, numero: int, total: int) -> str:
    """Exibe uma questão formatada e retorna resposta do usuário"""
    print(f"\n{'='*50}")
    print(f"QUESTÃO {numero}/{total} - {questao['categoria'].upper()}")
    if questao.get('gap_critico'):
        print("🔴 GAP CRÍTICO - ATENÇÃO ESPECIAL!")
    print(f"Pontos: {questao['pontos']}")
    print(f"{'='*50}\n")

    print(f"📝 {questao['pergunta']}\n")

    for opcao in questao['opcoes']:
        print(f"   {opcao}")

    print("\n" + "-"*50)
    resposta = input("Sua resposta (A/B/C/D): ").upper()

    return resposta

def exibir_feedback(questao: Dict, correto: bool, tempo: float):
    """Exibe feedback após resposta"""
    if correto:
        print(f"\n✅ CORRETO! (+{questao['pontos']} pontos)")
        if tempo < 10:
            print("⚡ Bônus de velocidade! (+5 pontos)")
    else:
        print(f"\n❌ INCORRETO!")
        print(f"Resposta correta: {questao['resposta']}")

    print(f"\n💡 Explicação: {questao['explicacao']}")
    print(f"📚 Para praticar: {questao['link_exercicio']}")

    input("\nPressione ENTER para continuar...")

# ============================================================================
# MODOS DE JOGO
# ============================================================================

async def modo_completo():
    """Quiz completo com 12 questões"""
    print("\n🎮 MODO COMPLETO - 12 Questões")
    print("="*50)

    # Selecionar questões balanceadas
    questoes = random.sample(QUESTOES_BASICAS, 3)
    questoes += random.sample(QUESTOES_INTERMEDIARIAS, 3)
    questoes += random.sample(QUESTOES_AVANCADAS, 3)
    questoes += random.sample(QUESTOES_EXPERT, 3)
    random.shuffle(questoes)

    game = QuizGame()
    game.tempo_inicio = time.time()

    for i, questao in enumerate(questoes, 1):
        limpar_tela()
        tempo_questao = time.time()

        resposta = exibir_questao(questao, i, len(questoes))
        tempo_resposta = time.time() - tempo_questao

        correto = resposta == questao['resposta']
        game.adicionar_resposta(questao, correto, tempo_resposta)

        exibir_feedback(questao, correto, tempo_resposta)

    game.tempo_total = time.time() - game.tempo_inicio

    # Exibir relatório final
    limpar_tela()
    print(game.gerar_relatorio())

    # Salvar no Neo4j (simulado)
    salvar_resultado_neo4j(game, "completo")

    return game

async def modo_rapido():
    """Quiz rápido com 5 questões essenciais"""
    print("\n⚡ MODO RÁPIDO - 5 Questões Essenciais")
    print("="*50)

    # Questões essenciais
    questoes = [
        random.choice(QUESTOES_BASICAS),
        random.choice(QUESTOES_INTERMEDIARIAS),
        random.choice([q for q in QUESTOES_AVANCADAS if q.get('gap_critico')]),
        random.choice([q for q in QUESTOES_AVANCADAS if q.get('gap_critico')]),
        random.choice(QUESTOES_EXPERT)
    ]

    game = QuizGame()
    game.tempo_inicio = time.time()

    for i, questao in enumerate(questoes, 1):
        limpar_tela()
        tempo_questao = time.time()

        resposta = exibir_questao(questao, i, len(questoes))
        tempo_resposta = time.time() - tempo_questao

        correto = resposta == questao['resposta']
        game.adicionar_resposta(questao, correto, tempo_resposta)

        exibir_feedback(questao, correto, tempo_resposta)

    game.tempo_total = time.time() - game.tempo_inicio

    # Relatório
    limpar_tela()
    print(game.gerar_relatorio())

    salvar_resultado_neo4j(game, "rapido")

    return game

async def modo_gaps():
    """Modo focado apenas nos gaps identificados"""
    print("\n🔴 MODO GAPS - Focado em suas Lacunas")
    print("="*50)

    # Carregar gaps do usuário (simulado)
    gaps_usuario = carregar_gaps_usuario()

    if not gaps_usuario:
        print("Nenhum gap identificado ainda! Execute o modo completo primeiro.")
        return None

    # Filtrar questões dos gaps
    questoes_gap = [q for q in TODAS_QUESTOES if q['categoria'] in gaps_usuario]

    if not questoes_gap:
        questoes_gap = [q for q in TODAS_QUESTOES if q.get('gap_critico')]

    questoes = random.sample(questoes_gap, min(6, len(questoes_gap)))

    game = QuizGame()
    game.tempo_inicio = time.time()

    for i, questao in enumerate(questoes, 1):
        limpar_tela()
        tempo_questao = time.time()

        resposta = exibir_questao(questao, i, len(questoes))
        tempo_resposta = time.time() - tempo_questao

        correto = resposta == questao['resposta']
        game.adicionar_resposta(questao, correto, tempo_resposta)

        exibir_feedback(questao, correto, tempo_resposta)

    game.tempo_total = time.time() - game.tempo_inicio

    # Relatório
    limpar_tela()
    print(game.gerar_relatorio())

    salvar_resultado_neo4j(game, "gaps")

    return game

async def modo_batalha(oponente: str):
    """Modo batalha contra outro jogador"""
    print(f"\n⚔️ MODO BATALHA - Você vs {oponente}")
    print("="*50)

    # Mesmas questões para ambos
    questoes = random.sample(TODAS_QUESTOES, 8)

    print(f"\nPreparando batalha contra {oponente}...")
    print("Mesmas questões, quem acerta mais e mais rápido vence!")
    input("\nPressione ENTER quando estiver pronto...")

    game = QuizGame()
    game.tempo_inicio = time.time()

    for i, questao in enumerate(questoes, 1):
        limpar_tela()
        print(f"⚔️ BATALHA - Questão {i}/{len(questoes)}")
        tempo_questao = time.time()

        resposta = exibir_questao(questao, i, len(questoes))
        tempo_resposta = time.time() - tempo_questao

        correto = resposta == questao['resposta']
        game.adicionar_resposta(questao, correto, tempo_resposta)

        exibir_feedback(questao, correto, tempo_resposta)

    game.tempo_total = time.time() - game.tempo_inicio

    # Simular resultado do oponente
    oponente_score = random.randint(50, 180)
    oponente_tempo = random.uniform(game.tempo_total * 0.8, game.tempo_total * 1.2)

    # Resultado
    limpar_tela()
    print("="*50)
    print("⚔️ RESULTADO DA BATALHA")
    print("="*50)

    print(f"\nVocê:")
    print(f"  Score: {game.score}")
    print(f"  Tempo: {game.tempo_total:.1f}s")

    print(f"\n{oponente}:")
    print(f"  Score: {oponente_score}")
    print(f"  Tempo: {oponente_tempo:.1f}s")

    if game.score > oponente_score:
        print("\n🏆 VOCÊ VENCEU!")
        game.achievements.append("⚔️ Battle Winner")
    elif game.score == oponente_score:
        if game.tempo_total < oponente_tempo:
            print("\n🏆 VOCÊ VENCEU (desempate por tempo)!")
            game.achievements.append("⚔️ Speed Victor")
        else:
            print("\n🤝 EMPATE!")
    else:
        print(f"\n💔 {oponente} venceu desta vez...")

    print("\n" + game.gerar_relatorio())

    salvar_resultado_neo4j(game, f"batalha_vs_{oponente}")

    return game

async def modo_review():
    """Revisar resultados anteriores"""
    print("\n📊 REVIEW - Seus Resultados Anteriores")
    print("="*50)

    # Carregar histórico (simulado)
    historico = carregar_historico_usuario()

    if not historico:
        print("Nenhum quiz realizado ainda!")
        return

    print("\nSeus últimos 5 quizzes:")
    print("-"*50)

    for i, resultado in enumerate(historico[-5:], 1):
        print(f"\n{i}. {resultado['data']}")
        print(f"   Modo: {resultado['modo']}")
        print(f"   Score: {resultado['score']}/{resultado['total']} ({resultado['porcentagem']:.1f}%)")
        print(f"   Tempo: {resultado['tempo']:.1f}s")
        print(f"   Nível: {resultado['nivel']}")

    # Evolução
    if len(historico) >= 2:
        evolucao = historico[-1]['porcentagem'] - historico[-2]['porcentagem']
        if evolucao > 0:
            print(f"\n📈 Evolução: +{evolucao:.1f}% desde o último quiz!")
        elif evolucao < 0:
            print(f"\n📉 Atenção: -{abs(evolucao):.1f}% desde o último quiz")
        else:
            print(f"\n➡️ Mantendo o nível")

    # Gaps persistentes
    todos_gaps = []
    for resultado in historico:
        todos_gaps.extend(resultado.get('gaps', []))

    if todos_gaps:
        gaps_frequentes = {}
        for gap in todos_gaps:
            gaps_frequentes[gap] = gaps_frequentes.get(gap, 0) + 1

        print("\n🔴 Gaps Persistentes:")
        for gap, freq in sorted(gaps_frequentes.items(), key=lambda x: x[1], reverse=True):
            print(f"   • {gap}: apareceu {freq} vezes")
            if gap == "mcp_tools":
                print(f"     → Pratique: python examples/exercicios_praticos_pt_br.py 4")
            elif gap == "hooks":
                print(f"     → Pratique: python examples/exercicios_praticos_pt_br.py 5")

    input("\nPressione ENTER para voltar...")

# ============================================================================
# INTEGRAÇÃO NEO4J (SIMULADA)
# ============================================================================

def salvar_resultado_neo4j(game: QuizGame, modo: str):
    """Salva resultado no Neo4j (simulado)"""
    print("\n💾 Salvando no Neo4j...")

    # Simular salvamento
    resultado = {
        'player': 'Diego Fornalha',
        'modo': modo,
        'score': game.score,
        'total': game.total_possivel,
        'porcentagem': (game.score / game.total_possivel * 100) if game.total_possivel > 0 else 0,
        'tempo': game.tempo_total,
        'nivel': game.calcular_nivel()[0],
        'gaps': list(set(game.gaps_identificados)),
        'timestamp': datetime.now().isoformat(),
        'achievements': list(set(game.achievements))
    }

    # Salvar em arquivo local como backup
    historico_file = Path.home() / '.claude' / 'logs' / 'quiz_historico.json'
    historico_file.parent.mkdir(parents=True, exist_ok=True)

    try:
        if historico_file.exists():
            with open(historico_file, 'r') as f:
                historico = json.load(f)
        else:
            historico = []

        historico.append(resultado)

        with open(historico_file, 'w') as f:
            json.dump(historico, f, indent=2, ensure_ascii=False)

        print("✅ Resultado salvo com sucesso!")
    except Exception as e:
        print(f"⚠️ Erro ao salvar: {e}")

def carregar_gaps_usuario() -> List[str]:
    """Carrega gaps identificados do usuário"""
    historico_file = Path.home() / '.claude' / 'logs' / 'quiz_historico.json'

    if not historico_file.exists():
        return ['mcp_tools', 'hooks']  # Gaps conhecidos do Diego

    try:
        with open(historico_file, 'r') as f:
            historico = json.load(f)

        todos_gaps = []
        for resultado in historico:
            todos_gaps.extend(resultado.get('gaps', []))

        return list(set(todos_gaps))
    except:
        return ['mcp_tools', 'hooks']

def carregar_historico_usuario() -> List[Dict]:
    """Carrega histórico completo do usuário"""
    historico_file = Path.home() / '.claude' / 'logs' / 'quiz_historico.json'

    if not historico_file.exists():
        return []

    try:
        with open(historico_file, 'r') as f:
            historico = json.load(f)

        # Adicionar campo de data formatado
        for resultado in historico:
            if 'timestamp' in resultado:
                dt = datetime.fromisoformat(resultado['timestamp'])
                resultado['data'] = dt.strftime("%d/%m/%Y %H:%M")
            else:
                resultado['data'] = "Data desconhecida"

        return historico
    except:
        return []

# ============================================================================
# MENU PRINCIPAL
# ============================================================================

async def menu_interativo():
    """Menu interativo principal"""
    while True:
        limpar_tela()
        print("="*60)
        print("🎯 QUIZ CLAUDE CODE SDK - TESTE SEUS CONHECIMENTOS")
        print("="*60)
        print("\nDiego Fornalha - Meta: Score 45 → 95 em 12 semanas")
        print("\nEscolha um modo:")
        print("-"*40)
        print("1. 🎮 Modo Completo (12 questões)")
        print("2. ⚡ Modo Rápido (5 questões)")
        print("3. 🔴 Modo Gaps (seus pontos fracos)")
        print("4. ⚔️ Modo Batalha")
        print("5. 📊 Review de Resultados")
        print("6. 🏆 Leaderboard")
        print("0. Sair")
        print("-"*40)

        escolha = input("\nSua escolha (0-6): ")

        if escolha == "1":
            await modo_completo()
        elif escolha == "2":
            await modo_rapido()
        elif escolha == "3":
            await modo_gaps()
        elif escolha == "4":
            oponente = input("Nome do oponente: ") or "Ana Silva"
            await modo_batalha(oponente)
        elif escolha == "5":
            await modo_review()
        elif escolha == "6":
            exibir_leaderboard()
        elif escolha == "0":
            print("\n👋 Até logo! Continue praticando o Claude Code SDK!")
            break
        else:
            print("Opção inválida!")
            input("Pressione ENTER...")

def exibir_leaderboard():
    """Exibe o leaderboard"""
    limpar_tela()
    print("="*50)
    print("🏆 LEADERBOARD - CLAUDE CODE SDK QUIZ")
    print("="*50)

    # Seus resultados históricos
    historico = carregar_historico()
    if not historico:
        print("\nℹ️ Você ainda não tem resultados registrados.")
        print("Complete um quiz para ver seu progresso!")
        input("\nPressione ENTER para voltar...")
        return

    # Ordenar por score
    historico_ordenado = sorted(historico, key=lambda x: x.get('score', 0), reverse=True)

    print("\nSeus Melhores Resultados:")
    print("-"*50)

    for i, resultado in enumerate(historico_ordenado[:5], 1):
        data = resultado.get('timestamp', 'N/A')
        score = resultado.get('score', 0)
        porcentagem = resultado.get('porcentagem', 0)
        print(f"{i}. {data} - {score} pts ({porcentagem:.1f}%)")

    # Suas estatísticas pessoais
    print("\n📊 Suas Estatísticas:")
    print(f"   • Total de quizzes completados: {len(historico)}")
    if historico:
        media = sum(r.get('porcentagem', 0) for r in historico) / len(historico)
        print(f"   • Sua média: {media:.1f}%")
        gaps = [gap for r in historico for gap in r.get('gaps', [])]
        if gaps:
            gap_mais_comum = max(set(gaps), key=gaps.count)
            print(f"   • Seu gap mais comum: {gap_mais_comum}")

    input("\nPressione ENTER para voltar...")

# ============================================================================
# MAIN COM ARGUMENTOS
# ============================================================================

async def main():
    """Função principal com suporte a argumentos de linha de comando"""
    parser = argparse.ArgumentParser(
        description='Quiz Interativo Claude Code SDK',
        epilog='Criado por Diego Fornalha para o Bootcamp Claude Code SDK'
    )

    parser.add_argument('--completo', action='store_true',
                        help='Executar quiz completo (12 questões)')
    parser.add_argument('--rapido', action='store_true',
                        help='Executar quiz rápido (5 questões)')
    parser.add_argument('--gaps', action='store_true',
                        help='Focar apenas nos seus gaps identificados')
    parser.add_argument('--battle', type=str, metavar='OPONENTE',
                        help='Modo batalha contra outro jogador')
    parser.add_argument('--review', action='store_true',
                        help='Ver resultados anteriores')
    parser.add_argument('--leaderboard', action='store_true',
                        help='Ver leaderboard global')

    args = parser.parse_args()

    # Executar modo baseado nos argumentos
    if args.completo:
        await modo_completo()
    elif args.rapido:
        await modo_rapido()
    elif args.gaps:
        await modo_gaps()
    elif args.battle:
        await modo_batalha(args.battle)
    elif args.review:
        await modo_review()
    elif args.leaderboard:
        exibir_leaderboard()
    else:
        # Se nenhum argumento, abrir menu interativo
        await menu_interativo()

if __name__ == "__main__":
    print("\n🚀 Iniciando Quiz Claude Code SDK...")
    print("   Desenvolvido por: Diego Fornalha")
    print("   Objetivo: Dominar 100% do SDK\n")

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Quiz interrompido. Continue praticando!")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        print("Tente novamente ou reporte o problema.")