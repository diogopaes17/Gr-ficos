import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Simular dados de preços de ações da PETR4 ao longo de 6 meses
dates = pd.date_range(start='2024-01-01', periods=180, freq='D')
# Simular preço inicial em 30 e adicionar flutuações aleatórias
prices = 30 + np.random.randn(180).cumsum() * 0.1

df = pd.DataFrame({'Data': dates, 'Preco_Fechamento': prices})
df.set_index('Data', inplace=True)

# 2. Plotar o gráfico
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['Preco_Fechamento'], color='blue', linewidth=2)

# 3. Adicionar detalhes
plt.title('Preço de Fechamento da Ação PETR4 (Jan-Jun 2024)', fontsize=16)
plt.xlabel('Data', fontsize=12)
plt.ylabel('Preço em R$', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(rotation=45) # Melhor visualização das datas no eixo X
plt.tight_layout() # Ajusta automaticamente os parâmetros de plotagem

# 4. Mostrar o gráfico
plt.show()
