import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Dados Fictícios de Vendas Mensais (em toneladas ou caixas vendidas)
# Os valores refletem a alta sazonalidade da manga no verão/outono.
data = {
    'Mês': ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'],
    'Vendas': [250, 280, 260, 200, 120, 80, 50, 60, 90, 150, 210, 240]
}

df = pd.DataFrame(data)

# Define as cores para destacar visualmente as épocas de safra (verão/outono)
colors = ['orange' if v > 150 else 'lightgray' for v in df['Vendas']]

# 2. Plotagem do Gráfico de Barras Normal
plt.figure(figsize=(10, 6))
plt.bar(df['Mês'], df['Vendas'], color=colors)

# 3. Adiciona Títulos e Rótulos
plt.title('Quantidade de Vendas de Manga por Mês (Sazonalidade)', fontsize=14)
plt.xlabel('Mês', fontsize=12)
plt.ylabel('Vendas (em Toneladas)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7) # Adiciona linhas de grade no eixo Y

# 4. Adiciona Anotações de Época (Opcional)
plt.text(1.5, 300, 'Alta Temporada', horizontalalignment='center', color='darkorange', weight='bold')
plt.axvline(x=0.5, color='orange', linestyle='--', linewidth=1)
plt.axvline(x=4.5, color='orange', linestyle='--', linewidth=1)
plt.text(8.5, 100, 'Baixa Temporada', horizontalalignment='center', color='gray', weight='bold')


# 5. Exibe o gráfico
plt.tight_layout()
plt.show()
