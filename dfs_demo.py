#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demonstração de DFS com Pokémon
================================

Este programa demonstra como o algoritmo DFS (Depth-First Search) funciona
e por que um jogador humano pode encontrar caminhos melhores!

O objetivo: Chegar ao MEWTWO (boss final) com o máximo de HP possível.
"""

import sys
from typing import List, Tuple, Optional

# ============================================================================
# DADOS DOS POKÉMON
# ============================================================================

POKEMON_DATA = {
    1: {"name": "Bulbasaur", "hp": 300},
    4: {"name": "Charmander", "hp": 300},
    7: {"name": "Squirtle", "hp": 300},
    16: {"name": "Pidgey", "hp": 200},
    19: {"name": "Rattata", "hp": 100},
    20: {"name": "Raticate", "hp": 300},
    25: {"name": "Pikachu", "hp": 300},
    39: {"name": "Jigglypuff", "hp": 400},
    52: {"name": "Meowth", "hp": 200},
    66: {"name": "Machop", "hp": 200},
    74: {"name": "Geodude", "hp": 300},
    92: {"name": "Gastly", "hp": 400},
    95: {"name": "Onix", "hp": 600},
    104: {"name": "Cubone", "hp": 200},
    129: {"name": "Magikarp", "hp": 100},
    133: {"name": "Eevee", "hp": 500},
    143: {"name": "Snorlax", "hp": 800},
    150: {"name": "Mewtwo", "hp": 900},
}

# ============================================================================
# CLASSES DO GRAFO
# ============================================================================

class Vertice:
    """Representa um local no mapa"""
    def __init__(self, id: int, nome: str):
        self.id = id
        self.nome = nome
    
    def __repr__(self):
        return f"Vertice({self.id}: {self.nome})"
    
    def __eq__(self, other):
        return isinstance(other, Vertice) and self.id == other.id
    
    def __hash__(self):
        return hash(self.id)


class Aresta:
    """Representa um caminho entre dois locais, com um Pokémon encontrado"""
    def __init__(self, origem: Vertice, destino: Vertice, pokemon_id: int, custo_hp: int):
        self.origem = origem
        self.destino = destino
        self.pokemon_id = pokemon_id
        self.pokemon_nome = POKEMON_DATA[pokemon_id]["name"]
        self.custo_hp = custo_hp  # HP perdido ao enfrentar este Pokémon
    
    def __repr__(self):
        return f"{self.origem.nome} → {self.destino.nome} ({self.pokemon_nome}, -{self.custo_hp} HP)"


class Grafo:
    """Grafo direcionado representando o mapa do jogo"""
    def __init__(self):
        self.vertices = {}  # id -> Vertice
        self.adjacencias = {}  # Vertice -> [Aresta]
    
    def adicionar_vertice(self, id: int, nome: str) -> Vertice:
        """Adiciona ou retorna um vértice existente"""
        if id not in self.vertices:
            vertice = Vertice(id, nome)
            self.vertices[id] = vertice
            self.adjacencias[vertice] = []
        return self.vertices[id]
    
    def adicionar_aresta(self, origem_id: int, destino_id: int, pokemon_id: int, custo_hp: int):
        """Adiciona uma aresta (caminho) entre dois vértices"""
        origem = self.vertices[origem_id]
        destino = self.vertices[destino_id]
        aresta = Aresta(origem, destino, pokemon_id, custo_hp)
        self.adjacencias[origem].append(aresta)
    
    def obter_arestas(self, vertice: Vertice) -> List[Aresta]:
        """Retorna todas as arestas saindo de um vértice"""
        return self.adjacencias.get(vertice, [])


# ============================================================================
# CONSTRUÇÃO DO GRAFO DO JOGO
# ============================================================================

def criar_grafo() -> Grafo:
    """Cria o grafo do jogo com caminhos para o Mewtwo"""
    g = Grafo()
    
    # Criar vértices (locais)
    g.adicionar_vertice(0, "Início")
    g.adicionar_vertice(1, "Floresta Viridian")
    g.adicionar_vertice(2, "Monte Moon")
    g.adicionar_vertice(3, "Cidade Cerulean")
    g.adicionar_vertice(4, "Torre Pokémon")
    g.adicionar_vertice(5, "Zona Safari")
    g.adicionar_vertice(6, "Ilha Cinnabar")
    g.adicionar_vertice(7, "Caverna Desconhecida")
    g.adicionar_vertice(8, "MEWTWO")
    
    # Caminhos do Início (0)
    g.adicionar_aresta(0, 1, 19, 50)   # Início → Floresta (Rattata, -50 HP)
    g.adicionar_aresta(0, 2, 74, 150)  # Início → Monte Moon (Geodude, -150 HP)
    
    # Caminhos da Floresta Viridian (1)
    g.adicionar_aresta(1, 2, 16, 100)  # Floresta → Monte Moon (Pidgey, -100 HP)
    g.adicionar_aresta(1, 3, 25, 200)  # Floresta → Cerulean (Pikachu, -200 HP)
    
    # Caminhos do Monte Moon (2)
    g.adicionar_aresta(2, 3, 52, 80)   # Monte Moon → Cerulean (Meowth, -80 HP)
    g.adicionar_aresta(2, 4, 95, 400)  # Monte Moon → Torre (Onix, -400 HP) - ARMADILHA!
    
    # Caminhos de Cerulean (3)
    g.adicionar_aresta(3, 4, 39, 250)  # Cerulean → Torre (Jigglypuff, -250 HP)
    g.adicionar_aresta(3, 5, 104, 120) # Cerulean → Safari (Cubone, -120 HP)
    
    # Caminhos da Torre Pokémon (4)
    g.adicionar_aresta(4, 5, 92, 300)  # Torre → Safari (Gastly, -300 HP)
    g.adicionar_aresta(4, 6, 66, 150)  # Torre → Cinnabar (Machop, -150 HP)
    
    # Caminhos da Zona Safari (5)
    g.adicionar_aresta(5, 6, 133, 350) # Safari → Cinnabar (Eevee, -350 HP)
    g.adicionar_aresta(5, 7, 129, 50)  # Safari → Caverna (Magikarp, -50 HP) - ÓTIMO!
    
    # Caminhos de Cinnabar (6)
    g.adicionar_aresta(6, 7, 143, 600) # Cinnabar → Caverna (Snorlax, -600 HP) - ARMADILHA!
    
    # Caminhos da Caverna Desconhecida (7)
    g.adicionar_aresta(7, 8, 150, 700) # Caverna → MEWTWO (Mewtwo, -700 HP)
    
    return g


# ============================================================================
# ALGORITMO DFS
# ============================================================================

def dfs_guloso(grafo: Grafo, inicio_id: int, fim_id: int, hp_inicial: int) -> Tuple[List[Vertice], int, List[str]]:
    """
    DFS Guloso: sempre escolhe o caminho com MENOR custo de HP imediato
    
    Retorna: (caminho, hp_final, log_decisoes)
    """
    inicio = grafo.vertices[inicio_id]
    fim = grafo.vertices[fim_id]
    
    visitados = set()
    pilha = [(inicio, hp_inicial, [inicio], [])]
    melhor_caminho = [inicio]  # Inicializa com pelo menos o início
    melhor_hp = -1
    log = []
    
    while pilha:
        vertice_atual, hp_atual, caminho, decisoes = pilha.pop()
        
        # Se chegou ao destino
        if vertice_atual == fim:
            if hp_atual > melhor_hp:
                melhor_hp = hp_atual
                melhor_caminho = caminho
                log = decisoes
            continue
        
        # Marca como visitado
        if vertice_atual in visitados:
            continue
        visitados.add(vertice_atual)
        
        # Pega todas as arestas possíveis
        arestas = grafo.obter_arestas(vertice_atual)
        
        if not arestas:
            continue
        
        # ESTRATÉGIA GULOSA: Ordena por menor custo de HP (guloso!)
        arestas_ordenadas = sorted(arestas, key=lambda a: a.custo_hp)
        
        # Escolhe o caminho com menor custo
        melhor_aresta = arestas_ordenadas[0]
        
        # Log da decisão
        opcoes_str = " | ".join([f"{a.destino.nome} (-{a.custo_hp} HP)" for a in arestas])
        decisao = f"📍 {vertice_atual.nome}: Opções: [{opcoes_str}] → Escolheu: {melhor_aresta.destino.nome} (-{melhor_aresta.custo_hp} HP)"
        
        novo_hp = hp_atual - melhor_aresta.custo_hp
        novo_caminho = caminho + [melhor_aresta.destino]
        novas_decisoes = decisoes + [decisao]
        
        # Adiciona à pilha apenas o caminho escolhido (DFS guloso)
        if novo_hp > 0 and melhor_aresta.destino not in visitados:
            pilha.append((melhor_aresta.destino, novo_hp, novo_caminho, novas_decisoes))
    
    # Se não encontrou caminho, retorna valores padrão
    if melhor_hp == -1:
        return [inicio], 0, ["DFS não conseguiu encontrar um caminho válido"]
    
    return melhor_caminho, melhor_hp, log


# ============================================================================
# MODO JOGADOR INTERATIVO
# ============================================================================

def modo_jogador(grafo: Grafo, inicio_id: int, fim_id: int, hp_inicial: int) -> Tuple[List[Vertice], int]:
    """Permite o jogador escolher seu próprio caminho"""
    inicio = grafo.vertices[inicio_id]
    fim = grafo.vertices[fim_id]
    
    vertice_atual = inicio
    hp_atual = hp_inicial
    caminho = [inicio]
    
    print("\n" + "="*70)
    print("🎮 MODO JOGADOR - Escolha seu caminho para o Mewtwo!")
    print("="*70)
    
    while vertice_atual != fim:
        print(f"\n📍 Local atual: {vertice_atual.nome}")
        print(f"❤️  HP atual: {hp_atual}")
        
        arestas = grafo.obter_arestas(vertice_atual)
        
        if not arestas:
            print("\n❌ Sem saída! Você ficou preso!")
            return caminho, 0
        
        print("\n🛤️  Caminhos disponíveis:")
        for i, aresta in enumerate(arestas, 1):
            print(f"  {i}. {aresta.destino.nome} - Enfrentar {aresta.pokemon_nome} (Custo: -{aresta.custo_hp} HP)")
        
        # Escolha do jogador
        while True:
            try:
                escolha = input(f"\nEscolha um caminho (1-{len(arestas)}): ").strip()
                idx = int(escolha) - 1
                if 0 <= idx < len(arestas):
                    break
                print("❌ Escolha inválida!")
            except (ValueError, KeyboardInterrupt):
                print("\n\n👋 Jogo cancelado!")
                sys.exit(0)
        
        aresta_escolhida = arestas[idx]
        hp_atual -= aresta_escolhida.custo_hp
        
        print(f"\n⚔️  Você enfrentou {aresta_escolhida.pokemon_nome}!")
        print(f"💔 Perdeu {aresta_escolhida.custo_hp} HP")
        
        if hp_atual <= 0:
            print(f"\n💀 GAME OVER! Você desmaiou em {aresta_escolhida.destino.nome}!")
            return caminho, 0
        
        vertice_atual = aresta_escolhida.destino
        caminho.append(vertice_atual)
    
    print(f"\n🎉 Você chegou ao Mewtwo com {hp_atual} HP!")
    return caminho, hp_atual


# ============================================================================
# VISUALIZAÇÃO
# ============================================================================

def mostrar_grafo(grafo: Grafo):
    """Mostra a estrutura do grafo"""
    print("\n" + "="*70)
    print("🗺️  MAPA DO JOGO")
    print("="*70)
    
    for vertice in sorted(grafo.vertices.values(), key=lambda v: v.id):
        arestas = grafo.obter_arestas(vertice)
        if arestas:
            print(f"\n📍 {vertice.nome}:")
            for aresta in arestas:
                print(f"   → {aresta.destino.nome}: {aresta.pokemon_nome} (-{aresta.custo_hp} HP)")


def comparar_resultados(caminho_dfs: List[Vertice], hp_dfs: int, 
                       caminho_jogador: List[Vertice], hp_jogador: int):
    """Compara os resultados do DFS vs Jogador"""
    print("\n" + "="*70)
    print("📊 COMPARAÇÃO DE RESULTADOS")
    print("="*70)
    
    print("\n🤖 CAMINHO DO DFS (Algoritmo Guloso):")
    print("   " + " → ".join([v.nome for v in caminho_dfs]))
    print(f"   HP Final: {hp_dfs}")
    
    print("\n👤 SEU CAMINHO:")
    print("   " + " → ".join([v.nome for v in caminho_jogador]))
    print(f"   HP Final: {hp_jogador}")
    
    print("\n" + "="*70)
    if hp_jogador > hp_dfs:
        diferenca = hp_jogador - hp_dfs
        print(f"🏆 VOCÊ VENCEU! Você ficou com {diferenca} HP a mais que o DFS!")
        print("\n💡 Por que você conseguiu vencer?")
        print("   • O DFS é GULOSO: escolhe sempre o menor custo imediato")
        print("   • O DFS não vê o quadro completo do grafo")
        print("   • Você pode PLANEJAR e evitar armadilhas futuras")
        print("   • Você considera o custo TOTAL do caminho, não só o próximo passo")
    elif hp_jogador == hp_dfs:
        print("🤝 EMPATE! Você encontrou o mesmo caminho que o DFS!")
    else:
        print("😅 O DFS venceu desta vez! Tente novamente e planeje melhor!")
    print("="*70)


def explicar_dfs():
    """Explica como o DFS funciona e suas limitações"""
    print("\n" + "="*70)
    print("📚 ENTENDENDO O DFS (Depth-First Search)")
    print("="*70)
    
    print("""
