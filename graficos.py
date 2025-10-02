import matplotlib.pyplot as plt
import numpy as np

# Categorias (linhas do gráfico)
categorias = ['A', 'B', 'C']

# Número de grupos por categoria (barras empilhadas)
n_camadas = 3

# Posição vertical das categorias (de cima para baixo)
y = np.arange(len(categorias))

# Dados de início e largura para cada camada da barra
# Ex: Para a categoria 'A': 3 barras empilhadas começando em diferentes posições
inicio = [
    [0, 1, 3],   # Categoria A
    [2, 3, 5],   # Categoria B
    [1, 2, 4]    # Categoria C
]

largura = [
    [1, 2, 1],   # Categoria A
    [1, 2, 1],   # Categoria B
    [1, 1, 1]    # Categoria C
]

# Cores para as camadas empilhadas
cores = ['skyblue', 'lightgreen', 'salmon']

# Desenha as camadas para cada categoria
for i in range(n_camadas):
    camada_inicio = [inicio[j][i] for j in range(len(categorias))]
    camada_largura = [largura[j][i] for j in range(len(categorias))]
    plt.barh(y, camada_largura, left=camada_inicio, color=cores[i], edgecolor='black', label=f'Camada {i+1}')

print(camada_inicio)
print(camada_largura)
# Rótulos do eixo y
plt.yticks(y, categorias)

# Legenda, eixos, título
plt.xlabel('Valor')
plt.title('Barras Flutuantes Empilhadas')
plt.legend()
plt.tight_layout()
plt.show()
