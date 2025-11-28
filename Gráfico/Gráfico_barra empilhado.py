import pandas as pd
import matplotlib.pyplot as plt

# 1. Criação de um DataFrame com MultiIndex para simular os dados do ENEM
# Dados fictícios para ilustrar o conceito
data = {
    ('Nordeste', 'BA'): {'0-500': 15000, '501-700': 10000, '701-1000': 2000},
    ('Nordeste', 'PE'): {'0-500': 12000, '501-700': 9000, '701-1000': 1800},
    ('Nordeste', 'CE'): {'0-500': 10000, '501-700': 8000, '701-1000': 2200},
    ('Sudeste', 'SP'): {'0-500': 20000, '501-700': 35000, '701-1000': 15000},
    ('Sudeste', 'RJ'): {'0-500': 10000, '501-700': 15000, '701-1000': 8000},
    ('Sudeste', 'MG'): {'0-500': 15000, '501-700': 20000, '701-1000': 10000},
    ('Sul', 'PR'): {'0-500': 8000, '501-700': 12000, '701-1000': 6000},
    ('Sul', 'SC'): {'0-500': 7000, '501-700': 10000, '701-1000': 5500},
    ('Sul', 'RS'): {'0-500': 9000, '501-700': 13000, '701-1000': 6500},
}

# Criar o DataFrame a partir dos dados, com MultiIndex
df = pd.DataFrame.from_dict(data, orient='index')
df.index.names = ['Região', 'Estado']

# 2. Plotagem do Gráfico
ax = df.plot(kind='bar', stacked=True, figsize=(15, 8))

# 3. Adicionar títulos e rótulos
ax.set_title('Distribuição de Participantes do ENEM por Faixa de Nota, por Região e Estado (Exemplo Fictício)', fontsize=14)
ax.set_xlabel('Regiões e Estados', fontsize=12)
ax.set_ylabel('Número de Participantes', fontsize=12)

# Rotular as subcategorias de forma mais legível
plt.xticks(rotation=45, ha='right', fontsize=10)

# 4. Adicionar legendas e layout
plt.legend(title='Faixa de Notas (Ponto)', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()