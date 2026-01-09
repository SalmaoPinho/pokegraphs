#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera planilha Excel com análise de complexidade Big O do projeto Pokémon Graphs
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_big_o_spreadsheet():
    wb = Workbook()
    
    # ========================================================================
    # ABA 1: Estruturas de Dados
    # ========================================================================
    ws1 = wb.active
    ws1.title = "Estruturas de Dados"
    
    # Cabeçalhos
    headers1 = ["Estrutura", "Operação", "Complexidade", "Justificativa"]
    ws1.append(headers1)
    
    # Dados das estruturas
    data_structures = [
        ["Digrafo", "Adicionar Vértice", "O(1)", "Inserção em dicionário Python (hash table)"],
        ["Digrafo", "Adicionar Aresta", "O(1)", "Append em lista + inserção em dict"],
        ["Digrafo", "Buscar Vértice", "O(1)", "Acesso direto via dict[id]"],
        ["Digrafo", "Obter Arestas (getpath)", "O(E)", "Itera sobre todas as arestas E do grafo"],
        ["Digrafo", "Vértices Adjacentes", "O(1)", "Acesso direto à lista de adjacência"],
        ["Digrafo", "Arestas Entre", "O(E)", "Busca linear nas arestas"],
        ["", "", "", ""],
        ["Lista de Adjacência", "Espaço", "O(V + E)", "V vértices + E arestas armazenadas"],
        ["Mapa de Vértices", "Espaço", "O(V)", "Dicionário com V vértices"],
        ["Lista de Arestas", "Espaço", "O(E)", "Lista com todas as E arestas"],
    ]
    
    for row in data_structures:
        ws1.append(row)
    
    # ========================================================================
    # ABA 2: Algoritmos
    # ========================================================================
    ws2 = wb.create_sheet("Algoritmos")
    
    headers2 = ["Algoritmo", "Complexidade Tempo", "Complexidade Espaço", "Descrição", "Justificativa"]
    ws2.append(headers2)
    
    algorithms = [
        ["DFS (Busca em Profundidade)", "O(V + E)", "O(V)", 
         "Explora grafo escolhendo caminho guloso", 
         "Visita cada vértice V uma vez, explora cada aresta E uma vez"],
        
        ["DFS - Inicialização", "O(1)", "O(V)", 
         "Cria estruturas visited, stack, path", 
         "Operações constantes, espaço para V vértices"],
        
        ["DFS - Loop Principal", "O(V × E)", "O(V)", 
         "Para cada vértice, itera sobre vizinhos", 
         "Pior caso: V vértices × E arestas por vértice"],
        
        ["DFS - Cálculo de Dano", "O(T)", "O(1)", 
         "calcdmg() verifica vantagens de tipo", 
         "T = número de tipos (17), constante pequeno"],
        
        ["", "", "", "", ""],
        
        ["Criar Grafo (layout)", "O(E)", "O(V + E)", 
         "Adiciona todos os caminhos do jogo", 
         "67 chamadas add_path(), cada uma O(1)"],
        
        ["Criar Grafo (types)", "O(T²)", "O(T²)", 
         "Grafo de vantagens de tipos", 
         "T tipos, até T² relações possíveis"],
        
        ["", "", "", "", ""],
        
        ["Renderização de Sprite", "O(1)", "O(1)", 
         "getsprite() extrai e escala sprite", 
         "Operações constantes de imagem"],
        
        ["Animação de Pokémon", "O(1)", "O(1)", 
         "Cálculos de posição e efeitos", 
         "Operações matemáticas constantes"],
        
        ["Renderização de Texto", "O(n)", "O(1)", 
         "render_text() para string de tamanho n", 
         "Itera sobre n caracteres"],
    ]
    
    for row in algorithms:
        ws2.append(row)
    
    # ========================================================================
    # ABA 3: Análise do Grafo
    # ========================================================================
    ws3 = wb.create_sheet("Análise do Grafo")
    
    headers3 = ["Métrica", "Valor", "Notação", "Impacto"]
    ws3.append(headers3)
    
    graph_analysis = [
        ["Número de Vértices (V)", "18", "V = 18", "Localizações do jogo"],
        ["Número de Arestas (E)", "67", "E = 67", "Caminhos entre localizações"],
        ["Densidade do Grafo", "~21%", "E / (V × (V-1))", "Grafo esparso"],
        ["Grau Médio", "~3.7", "2E / V", "Média de caminhos por local"],
        ["Grau Máximo", "6", "max(grau)", "Cerulean City (mais conexões)"],
        ["", "", "", ""],
        ["Complexidade DFS", "O(V + E)", "O(18 + 67) = O(85)", "Linear no tamanho do grafo"],
        ["Espaço DFS", "O(V)", "O(18)", "Pilha e visitados"],
        ["", "", "", ""],
        ["Pokémon Únicos", "151", "P = 151", "Base de dados de pokémons"],
        ["Tipos de Pokémon", "17", "T = 17", "Fire, Water, Grass, etc."],
        ["Vantagens de Tipo", "~30", "E_types ≈ 30", "Arestas no grafo de tipos"],
    ]
    
    for row in graph_analysis:
        ws3.append(row)
    
    # ========================================================================
    # ABA 4: Comparação de Complexidade
    # ========================================================================
    ws4 = wb.create_sheet("Comparação")
    
    headers4 = ["Operação", "Implementação Atual", "Alternativa", "Trade-off"]
    ws4.append(headers4)
    
    comparisons = [
        ["Buscar Arestas", "O(E) - Lista linear", "O(1) - Dict de adjacência", 
         "Mais memória, mas busca instantânea"],
        
        ["DFS Guloso", "O(V × E) - Itera vizinhos", "O(V log V) - Heap/Priority Queue", 
         "Heap garante melhor escolha, mais complexo"],
        
        ["Pathfinding", "DFS O(V + E)", "Dijkstra O((V + E) log V)", 
         "Dijkstra garante caminho ótimo"],
        
        ["Pathfinding", "DFS O(V + E)", "A* O(E log V)", 
         "A* mais eficiente com heurística"],
        
        ["Cálculo de Dano", "O(T) - Lista linear", "O(1) - Matriz de tipos", 
         "Matriz usa O(T²) espaço mas acesso O(1)"],
        
        ["Armazenamento", "Lista + Dict O(V + E)", "Matriz de Adjacência O(V²)", 
         "Matriz desperdiça espaço em grafo esparso"],
    ]
    
    for row in comparisons:
        ws4.append(row)
    
    # ========================================================================
    # ABA 5: Casos de Uso
    # ========================================================================
    ws5 = wb.create_sheet("Casos de Uso")
    
    headers5 = ["Cenário", "Melhor Caso", "Caso Médio", "Pior Caso", "Observações"]
    ws5.append(headers5)
    
    use_cases = [
        ["DFS - Caminho Direto", "O(V)", "O(V + E)", "O(V × E)", 
         "Melhor: caminho linear sem backtracking"],
        
        ["DFS - Grafo Completo", "O(V²)", "O(V²)", "O(V²)", 
         "Todos conectados a todos"],
        
        ["DFS - Grafo Esparso", "O(V)", "O(V + E)", "O(V + E)", 
         "Poucas arestas, como nosso caso"],
        
        ["Buscar Pokémon", "O(1)", "O(1)", "O(1)", 
         "Acesso direto via ID no array"],
        
        ["Verificar Tipo", "O(1)", "O(T/2)", "O(T)", 
         "T = 17 tipos, busca linear"],
        
        ["Renderizar Frame", "O(1)", "O(1)", "O(1)", 
         "Operações gráficas constantes"],
    ]
    
    for row in use_cases:
        ws5.append(row)
    
    # ========================================================================
    # Formatação
    # ========================================================================
    def format_sheet(ws):
        # Estilo do cabeçalho
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        
        # Bordas
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Formatar cabeçalho
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = thin_border
        
        # Formatar células de dados
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
            for cell in row:
                cell.border = thin_border
                cell.alignment = Alignment(vertical='top', wrap_text=True)
        
        # Ajustar largura das colunas
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)
            
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width
        
        # Congelar primeira linha
        ws.freeze_panes = 'A2'
    
    # Aplicar formatação em todas as abas
    for sheet in wb.worksheets:
        format_sheet(sheet)
    
    # Salvar arquivo
    filename = "big_o_complexity_analysis.xlsx"
    wb.save(filename)
    print(f"✅ Planilha criada com sucesso: {filename}")
    print(f"📊 {len(wb.worksheets)} abas criadas:")
    for sheet in wb.worksheets:
        print(f"   - {sheet.title}")

if __name__ == "__main__":
    create_big_o_spreadsheet()
