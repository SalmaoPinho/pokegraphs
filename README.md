# 🎮 Pokémon Graphs

Um jogo de Pokémon educacional que demonstra conceitos de **Teoria dos Grafos** através de batalhas e exploração. O projeto utiliza estruturas de dados de grafos para representar tanto o mapa do jogo quanto o sistema de vantagens de tipos Pokémon.

## 📚 Conceitos de Grafos

### O que são Grafos?

Um **grafo** é uma estrutura de dados composta por:
- **Vértices (Nós)**: Pontos que representam entidades
- **Arestas**: Conexões entre os vértices
- **Peso**: Valor associado a uma aresta (opcional)

### Grafos Direcionados (Dígrafos)

Este projeto usa **dígrafos** (grafos direcionados), onde as arestas têm uma direção específica. Por exemplo:
- `A → B` não implica necessariamente que `B → A`

## 🎯 Como Grafos são Usados no Jogo

### 1. Grafo de Localização (`layout`)

Representa o mapa do mundo Pokémon:

```
Vértices: Localizações (Route 1, Viridian Forest, etc.)
Arestas: Caminhos entre localizações
Peso: Pokémon encontrado no caminho
```

**Exemplo**:
```python
layout.add_path(0, 1, 20)  # Route 1 → Viridian Forest (encontra Rattata #20)
```

### 2. Grafo de Tipos (`types`)

Representa vantagens de tipos Pokémon:

```
Vértices: Tipos (Fire, Water, Grass, etc.)
Arestas: Vantagem de tipo
```

**Exemplo**:
```python
types.add_path(1, 0)  # Water → Fire (Water é efetivo contra Fire)
```

### 3. Algoritmo DFS (Depth-First Search)

O jogo implementa **busca em profundidade** para encontrar caminhos:

```python
def dfs(self, pokeid, start_node_id: int) -> tuple[list[Vertice], int]:
    # Explora o grafo em profundidade
    # Escolhe caminhos baseado em HP ganho imediato
    # Retorna: (caminho percorrido, HP total)
```

**Limitações do DFS**:
- ❌ Escolhe caminhos **gulosos** (melhor opção imediata)
- ❌ Não considera o caminho **globalmente ótimo**
- ❌ Pode ficar preso em caminhos subótimos
- ✅ O jogador pode planejar melhor e encontrar caminhos superiores!

## 🎮 Mecânicas do Jogo

### Sistema de Batalha

1. **Cálculo de Dano**:
   ```python
   dano_base = HP_atacante / 4
   
   # Com vantagem de tipo
   dano = dano_base * 2
   
   # Com desvantagem de tipo
   dano = dano_base / 2
   ```

2. **Vantagens de Tipo**:
   - Fire → Grass, Ice, Bug, Steel
   - Water → Fire, Ground, Rock
   - Electric → Water, Flying
   - E muito mais!

### Progressão

```
Escolha Starter → Route 1 → Viridian Forest → ... → Indigo Plateau → Mewtwo
```

Cada caminho tem Pokémon selvagens que você deve derrotar, consumindo HP. O objetivo é chegar ao **Mewtwo** (boss final) com o máximo de HP possível!

## 🏗️ Estrutura do Código

### Classes Principais

#### `Pokemon`
```python
class Pokemon:
    def __init__(self, pokeid):
        self.name = pokemons[pokeid]['name']
        self.type = pokemons[pokeid]['type']
        self.hp = [100 * multiplier, 100 * multiplier]
```

#### `Vertice`
```python
class Vertice:
    def __init__(self, id: int, nome: str):
        self.id = id
        self.nome = nome
```

#### `Aresta`
```python
class Aresta:
    def __init__(self, origem: Vertice, destino: Vertice, peso=0):
        self.origem = origem
        self.destino = destino
        self.peso = peso  # Pode ser um Pokemon!
```

#### `Digrafo`
```python
class Digrafo:
    def __init__(self):
        self.vertices_map = {}  # id -> Vertice
        self.adj_list = {}      # Vertice -> [Vertice adjacentes]
        self.arestas = []       # Lista de todas as arestas
```

### Métodos Importantes

- `add_path(inicio, destino, pokemon_id)`: Adiciona caminho no grafo
- `getpath(vertice)`: Retorna todas as arestas saindo de um vértice
- `verticesadja(vertice)`: Retorna vértices adjacentes
- `dfs(pokeid, start)`: Executa busca em profundidade

## 🚀 Instalação

### Requisitos

- Python 3.7+
- Pygame

### Instalação

```bash
# Clone o repositório
git clone <repository-url>
cd pokegraphs

# Instale as dependências
pip install pygame

# Execute o jogo
python Game.py
```

## 🎯 Como Jogar

1. **Início**: Pressione UP na tela inicial
2. **Escolha seu Starter**: Bulbasaur, Charmander ou Squirtle
3. **Navegação**: Use as setas para escolher caminhos
4. **Batalhas**: Batalhas são automáticas baseadas em tipos
5. **Objetivo**: Chegue ao Mewtwo com o máximo de HP!

## 📊 Dados do Jogo

- **151 Pokémon** da primeira geração
- **17 Tipos** diferentes
- **18 Localizações** para explorar
- **Múltiplos caminhos** para cada localização

## 🎓 Conceitos Aprendidos

Este projeto demonstra:

1. **Estruturas de Dados**:
   - Grafos direcionados
   - Listas de adjacência
   - Mapeamento de vértices

2. **Algoritmos**:
   - DFS (Depth-First Search)
   - Cálculo de caminhos
   - Algoritmos gulosos vs. ótimos

3. **Programação Orientada a Objetos**:
   - Classes e herança
   - Encapsulamento
   - Métodos e atributos

4. **Game Development**:
   - Pygame
   - Sprites e animações
   - Sistema de eventos

## 🎮 Demo DFS

Execute `dfs_demo.py` para uma demonstração interativa de como o DFS funciona e por que você pode superá-lo!

```bash
python dfs_demo.py
```

## 📝 Licença

Projeto educacional - Nintendo, por favor não me processe! 🙏

## 🤝 Contribuindo

Este é um projeto educacional. Sinta-se livre para usar como referência para aprender sobre grafos e estruturas de dados!

---

**Desenvolvido com 💙 para ensinar Teoria dos Grafos de forma divertida!**