O DFS (Busca em Profundidade) é um algoritmo que explora grafos:

1. 🔍 COMO FUNCIONA:
   • Começa em um vértice inicial
   • Explora o mais fundo possível antes de voltar
   • Usa uma PILHA (stack) para controlar a exploração

2. ⚡ VERSÃO GULOSA (usada aqui):
   • Sempre escolhe o caminho com MENOR custo imediato
   • Não considera o custo total do caminho
   • Pode cair em "armadilhas" de curto prazo

3. ❌ LIMITAÇÕES:
   • NÃO garante o caminho ótimo
   • Pode escolher um caminho barato agora que leva a custos altos depois
   • Não "vê" o grafo completo antes de decidir

4. ✅ POR QUE VOCÊ PODE VENCER:
   • Você pode VER todo o mapa
   • Você pode PLANEJAR com antecedência
   • Você pode EVITAR armadilhas (ex: Snorlax com -600 HP!)
   • Você considera o custo TOTAL, não só o próximo passo

EXEMPLO:
   DFS vê: "Hmm, -50 HP agora é melhor que -150 HP"
   Você vê: "Se eu pegar -150 HP agora, evito -600 HP depois!"
""")
    print("="*70)


# ============================================================================
# MAIN
# ============================================================================

def main():
    print("\n" + "="*70)
    print("🎮 POKÉMON GRAPHS - DEMONSTRAÇÃO DE DFS")
    print("="*70)
    print("\nObjetivo: Chegar ao MEWTWO com o máximo de HP possível!")
    print("HP Inicial: 1000")
    
    # Criar o grafo
    grafo = criar_grafo()
    
    # Mostrar o mapa
    mostrar_grafo(grafo)
    
    # Explicar DFS
    explicar_dfs()
    
    # Executar DFS
    print("\n" + "="*70)
    print("🤖 EXECUTANDO DFS GULOSO...")
    print("="*70)
    
    caminho_dfs, hp_dfs, log_dfs = dfs_guloso(grafo, 0, 8, 1000)
    
    print("\n📋 Decisões do DFS:")
    for decisao in log_dfs:
        print(f"   {decisao}")
    
    print(f"\n✅ DFS completou!")
    print(f"   Caminho: {' → '.join([v.nome for v in caminho_dfs])}")
    print(f"   HP Final: {hp_dfs}")
    
    # Modo jogador
    print("\n" + "="*70)
    print("Agora é sua vez! Você consegue fazer melhor que o DFS?")
    print("="*70)
    
    input("\nPressione ENTER para começar...")
    
    caminho_jogador, hp_jogador = modo_jogador(grafo, 0, 8, 1000)
    
    # Comparar resultados
    if hp_jogador > 0:
        comparar_resultados(caminho_dfs, hp_dfs, caminho_jogador, hp_jogador)
    
    print("\n💡 DICA: O caminho ótimo é:")
    print("   Início → Monte Moon → Cerulean → Safari → Caverna → MEWTWO")
    print("   Custo total: -150 -80 -120 -50 -700 = -1100 HP")
    print("   HP final: 1000 - 1100 = -100... Ops! Você precisa de mais HP inicial!")
    print("\n   OU: Início → Floresta → Monte Moon → Cerulean → Safari → Caverna → MEWTWO")
    print("   Custo total: -50 -100 -80 -120 -50 -700 = -1100 HP")
    print("   HP final: 1000 - 1100 = -100... Também não dá!")
    print("\n   MELHOR: Início → Floresta → Cerulean → Safari → Caverna → MEWTWO")
    print("   Custo total: -50 -200 -120 -50 -700 = -1120 HP")
    print("   HP final: 1000 - 1120 = -120... Ainda não!")
    print("\n   ÓTIMO: Início → Floresta → Monte Moon → Cerulean → Safari → Caverna → MEWTWO")
    print("   Mas evitando a Torre Pokémon (armadilha do Onix -400 HP)")
    
    print("\n👋 Obrigado por jogar!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!")
        sys.exit(0)
