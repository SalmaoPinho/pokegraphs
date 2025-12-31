import pygame
import sys
import math
import os
level_data ={#Lista de nome de niveis
    -1: {"name": "Choose your starter", "backdrop": 29, "battleground": 29},
    0: {"name": "Route 1", "backdrop": 0, "battleground": 0},
    1: {"name": "Viridian Forest", "backdrop": 18, "battleground": 0},
    2: {"name": "Mt. Moon", "backdrop": 25, "battleground": 12},
    3: {"name": "Viridian City", "backdrop": 6, "battleground": 6},
    4: {"name": "Pewter City", "backdrop": 7, "battleground": 6},
    5: {"name": "Cerulean City", "backdrop": 26, "battleground": 3},
    6: {"name": "Route 3", "backdrop": 6, "battleground": 1},
    7: {"name": "Route 25", "backdrop": 27, "battleground": 28},
    8: {"name": "Power Plant", "backdrop": 22, "battleground": 29},
    9: {"name": "Lavender Town", "backdrop": 19, "battleground": 8},
    10: {"name": "Celadon City", "backdrop": 28, "battleground": 1},
    11: {"name": "Silph Co.", "backdrop": 21, "battleground": 28},
    12: {"name": "Safari Zone", "backdrop": 20, "battleground": 1},
    13: {"name": "Seafoam Islands", "backdrop": 33, "battleground": 9},
    14: {"name": "Cinnabar Island", "backdrop": 23, "battleground": 13},
    15: {"name": "Victory Road", "backdrop": 24, "battleground": 23},
    16: {"name": "Indigo Plateau", "backdrop": 16, "battleground": 1},
    17: {"name": "Final Boss", "backdrop": 30, "battleground": 28},
}
pokemons = [#Lista de 151 pokemons
    {"name": "MissingNo.", "type": 9, "multiplier": 1},
    {"name": "Bulbasaur", "type": 3, "multiplier": 3},
    {"name": "Ivysaur", "type": 3, "multiplier": 4},
    {"name": "Venusaur", "type": 3, "multiplier": 7},
    {"name": "Charmander", "type": 0, "multiplier": 3},
    {"name": "Charmeleon", "type": 0, "multiplier": 4},
    {"name": "Charizard", "type": 0, "multiplier": 7},
    {"name": "Squirtle", "type": 1, "multiplier": 3},
    {"name": "Wartortle", "type": 1, "multiplier": 4},
    {"name": "Blastoise", "type": 1, "multiplier": 7},
    {"name": "Caterpie", "type": 5, "multiplier": 1},
    {"name": "Metapod", "type": 5, "multiplier": 1},
    {"name": "Butterfree", "type": 5, "multiplier": 3},
    {"name": "Weedle", "type": 5, "multiplier": 1},
    {"name": "Kakuna", "type": 5, "multiplier": 1},
    {"name": "Beedrill", "type": 5, "multiplier": 3},
    {"name": "Pidgey", "type": 9, "multiplier": 2},
    {"name": "Pidgeotto", "type": 9, "multiplier": 3},
    {"name": "Pidgeot", "type": 9, "multiplier": 5},
    {"name": "Rattata", "type": 9, "multiplier": 1},
    {"name": "Raticate", "type": 9, "multiplier": 3},
    {"name": "Spearow", "type": 9, "multiplier": 2},
    {"name": "Fearow", "type": 9, "multiplier": 4},
    {"name": "Ekans", "type": 16, "multiplier": 2},
    {"name": "Arbok", "type": 16, "multiplier": 4},
    {"name": "Pikachu", "type": 4, "multiplier": 3},
    {"name": "Raichu", "type": 4, "multiplier": 5},
    {"name": "Sandshrew", "type": 7, "multiplier": 2},
    {"name": "Sandslash", "type": 7, "multiplier": 4},
    {"name": "Nidoran♀", "type": 16, "multiplier": 2},
    {"name": "Nidorina", "type": 16, "multiplier": 3},
    {"name": "Nidoqueen", "type": 16, "multiplier": 6},
    {"name": "Nidoran♂", "type": 16, "multiplier": 2},
    {"name": "Nidorino", "type": 16, "multiplier": 3},
    {"name": "Nidoking", "type": 16, "multiplier": 6},
    {"name": "Clefairy", "type": 9, "multiplier": 2},
    {"name": "Clefable", "type": 9, "multiplier": 5},
    {"name": "Vulpix", "type": 0, "multiplier": 2},
    {"name": "Ninetales", "type": 0, "multiplier": 5},
    {"name": "Jigglypuff", "type": 9, "multiplier": 2},
    {"name": "Wigglytuff", "type": 9, "multiplier": 5},
    {"name": "Zubat", "type": 16, "multiplier": 1},
    {"name": "Golbat", "type": 16, "multiplier": 4},
    {"name": "Oddish", "type": 3, "multiplier": 2},
    {"name": "Gloom", "type": 3, "multiplier": 3},
    {"name": "Vileplume", "type": 3, "multiplier": 5},
    {"name": "Paras", "type": 5, "multiplier": 2},
    {"name": "Parasect", "type": 5, "multiplier": 4},
    {"name": "Venonat", "type": 5, "multiplier": 2},
    {"name": "Venomoth", "type": 5, "multiplier": 4},
    {"name": "Diglett", "type": 7, "multiplier": 3},
    {"name": "Dugtrio", "type": 7, "multiplier": 5},
    {"name": "Meowth", "type": 9, "multiplier": 2},
    {"name": "Persian", "type": 9, "multiplier": 4},
    {"name": "Psyduck", "type": 1, "multiplier": 2},
    {"name": "Golduck", "type": 1, "multiplier": 5},
    {"name": "Mankey", "type": 8, "multiplier": 2},
    {"name": "Primeape", "type": 8, "multiplier": 4},
    {"name": "Growlithe", "type": 0, "multiplier": 2},
    {"name": "Arcanine", "type": 0, "multiplier": 6},
    {"name": "Poliwag", "type": 1, "multiplier": 2},
    {"name": "Poliwhirl", "type": 1, "multiplier": 3},
    {"name": "Poliwrath", "type": 1, "multiplier": 5},
    {"name": "Abra", "type": 11, "multiplier": 1},
    {"name": "Kadabra", "type": 11, "multiplier": 3},
    {"name": "Alakazam", "type": 11, "multiplier": 6},
    {"name": "Machop", "type": 8, "multiplier": 2},
    {"name": "Machoke", "type": 8, "multiplier": 3},
    {"name": "Machamp", "type": 8, "multiplier": 6},
    {"name": "Bellsprout", "type": 3, "multiplier": 2},
    {"name": "Weepinbell", "type": 3, "multiplier": 3},
    {"name": "Victreebel", "type": 3, "multiplier": 5},
    {"name": "Tentacool", "type": 1, "multiplier": 2},
    {"name": "Tentacruel", "type": 1, "multiplier": 5},
    {"name": "Geodude", "type": 6, "multiplier": 2},
    {"name": "Graveler", "type": 6, "multiplier": 3},
    {"name": "Golem", "type": 6, "multiplier": 6},
    {"name": "Ponyta", "type": 0, "multiplier": 3},
    {"name": "Rapidash", "type": 0, "multiplier": 5},
    {"name": "Slowpoke", "type": 1, "multiplier": 3},
    {"name": "Slowbro", "type": 1, "multiplier": 5},
    {"name": "Magnemite", "type": 4, "multiplier": 2},
    {"name": "Magneton", "type": 4, "multiplier": 4},
    {"name": "Farfetch'd", "type": 9, "multiplier": 3},
    {"name": "Doduo", "type": 9, "multiplier": 2},
    {"name": "Dodrio", "type": 9, "multiplier": 4},
    {"name": "Seel", "type": 1, "multiplier": 2},
    {"name": "Dewgong", "type": 1, "multiplier": 5},
    {"name": "Grimer", "type": 16, "multiplier": 3},
    {"name": "Muk", "type": 16, "multiplier": 5},
    {"name": "Shellder", "type": 1, "multiplier": 2},
    {"name": "Cloyster", "type": 1, "multiplier": 5},
    {"name": "Gastly", "type": 13, "multiplier": 2},
    {"name": "Haunter", "type": 13, "multiplier": 4},
    {"name": "Gengar", "type": 13, "multiplier": 7},
    {"name": "Onix", "type": 6, "multiplier": 4},
    {"name": "Drowzee", "type": 11, "multiplier": 2},
    {"name": "Hypno", "type": 11, "multiplier": 5},
    {"name": "Krabby", "type": 1, "multiplier": 2},
    {"name": "Kingler", "type": 1, "multiplier": 5},
    {"name": "Voltorb", "type": 4, "multiplier": 2},
    {"name": "Electrode", "type": 4, "multiplier": 4},
    {"name": "Exeggcute", "type": 3, "multiplier": 3},
    {"name": "Exeggutor", "type": 3, "multiplier": 6},
    {"name": "Cubone", "type": 7, "multiplier": 2},
    {"name": "Marowak", "type": 7, "multiplier": 4},
    {"name": "Hitmonlee", "type": 8, "multiplier": 5},
    {"name": "Hitmonchan", "type": 8, "multiplier": 5},
    {"name": "Lickitung", "type": 9, "multiplier": 4},
    {"name": "Koffing", "type": 16, "multiplier": 2},
    {"name": "Weezing", "type": 16, "multiplier": 4},
    {"name": "Rhyhorn", "type": 7, "multiplier": 4},
    {"name": "Rhydon", "type": 7, "multiplier": 6},
    {"name": "Chansey", "type": 9, "multiplier": 6},
    {"name": "Tangela", "type": 3, "multiplier": 3},
    {"name": "Kangaskhan", "type": 9, "multiplier": 6},
    {"name": "Horsea", "type": 1, "multiplier": 1},
    {"name": "Seadra", "type": 1, "multiplier": 3},
    {"name": "Goldeen", "type": 1, "multiplier": 1},
    {"name": "Seaking", "type": 1, "multiplier": 3},
    {"name": "Staryu", "type": 1, "multiplier": 2},
    {"name": "Starmie", "type": 1, "multiplier": 5},
    {"name": "Mr. Mime", "type": 11, "multiplier": 4},
    {"name": "Scyther", "type": 5, "multiplier": 6},
    {"name": "Jynx", "type": 2, "multiplier": 5},
    {"name": "Electabuzz", "type": 4, "multiplier": 5},
    {"name": "Magmar", "type": 0, "multiplier": 5},
    {"name": "Pinsir", "type": 5, "multiplier": 6},
    {"name": "Tauros", "type": 9, "multiplier": 6},
    {"name": "Magikarp", "type": 1, "multiplier": 1},
    {"name": "Gyarados", "type": 1, "multiplier": 7},
    {"name": "Lapras", "type": 1, "multiplier": 7},
    {"name": "Ditto", "type": 9, "multiplier": 3},
    {"name": "Eevee", "type": 9, "multiplier": 2},
    {"name": "Vaporeon", "type": 1, "multiplier": 6},
    {"name": "Jolteon", "type": 4, "multiplier": 6},
    {"name": "Flareon", "type": 0, "multiplier": 6},
    {"name": "Porygon", "type": 9, "multiplier": 4},
    {"name": "Omanyte", "type": 6, "multiplier": 3},
    {"name": "Omastar", "type": 6, "multiplier": 5},
    {"name": "Kabuto", "type": 6, "multiplier": 3},
    {"name": "Kabutops", "type": 6, "multiplier": 5},
    {"name": "Aerodactyl", "type": 6, "multiplier": 7},
    {"name": "Snorlax", "type": 9, "multiplier": 8},
    {"name": "Articuno", "type": 2, "multiplier": 8},
    {"name": "Zapdos", "type": 4, "multiplier": 8},
    {"name": "Moltres", "type": 0, "multiplier": 8},
    {"name": "Dratini", "type": 15, "multiplier": 4},
    {"name": "Dragonair", "type": 15, "multiplier": 6},
    {"name": "Dragonite", "type": 15, "multiplier": 9},
    {"name": "Mewtwo", "type": 11, "multiplier": 9},
    {"name": "Mew", "type": 11, "multiplier": 9}
]
typesdata = [#Tipos de pokemons e suas cores
    {
        "name": "Fire",
        "rgb": [255, 153, 153]
    },
    {
        "name": "Water",
        "rgb": [153, 153, 255]
    },
    {
        "name": "Ice",
        "rgb": [204, 230, 240]
    },
    {
        "name": "Grass",
        "rgb": [153, 204, 153]
    },
    {
        "name": "Electric",
        "rgb": [255, 255, 153]
    },
    {
        "name": "Bug",
        "rgb": [204, 255, 204]
    },
    {
        "name": "Rock",
        "rgb": [204, 204, 204]
    },
    {
        "name": "Ground",
        "rgb": [190, 140, 110]
    },
    {
        "name": "Fighting",
        "rgb": [190, 153, 153] 
    },
    {
        "name": "Normal",
        "rgb": [220, 200, 170]
    },
    {
        "name": "Steel",
        "rgb": [224, 224, 224]
    },
    {
        "name": "Psychic",
        "rgb": [255, 180, 220]
    },
    {
        "name": "Dark",
        "rgb": [120, 120, 120]
    },
    {
        "name": "Ghost",
        "rgb": [160, 120, 200]
    },
    {
        "name": "Flying",
        "rgb": [180, 220, 240]
    },
    {
        "name": "Dragon",
        "rgb": [150, 140, 200]
    },
    {
        "name": "Poison",
        "rgb": [200, 153, 200]
    }
]
sizes = {#Tamanho de elementos
    "Back": (256,152),
    "Ground": (220,30),
    "EGround": (126,32),
    "TBox":(252,46),
    "HPbar": (128,46),
    "EHPbar": (122,36),
    "Button": (126,45),
    "Drop": (256,192),
    "Trainer": (148,148),
}
class Pokemon:
    next_id = 0
    def __init__(self, pokeid):
        Pokemon.next_id += 1
        self.id = Pokemon.next_id
        self.pokeid =pokeid
        self.type = pokemons[pokeid]['type']
        self.name = pokemons[pokeid]['name']
        self.hp=[100*pokemons[pokeid]['multiplier'],100*pokemons[pokeid]['multiplier']]
        self.face=0
        self.evol=1
        self.shiny=0
        self.pos=0
        self.frame=0
        self.anim=None
        self.anim_start_time=0
        self.last_switch=0.0
        self.fainted=False
    def offset_id(self):
        #Calcula considerando sprites duplicados de pokemons de generos
        adjusted_id = self.pokeid
        for gendered_id in GENDERED_POKEMON:
            if gendered_id < self.pokeid:
                adjusted_id += 1
        return adjusted_id
    def get_sprite_rect(self):#Retorna dimensoes do sprite do pokemon
        adjusted_id = self.offset_id()
        column = (adjusted_id - 1) % 10
        x = 1 + (324 * column) + (self.frame * (SPRITE_WIDTH + 1)) + (self.face * 162)
        y = 34 + (195 * ((adjusted_id - 1) // 10)) +81*self.shiny
        return (x, y, SPRITE_WIDTH, SPRITE_HEIGHT)
    def update_animation(self):
        self.frame = 1 - self.frame
        self.last_switch = pygame.time.get_ticks()
        return self.frame
    def animate(self,text):#Anima pokemon
        self.anim =text
        self.anim_start_time = pygame.time.get_ticks()
        if text=="attack":#Se esta atacando
            sound = pygame.mixer.Sound(f"sounds/{typesdata[self.type]['name']}.mp3")
            sound.set_volume(0.25)
            sound.play()
    def damage(self, amount):#Aplica dano
        if self.fainted:#Se ja foi nocauteado
            return
        self.hp[0] -= amount
        if len(self.hp) > 0:
            self.hp[0] = self.hp[0]
        if self.hp[0] <= 0:
            self.hp[0] = 0
            if len(self.hp) > 0:
                self.hp[0] = 0
            self.faint()
        return self.hp[0]
    def faint(self):#Marca pokemon como nocauteado
        self.fainted = True
        self.animate("knockout")           
    def evolve(self):#Evolui pokemon
        self.pokeid+=1
        self.evol+=1
        self.hp=[self.hp[1],self.hp[1]]
        self.name = pokemons[self.pokeid]['name']
class Vertice:
    def __init__(self, id: int, nome: str):
        self.id = id
        self.nome = nome
class Aresta:
    def __init__(self, origem: Vertice, destino: Vertice, peso=0):
        self.origem = origem
        self.destino = destino
        self.peso = peso
        if peso>0:#Se peso e maior que 0,é o id de um pokemon
            self.peso = Pokemon(peso)
class Digrafo:
    def __init__(self):
        self.vertices_map = {}
        self.adj_list = {}
        self.arestas = []
    def getvertice(self, id: int, type=0):
        if id in self.vertices_map:
            return self.vertices_map[id]
        name = typesdata[id]["name"] if not type else level_data[id]["name"]
        vertice = Vertice(id, name)
        self.vertices_map[id] = vertice
        self.adj_list[vertice] = []#inicializa a lista de adjacência para o novo vértice
        return vertice
    def add_path(self, inicio_id: int, destino_id: int, pokemon_id=0):
        vertice_origem = self.getvertice(inicio_id, pokemon_id)
        vertice_destino = self.getvertice(destino_id, pokemon_id)
        #Cria a aresta, associando o Pokémon se houver um pokemon_id_na_aresta válido.
        aresta = Aresta(vertice_origem, vertice_destino, pokemon_id)
        self.arestas.append(aresta)
        self.adj_list[vertice_origem].append(vertice_destino) 
        return aresta
    def getpath(self, input) -> list[Aresta]:
        #Retorna uma lista de todas as arestas que têm input como origem.
        target_vertice = None
        if isinstance(input, int):
            target_vertice = self.vertices_map.get(input)
            if not target_vertice:
                return []
        elif isinstance(input, Vertice):
            target_vertice = input
        else:
            return []
        #Itera sobre a lista completa de arestas para encontrar as que partem do target_vertice
        arestasB = []
        for aresta in self.arestas:
            if aresta.origem == target_vertice:
                arestasB.append(aresta)
        return arestasB
    
    def verticesadja(self, vertice: Vertice) -> list[Vertice]:
        return self.adj_list.get(vertice, [])#Retona vertices adjacentes a vertice dada
    
    def arestasEntre(self, origem: Vertice, destino: Vertice) -> Aresta:
        for aresta in self.arestas:#Para cada aresta
            if aresta.origem == origem and aresta.destino == destino:
                return aresta#Retorna aresta que conecta destino com origem
        return None
    def dfs(self,pokeid, start_node_id: int) -> tuple[list[Vertice], int]:
            #Realiza uma busca em profundidade (DFS) sempre escolhendo o caminho com o Pokémon de maior HP, retornando o caminho com maior acumulado de HP.
            player=Pokemon(pokeid)
            if start_node_id not in self.vertices_map:
                print(f"Nó inicial com ID {start_node_id} não encontrado no grafo.")
                return [], 0
            visited = set()
            stack = []
            path = []
            total_hp = player.hp[0]
            start_vertice = self.vertices_map[start_node_id]
            stack.append((start_vertice, iter(self.verticesadja(start_vertice))))
            visited.add(start_vertice)
            path.append(start_vertice)
            while stack:
                current_vertice, neighbors = stack[-1]
                try:
                    #Pega o próximo vizinho não visitado com maior HP
                    next_vertice = None
                    max_hp = -1
                    best_edge = None
                    for neighbor in neighbors:
                        edge = self.arestasEntre(current_vertice, neighbor)
                        if edge and edge.peso and neighbor not in visited:
                            enemy=edge.peso
                            #calcula os danos
                            dmg=calcdmg(player,enemy)
                            dmgtk=calcdmg(enemy,player)
                            turnE=math.ceil(player.hp[0])/dmgtk#Turnos pro inimigo ganhar
                            turnP=math.ceil(enemy.hp[0]/dmg)#Turnos pro jogador ganhar
                            gains=player.hp[0]-dmgtk*(turnE-1)#-1 turno inimigo por o jogador começar
                            if gains > max_hp:
                                max_hp = gains
                                next_vertice = neighbor
                                best_edge = edge
                    if next_vertice:
                        total_hp += max_hp
                        print(f"DFS: De {current_vertice.nome} para {next_vertice.nome} "
                            f"(Pokémon: {best_edge.peso.name}, HP: {max_hp}) | "
                            f"HP Total: {total_hp}")
                        visited.add(next_vertice)
                        path.append(next_vertice)
                        stack.append((next_vertice, iter(self.verticesadja(next_vertice))))
                    else:
                        stack.pop() #Voltar
                except StopIteration:
                    stack.pop()#Voltar quando não há mais vizinhos
            return path, total_hp
layout = Digrafo()
#Segue o formato (id do vertice inicial, id do vertice destino, id do pokemon que sera o peso da aresta)

# Starters from Route 1 (0)
layout.add_path(-1, 0, 1)  #Bulbasaur
layout.add_path(-1, 0, 4)  #Charmander
layout.add_path(-1, 0, 7)  #Squirtle
# Paths from Route 1 (0)
layout.add_path(0, 1, 20)  # Route 1 (0) -> Viridian Forest (1)
layout.add_path(0, 3, 16)  # Route 1 (0) -> Viridian City (3)
layout.add_path(0, 3, 25)  # Route 1 (0) -> Viridian City (3)
# Paths from Viridian Forest (1)
layout.add_path(1, 4, 10)  # Viridian Forest (1) -> Pewter City (4)
layout.add_path(1, 4, 15)  # Viridian Forest (1) -> Pewter City (4)
layout.add_path(1, 2, 17)  # Viridian Forest (1) -> Mt. Moon (2)
# Paths from Mt. Moon (2)
layout.add_path(2, 5, 74)  # Mt. Moon (2) -> Cerulean City (5)
layout.add_path(2, 5, 41)  # Mt. Moon (2) -> Cerulean City (5)
layout.add_path(2, 6, 46)  # Mt. Moon (2) -> Route 3 (6)
# Paths from Viridian City (3)
layout.add_path(3, 1, 29)  # Viridian City (3) -> Viridian Forest (1)
layout.add_path(3, 2, 50)  # Viridian City (3) -> Mt. Moon (2)
layout.add_path(3, 4, 21)  # Viridian City (3) -> Pewter City (4)
# Paths from Pewter City (4)
layout.add_path(4, 5, 39)  # Pewter City (4) -> Cerulean City (5)
layout.add_path(4, 2, 50)  # Pewter City (4) -> Mt. Moon (2)
layout.add_path(4, 6, 27)  # Pewter City (4) -> Route 3 (6)
# Paths from Cerulean City (5)
layout.add_path(5, 7, 118) # Cerulean City (5) -> Route 25 (7)
layout.add_path(5, 8, 137) # Cerulean City (5) -> Power Plant (8)
layout.add_path(5, 9, 64)  # Cerulean City (5) -> Lavender Town (9)
# Paths from Route 3 (6)
layout.add_path(6, 5, 35)  # Route 3 (6) -> Cerulean City (5)
layout.add_path(6, 5, 56)  # Route 3 (6) -> Cerulean City (5)
layout.add_path(6, 7, 130) # Route 3 (6) -> Route 25 (7)
# Paths from Route 25 (7)
layout.add_path(7, 9, 67)  # Route 25 (7) -> Lavender Town (9)
layout.add_path(7, 8, 44)  # Route 25 (7) -> Power Plant (8)
layout.add_path(7, 10, 38) # Route 25 (7) -> Celadon City (10)
# Paths from Power Plant (8)
layout.add_path(8, 11, 125) # Power Plant (8) -> Silph Co. (11)
layout.add_path(8, 10, 49) # Power Plant (8) -> Celadon City (10)
layout.add_path(8, 12, 112) # Power Plant (8) -> Safari Zone (12)
# Paths from Lavender Town (9)
layout.add_path(9, 8, 105)  # Lavender Town (9) -> Power Plant (8)
layout.add_path(9, 10, 93)  # Lavender Town (9) -> Celadon City (10)
layout.add_path(9, 10, 143) # Lavender Town (9) -> Celadon City (10)
# Paths from Celadon City (10)
layout.add_path(10, 11, 106) # Celadon City (10) -> Silph Co. (11)
layout.add_path(10, 12, 114) # Celadon City (10) -> Safari Zone (12)
layout.add_path(10, 13, 107) # Celadon City (10) -> Seafoam Islands (13)
# Paths from Silph Co. (11)
layout.add_path(11, 12, 80)  # Silph Co. (11) -> Safari Zone (12)
layout.add_path(11, 14, 89)  # Silph Co. (11) -> Cinnabar Island (14)
layout.add_path(11, 14, 132) # Silph Co. (11) -> Cinnabar Island (14)
# Paths from Safari Zone (12)
layout.add_path(12, 14, 133) # Safari Zone (12) -> Cinnabar Island (14)
layout.add_path(12, 14, 113) # Safari Zone (12) -> Cinnabar Island (14)
layout.add_path(12, 13, 131) # Safari Zone (12) -> Seafoam Islands (13)
# Paths from Seafoam Islands (13)
layout.add_path(13, 14, 144) # Seafoam Islands (13) -> Cinnabar Island (14)
layout.add_path(13, 14, 91)  # Seafoam Islands (13) -> Cinnabar Island (14)
layout.add_path(13, 14, 117) # Seafoam Islands (13) -> Cinnabar Island (14)
# Paths from Cinnabar Island (14)
layout.add_path(14, 15, 126) # Cinnabar Island (14) -> Victory Road (15)
layout.add_path(14, 15, 146) # Cinnabar Island (14) -> Victory Road (15)
layout.add_path(14, 16, 115) # Cinnabar Island (14) -> Indigo Plateau (16)
# Paths from Victory Road (15)
layout.add_path(15, 16, 149) # Victory Road (15) -> Indigo Plateau (16)
layout.add_path(15, 16, 94) # Victory Road (15) -> Indigo Plateau (16)
layout.add_path(15, 16, 141) # Victory Road (15) -> Indigo Plateau (16)

types = Digrafo()
types.add_path(0, 2)  # Fire(0) -> Ice (2)
types.add_path(0, 5)  # Fire -> Bug
types.add_path(0, 3)  # Fire -> Grass
types.add_path(0, 10) # Fire -> Steel

types.add_path(1, 0)  # Water -> Fire
types.add_path(1, 7)  # Water -> Ground
types.add_path(1, 6)  # Water -> Rock

types.add_path(4, 14) # Electric -> Flying
types.add_path(4, 1)  # Electric -> Water

types.add_path(3, 7)  # Grass -> Ground
types.add_path(3, 6)  # Grass -> Rock
types.add_path(3, 1)  # Grass -> Water

types.add_path(2, 15) # Ice -> Dragon
types.add_path(2, 14) # Ice -> Flying
types.add_path(2, 3)  # Ice -> Grass
types.add_path(2, 7)  # Ice -> Ground

types.add_path(8, 12) # Fighting -> Dark
types.add_path(8, 2)  # Fighting -> Ice
types.add_path(8, 9)  # Fighting -> Normal
types.add_path(8, 6)  # Fighting -> Rock
types.add_path(8, 10) # Fighting -> Steel

types.add_path(16, 3) # Poison -> Grass

types.add_path(7, 4)  # Ground -> Electric
types.add_path(7, 0)  # Ground -> Fire
types.add_path(7, 16) # Ground -> Poison
types.add_path(7, 6)  # Ground -> Rock
types.add_path(7, 10) # Ground -> Steel

types.add_path(9, 9) # Normal -> Normal

types.add_path(14, 5) # Flying -> Bug
types.add_path(14, 8) # Flying -> Fighting
types.add_path(14, 3) # Flying -> Grass

types.add_path(11, 8) # Psychic -> Fighting
types.add_path(11, 16) # Psychic -> Poison

types.add_path(5, 12) # Bug -> Dark
types.add_path(5, 3)  # Bug -> Grass
types.add_path(5, 11) # Bug -> Psychic

types.add_path(6, 5)  # Rock -> Bug
types.add_path(6, 0)  # Rock -> Fire
types.add_path(6, 14) # Rock -> Flying
types.add_path(6, 2)  # Rock -> Ice

types.add_path(13, 13) # Ghost -> Ghost
types.add_path(13, 11) # Ghost -> Psychic

types.add_path(15, 15) # Dragon -> Dragon

types.add_path(12, 13) # Dark -> Ghost
types.add_path(12, 11) # Dark -> Psychic

types.add_path(10, 2)  # Steel -> Ice
types.add_path(10, 6)  # Steel -> Rock

# Inicialização
pygame.init()
#Pokemons com um sprite extra de seu genero, pra dps calcular contando eles quando for um pokemon maior que os numeros na tabela
GENDERED_POKEMON = sorted([3,12,19,20,25,26,41,42,44,45,64,65,84,85,97,111,112,118,119,123,129,130])
SPRITE_WIDTH, SPRITE_HEIGHT = 80, 80
ANIMATION_SPEED = 2
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
sprite_sheet = pygame.image.load("pokemon_spritesheet.png").convert_alpha()
fontsheet = pygame.image.load("font.png").convert_alpha()
backsheet = pygame.image.load('backgrounds.png').convert_alpha()
dropsheet = pygame.image.load('backdrops.png').convert_alpha()
pygame.mixer.init()
cry=pygame.mixer.Sound(f"sounds/cry.wav")
faint=pygame.mixer.Sound(f"sounds/faint.mp3")
click=pygame.mixer.Sound(f"sounds/click.wav")
fanfare=pygame.mixer.Sound(f"sounds/fanfare.wav")
fanfare.set_volume(0.25)
cry.set_volume(0.25)
click.set_volume(0.25)
stage=0
char_width, char_height = 16, 16 # Tamanho de cada caractere na fontsheet
aspect_ratio = sizes["Back"][0]/sizes["Back"][1]
new_width = SCREEN_WIDTH
new_height = int(new_width / aspect_ratio)
#Se a altura calculada for maior que a tela, usa a altura máxima
if new_height > SCREEN_HEIGHT:
    new_height = SCREEN_HEIGHT
    new_width = int(new_height * aspect_ratio)
cenx = (SCREEN_WIDTH - new_width) // 2
ceny = (SCREEN_HEIGHT - new_height) // 2
def calcdmg(caster,victim):
    #Calcula dano
    #Dano é 1/4 do hp do que ataca
    dmg=caster.hp[1]/4
    for ar in (types.getpath(caster.type)):#Se achou inimigo nos tipos em que o atacante tem vantagem
        if ar.destino.id==victim.type:
            return dmg*2#retorna duplicado
    for ar in types.getpath(victim.type):#Se achou atacante nos tipos em que o inimigo tem vantagem
        if ar.destino.id==caster.type:
            return dmg/2#retorna dividido
    return dmg#Retorna normal
def overworldmusic(location_name, default_music="overworld/overworld.mp3"):
    words = location_name.split() 
    for word in words:
        music_file = f"overworld/{word}.mp3"
        if os.path.exists(music_file):
            playmusic(music_file)#Se achou um dos nomes dos niveis na musica, toca ele
            return
    playmusic(default_music)
def playmusic(path, fade_time=1000):
    if pygame.mixer.music.get_busy():#Silencia som atual
        pygame.mixer.music.fadeout(fade_time)
        pygame.time.delay(fade_time)
    pygame.mixer.music.load(path)
    pygame.mixer.music.set_volume(0.25)
    pygame.mixer.music.play(loops=-1, fade_ms=fade_time)
def getsprite(Pokemon, scale):
    #Pega o sprite do pokemon, e até faz algumas animações
    time=pygame.time.get_ticks()
    floating_range = 2
    floating_speed = 0.005
    y_offset = 0 if Pokemon.anim == "knockout" else int(math.sin(time * floating_speed) * floating_range)
    sprite_rect = Pokemon.get_sprite_rect()
    # --- Efeito de Flashing ---
    FLASH_DELAY = 0.25
    FLASH_DURATION = 2.0
    FLASH_SPEED = 10
    if Pokemon.anim == "flashing":
        elapsed_seconds = (time - Pokemon.anim_start_time) / 1000
        
        if FLASH_DELAY <= elapsed_seconds < (FLASH_DELAY + FLASH_DURATION):
            flash_visible = int(elapsed_seconds * FLASH_SPEED) % 2 == 0
            if not flash_visible:
                return pygame.Surface((int(SPRITE_WIDTH*scale), int(SPRITE_HEIGHT*scale)), pygame.SRCALPHA)
        
        elif elapsed_seconds >= (FLASH_DELAY + FLASH_DURATION):
            Pokemon.anim = None
    # --- Animação de Ataque ---
    attack_offset = 0
    distance = 20
    if Pokemon.anim == "attack":
        attack_progress = min(1.0, ((time - Pokemon.anim_start_time)/1000) / 0.5)
        # Determina a direção (1 para frente, -1 para trás)
        direction = 1 if Pokemon.face == 1 else -1
        if attack_progress < 0.5:
            #Avança na direção determinada por 'face'
            attack_offset = int(attack_progress * 2 * distance) * direction
        else:
            #Volta na direção oposta
            attack_offset = int((1 - attack_progress) * 2 * distance) * direction
        if attack_progress >= 1.0:
            Pokemon.anim = None
    # --- Animação de Knockout ---
    knockout_offset_y = 0
    knockout_alpha = 255  #Opacidade inicial (totalmente visível)
    if Pokemon.anim == "knockout":
        knockout_duration = 0.5  #Duração total da animação em segundos
        elapsed_knockout = (time - Pokemon.anim_start_time) / 1000
        progress = min(1.0, elapsed_knockout / knockout_duration)
        #Movimento para baixo (0 → 50 pixels)
        knockout_offset_y = int(progress * (SPRITE_HEIGHT*2))
        #Fade out (255 → 0)
        knockout_alpha = int(255 * (1 - progress))
        #Termina a animação quando completa
        if progress >= 1.0:
            Pokemon.anim = "fainted"
    elif Pokemon.fainted : #Se pokemon foi nocauteado
        return pygame.Surface((int(SPRITE_WIDTH*scale), int(SPRITE_HEIGHT*scale)), pygame.SRCALPHA)
    
    #Extrai o sprite
    subsurface = sprite_sheet.subsurface(sprite_rect)
    pokemon_sprite = pygame.Surface(subsurface.get_size(), pygame.SRCALPHA)
    pokemon_sprite.blit(subsurface, (0, 0))
    #Ajusta o tamanho
    scaled_size = (int(SPRITE_WIDTH*scale), int(SPRITE_HEIGHT*scale))
    scaled_sprite = pygame.transform.scale(pokemon_sprite, scaled_size)
    #Aplica efeitos de nocaute se necessário
    if Pokemon.anim == "knockout":
        #Aplica transparência
        scaled_sprite.fill((255, 255, 255, knockout_alpha), special_flags=pygame.BLEND_RGBA_MULT)
    #Cria a superfície final
    final_width = scaled_sprite.get_width()
    final_height = scaled_sprite.get_height() + floating_range*2
    final_sprite = pygame.Surface((final_width, final_height), pygame.SRCALPHA)
    final_sprite.set_colorkey((147, 187, 236))
    #Posiciona o sprite com todos os offsets
    final_sprite.blit(
        scaled_sprite,
        (
            attack_offset, 
            floating_range + y_offset + knockout_offset_y
        )
    )
    return final_sprite
def transition_curtains(screen, curtain_speed=25, color=(0, 0, 0)):
    #Cortinas de transição
    max_height = SCREEN_HEIGHT // 2
    clock = pygame.time.Clock()
    #Fecha as cortinas
    for current_height in range(0, max_height + curtain_speed, curtain_speed):
        if current_height > max_height:
            current_height = max_height
        #Cria overlay para as cortinas
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (*color, 255), (0, 0, SCREEN_WIDTH, current_height))
        pygame.draw.rect(overlay, (*color, 255), 
                        (0, SCREEN_HEIGHT - current_height, SCREEN_WIDTH, current_height))
        screen.blit(overlay, (0, 0))
        pygame.display.flip()
        clock.tick(60)
    pygame.time.delay(100)
def drawback(mode=0,stage=0):
    #Carrega os fundos, pode ser os fundos de nivel ou fundo de batalha
    horiz,col= stage % 3,stage//3
    typ="Back"
    sheet=backsheet
    x,y=0+sizes[typ][0]*(horiz),16+(sizes[typ][1]+16)*col
    if mode==1:
        typ="Drop"
        sheet=dropsheet
        x,y=69+(sizes[typ][0]+3)*horiz,30+(sizes[typ][1]+3)*col        
    background_rect = pygame.Rect(x, y, sizes[typ][0],sizes[typ][1])
    background = sheet.subsurface(background_rect)
    scaled_bg = pygame.transform.scale(background, (new_width, new_height))
    screen.blit(scaled_bg, (cenx,ceny))
def groundsprite(gro="EGround",stage=0,scale=aspect_ratio):
    #Sprite do chão
    x,y=255,65
    side=0
    if gro=="Ground":side=1
    horiz = stage % 3
    col=stage//3
    x,y=833-(side*47)+(sizes[gro][0]+(130-94*side))*horiz,24+(42*side)+(sizes[gro][1]+64+side*2)*col
    groundrect = pygame.Rect(x, y, sizes[gro][0],sizes[gro][1])
    ground = backsheet.subsurface(groundrect)
    scaled= pygame.transform.scale(ground,(int(sizes[gro][0] * scale), int(sizes[gro][1] * scale)))
    return scaled
def gameover(dropstage,vic=False):#é usado pra quando o jogador ganha ou perde
    if vic:#Se ganhou
        playmusic("overworld/title.mp3")
    else:#Ent perdeu
        playmusic("overworld/Town.mp3")
    while True:
        screen.fill((0, 0, 0)) 
        drawback(1,dropstage)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                pygame.quit()
                sys.exit()
def intro_screen():
    playmusic("overworld/title.mp3")#Toca musica da into
    while True:
        screen.fill((0, 0, 0))
        drawback(0,18)#Fundo
        scale = 3
        logorect = pygame.Rect(5, 114, 199, 51)
        logosp = fontsheet.subsurface(logorect)#Logo
        scaledlogo = pygame.transform.scale(logosp, (int(199 * scale), int(51 * scale)))
        logo_width = scaledlogo.get_width()
        logo_height = scaledlogo.get_height()
        center_x = (SCREEN_WIDTH - logo_width) / 2
        center_y = (SCREEN_HEIGHT - logo_height) / 2
        screen.blit(scaledlogo, (center_x, center_y-100))
        render_text(f"Nintendo nao me processe por favor",225,60,aspect_ratio)
        pokes=[Pokemon(1),Pokemon(4),Pokemon(7)]
        for i,poke in enumerate(pokes):
            sprite=getsprite(poke,4)
            screen.blit(sprite,(135+100*i, center_y+25*(i%2)))#Renderiza os 3 pokemons
        render_text(f"Press UP to start",SCREEN_WIDTH/2,SCREEN_HEIGHT-50,aspect_ratio,True)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                return#Fim da intro
def arrow(sprite, x, y, color=(195, 5, 5), arrow_size=20):
    #Calcula a posição da seta
    arrow_x = x + sprite.get_width() // 2
    arrow_y = y - arrow_size // 2
    points = [
        (arrow_x, arrow_y + arrow_size),  #Ponto inferior (seta)
        (arrow_x - arrow_size // 2, arrow_y),  #Ponto superior esquerdo
        (arrow_x + arrow_size // 2, arrow_y)   #Ponto superior direito
    ]
    pygame.draw.polygon(screen, color, points)
def get_char_pos(char):#Traduz os chars a posição dele na sprite sheet
    if char == '?':
        return (23, 2)
    if char == '/':
        return (28, 2)
    elif char == ':':
        return (47, 2)
    elif char.isdigit():  # 0-9
        index = int(char)
    elif char.isupper():  # A-Z
        index = 10 + (ord(char) - ord('A'))
    elif char.islower():  # a-z
        index = 36 + (ord(char) - ord('a'))
    else:
        return None
    linha = index // 49
    coluna = index % 49
    return (coluna, linha)

def render_text(text, start_x, start_y, scale=1.0, bg=False, bgcolor=False, spacing=-6, padding=5, max_chars_per_line=25):
    #Divide o texto em linhas de acordo com a variavel
    lines = []
    current_line = ""
    for char in text:
        if len(current_line) >= max_chars_per_line:
            lines.append(current_line)
            current_line = char
        else:
            current_line += char
    if current_line:
        lines.append(current_line)
    #Calcula a espessura da maior linha
    max_line_width = 0
    for line in lines:
        line_width = 0
        for char in line:
            line_width += int(char_width * scale) + int(spacing * scale)
        if line:#Tira o espaço se a linha não tiver vazia
            line_width -= int(spacing * scale)
        if line_width > max_line_width:
            max_line_width = line_width
    #Calcula o tamanho do fundo
    bg_width = max_line_width + (2 * padding)
    bg_height = (int(char_height * scale) * len(lines)) + (2 * padding) + (int(spacing * scale) * (len(lines) - 1))
    #Determinar a posição do topo pra esquerda do fundo
    bg_x = start_x - (bg_width / 2)
    bg_y = start_y - padding
    if bg:#Se tem fundo
        bgrect = pygame.Rect(226, 164, 131, 27)
        base_background_sprite = fontsheet.subsurface(bgrect).copy() 
        scaled_background = pygame.transform.scale(base_background_sprite, (bg_width, bg_height))
        if bgcolor:#Se tem cor
            color_overlay = pygame.Surface(scaled_background.get_size(), pygame.SRCALPHA)
            color_overlay.fill(bgcolor)
            scaled_background.blit(color_overlay, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(scaled_background, (bg_x, bg_y)) #Renderiza fundo
    #Calcula o Y
    text_y = start_y
    #Calcula o X do inicio de cada linha
    text_start_x = bg_x + padding
    #Renderiza cada linha
    for line in lines:
        text_x = text_start_x #Linha comeca na esquerda
        #Renderizar cada char
        for char in line:
            pos = get_char_pos(char)
            if pos is not None:
                col, row = pos
                char_rect = pygame.Rect(col * char_width, row * char_height, char_width, char_height)
                char_img = fontsheet.subsurface(char_rect)
                scaled_char = pygame.transform.scale(char_img, (int(char_width * scale), int(char_height * scale)))
                screen.blit(scaled_char, (text_x, text_y))
            text_x += int(char_width * scale) + int(spacing * scale)
        text_y += int(char_height * scale) + int(spacing * scale)
def rendertbox(busy=False,pokbattle=[]):
    scale=SCREEN_WIDTH/sizes["Back"][0]
    y=SCREEN_HEIGHT-sizes["TBox"][1]*scale
    currenttext="What will player do?"
    if busy:#Se tiver no meio de uma batalha
        if pokbattle[0].fainted:
            currenttext=f"{pokbattle[0].name} has fainted!"
        else:currenttext=f"{pokbattle[1].name} attacked {pokbattle[0].name}"
    render_text(currenttext, SCREEN_WIDTH/2, y+scale,scale,True)
    return y
def hpbar(pokemon,stage,side=0,battleloop=0,pokbattle=[]):
    scale=SCREEN_WIDTH/sizes["Back"][0]
    x,y=255,65
    boxY=0
    typ="EHPbar"
    gro="EGround"
    if side==1:# Se é do lado do jogador
        x=377
        typ="HPbar"
        gro="Ground"
        pokemon.face=1
        boxY=SCREEN_HEIGHT-sizes["TBox"][1]*scale
    boxrect = pygame.Rect(x, y,sizes[typ][0],sizes[typ][1])
    box = fontsheet.subsurface(boxrect)
    scaledbox= pygame.transform.scale(box,(int(sizes[typ][0] * scale), int(sizes[typ][1] * scale)))
    ground = groundsprite(gro,stage)#Renderiza a plataforma pro pokemon
    scaled= pygame.transform.scale(ground,(int(sizes[gro][0] * scale), int(sizes[gro][1] * scale)))
    x,y=cenx+(new_width-sizes[gro][0]*scale)*(abs(side-1)),side*(boxY-sizes["TBox"][1]*2)+(abs(side-1))*(cenx+200)
    screen.blit(scaled, (x,y))
    sprite = getsprite(pokemon, scale)#Renderiza pokemon
    screen.blit(sprite, (x+(SPRITE_WIDTH//2),y-(SPRITE_HEIGHT//2)*scale-side*SPRITE_HEIGHT//3))
    x,y=cenx+sizes[typ][0]*scale*side,ceny+50+boxY/2
    screen.blit(scaledbox, (x,y))
    hp_bar_x = x+sizes[typ][0]+11*scale
    hp_bar_y = y+sizes[typ][1]+scale*13
    if side==1:# Se é do lado do jogador
        rendertbox(battleloop,pokbattle)
        hp_bar_x = x+sizes[typ][0]+31*scale
        hp_bar_y = boxY-12*scale
    hp_bar_width = 48*scale
    hp_bar_height = 3*scale
    hp_percentage = pokemon.hp[0]/pokemon.hp[1]
    current_bar_width = int(hp_bar_width * hp_percentage)
    pygame.draw.rect(screen, (227, 227, 227), (hp_bar_x, hp_bar_y, hp_bar_width, hp_bar_height))#Barra de fundo
    hp_color = (24, 194, 32)#Verde
    if hp_percentage < 0.5:
       hp_color = (251, 178, 0)#Amarelo
    if hp_percentage < 0.2:
       hp_color = (200, 0, 29)#Vermelho
    pygame.draw.rect(screen, hp_color, (hp_bar_x, hp_bar_y, current_bar_width, hp_bar_height))#Desenha barra
    render_text(pokemon.name, x+190, y+3*(scale+side),scale)#Nome do pokemon
def battlescene(enemy,battleloop,level,player):
    pokbattle=[#Ordem do turno
        player,
        enemy
    ]
    stage=level_data[level.id]["battleground"]#Fundo da batalha
    over=True #Se a animação de fim de batalha ainda não tocou
    theme="battle/fight.mp3"
    if enemy.pokeid>148:
        theme="battle/bossfight.mp3"
        player.hp[0]=player.hp[1]
    elif enemy.hp[1]>500:
        theme="battle/strongfight.mp3"  
    playmusic(theme)#Tocar musica de acordo com a batalha

    while True:#Loop do jogo
        screen.fill((0, 0, 0))# Limpa a tela
        drawback(0,stage)#Renderiza o fundo da batalha
        if  battleloop and pokbattle[0].anim!="flashing"and pokbattle[0].anim!="knockout"and pokbattle[0].anim!="fainted":#Se as animações do turno passado não estão sendo executadas
            #0 ataca 1 sempre
            pokbattle[1].animate("flashing")
            pokbattle[0].animate("attack")
            dmg=calcdmg(pokbattle[0],pokbattle[1])#Calcula dano
            pokbattle[1].damage(dmg)
            #inverte a ordem pro prox turno
            pokbattle=[
            pokbattle[1],
            pokbattle[0]
            ]
        if player.fainted:# Se jogador morreu
            transition_curtains(screen)
            gameover(31)
        elif enemy.fainted:# Se inimigo morreu
            if over:#Se pode executar as animações de fim de batalha
                over=False#Executa so uma vez
                cry.play()
                faint.play()
                player.update_animation()
            if enemy.anim=="fainted":#Terminou de fazer as animações de cair
                player.update_animation()#Pokemon jogador comemora
                return#Acaba a batalha
        hpbar(enemy,stage)#Renderiza hp do inimigo
        hpbar(player,stage,1,battleloop,pokbattle)#Renderiza hp do jogador
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        pygame.display.flip()
def game_level():
    Level=layout.getvertice(-1)
    #Começa do nivel -1
    arestas=layout.getpath(Level)#Pegar arestas do nivel
    selected=0#inimigo sendo selecionado
    player=Pokemon(133)#Pokemon inicial temporario ate o proximo ser selecionado
    victories=0#Quantidade de vitorias
    scale=aspect_ratio*1.5
    disadvantages=[]#Tabela de desvantagens
    skip=False
    invincible=False
    advantages=[]#Tabela de vantagens
    enem=arestas[selected].peso
    overworldmusic(Level.nome)#Musica
    while True:
        screen.fill((0, 0, 0)) 
        drawback(1,level_data[Level.id]["backdrop"])#Carrega fundo
        render_text(f"{Level.nome}",SCREEN_WIDTH/2,50,aspect_ratio,True)#Nome do nivel atual
        render_text(f"Next Level: {arestas[selected].destino.nome}",SCREEN_WIDTH/2,SCREEN_HEIGHT-50,aspect_ratio,True)#Nome do proximo nivel se selecionar o inimigo
        if Level.id!=-1:render_text(f"{player.name} HP:{round(player.hp[0])}/{player.hp[1]}",SCREEN_WIDTH/2,0,aspect_ratio,True,typesdata[player.type]["rgb"])#HP do pokemon atual
        if skip: 
            render_text(f"SKIP MODE",SCREEN_WIDTH/2,150,aspect_ratio,True,(158, 198, 243))
            if invincible: render_text(f"INVINCIBLE MODE",SCREEN_WIDTH/2,200,aspect_ratio,True,(243, 198, 153))
        if enem.frame==0:enem.update_animation()
        if arestas:
            num_pokemons = len(arestas)
            spacing = SCREEN_WIDTH / (num_pokemons + 1)# Espaco entre os pokemons
            for i, poke_aresta in enumerate(arestas):
                ground = groundsprite("EGround",level_data[Level.id]["battleground"],scale)#Renderiza plataforma               
                sprite = getsprite(poke_aresta.peso, scale)#Sprite do pokemon inimigo
                offset=i%2*-20#Offset pra pokemons pares ficarem mais pra baixo
                x_pos = (i + 1) * spacing - (sprite.get_width() / 2)
                screen.blit(ground, ((i + 1) * spacing - (ground.get_width() / 2),  SCREEN_HEIGHT/2+sprite.get_height()/2-offset))
                screen.blit(sprite, (x_pos,  SCREEN_HEIGHT / 2 -offset))
                if i==selected:
                    disadvantages=types.getpath(arestas[selected].peso.type)#Atualiza tabela
                    color=(0,0,0)
                    render_text(f"{enem.name}",x_pos+100,259-offset,aspect_ratio,True,typesdata[enem.type]["rgb"])#Nome do inimigo com cor do seu tipo
                    render_text(f"HP:{enem.hp[0]}",x_pos+100,SCREEN_HEIGHT/2-offset+180,aspect_ratio,True,typesdata[enem.type]["rgb"])#HP do inimigo
                    enem.update_animation()
                    if Level.id!=-1:
                        for ar in advantages:#Tiver vantagem do inimigo
                            if ar.destino.id==enem.type:
                                color=(0,255,0)#Fica verde
                        for ar in disadvantages:#Tiver desvantagem do inimigo
                            if ar.destino.id==player.type:
                                color=(255,0,0)#Fica vermelho
                    arrow(sprite,x_pos,  SCREEN_HEIGHT / 2-offset,color)#Seta encima do inimigo
        else:
            print(f"Nenhuma aresta de saída encontrada para {Level.nome}.")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
                if skip:
                    if invincible:invincible=False
                    else: invincible=True#Modo invencivel ligado
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if skip:
                    skip=False
                    invincible=False
                else: skip=True#Modo skip ligado
            if event.type == pygame.KEYDOWN and (event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT or event.key == pygame.K_UP):
                offset=1
                if event.key == pygame.K_LEFT:offset*=-1
                elif event.key == pygame.K_UP:offset=0
                selected=(selected+offset)%len(arestas)
                enem=arestas[selected].peso
                if event.key == pygame.K_UP:
                    click.play()
                    transition_curtains(screen) #Fecha cortinas
                    if Level.id!=-1:
                        if not skip:battlescene(enem,True,Level,player)
                        elif invincible==False:
                            #Se estiver no modo de pular, ele calcula o dano como se a batalha tivesse rodado normalmente
                            dmg=calcdmg(player,enem)
                            dmgtk=calcdmg(enem,player)
                            turnE=math.ceil(player.hp[0])/dmgtk#Turnos pro inimigo ganhar
                            turnP=math.ceil(enem.hp[0]/dmg)#Turnos pro jogador ganhar
                            if turnP<=turnE:
                                #jogador derrota inimigo
                                dmg=dmgtk*(turnE-1)# -1 por o jogador atacar primeiro
                                player.hp[0]-=(dmg)
                            else:
                                #inimigo derrota jogador
                                gameover(31)
                        bonus=enem.hp[1]
                        player.hp=[player.hp[0]+bonus,player.hp[1]+bonus]
                        victories+=1
                        if player.evol<3 and 0<=(player.hp[1]-(player.evol*1000)):
                            player.evolve()
                            fanfare.play()
                    else:
                        #escolheu inicial
                        player=enem
                        advantages=types.getpath(player.type)
                        #Roda DFS baseado no pokemon do jogador
                        bluepath,totalhp=layout.dfs(player.pokeid,0)
                        finalboss=layout.add_path(16, 17, 150).peso #Cria final boss
                        finalboss.hp=[totalhp,totalhp]#Final boss tem o peso dos ganhos do caminho de dfs
                    transition_curtains(screen)#Fecha cortinas
                    Level=arestas[selected].destino#Vai pro proximo nivel
                    arestas=layout.getpath(Level)#Arestas do prox nivel
                    overworldmusic(Level.nome)#Toca musica
                    selected=0
                    if not arestas:
                        #Jogador terminou o jogo e ganhou
                        gameover(30,True)
                        return
                    else:
                        enem=arestas[selected].peso
        pygame.display.flip()
def main_game():
    try:
        intro_screen()#Roda intro
        transition_curtains(screen)#Fecha cortinas
        game_level()#Roda o jogo
        transition_curtains(screen)#Fecha cortinas
    finally:
        pygame.quit()

if __name__ == "__main__":
    main_game()