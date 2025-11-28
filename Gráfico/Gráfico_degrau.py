import matplotlib.pyplot as plt
import pandas as pd

# Dados de exemplo: Nível de água em um tanque (mudanças instantâneas)
# Os níveis mudam apenas em horários específicos de manutenção.

data = {
    'Hora': [8, 9, 10, 11, 12, 13, 14],
    'Nivel_Agua_m3': [10, 10, 8, 8, 12, 12, 11]
}
df = pd.DataFrame(data)

# Configurar o gráfico
plt.figure(figsize=(9, 5))

# Criar o gráfico de degraus
# where='post' significa que o valor de 10m³ se mantém ATÉ a hora 9, quando salta para 8m³
plt.step(df['Hora'], df['Nivel_Agua_m3'], where='post', marker='o', linestyle='-', color='blue')

# Adicionar detalhes ao gráfico
plt.title('Gráfico de Degraus (Step Plot) - Nível de Água do Tanque')
plt.xlabel('Hora do Dia')
plt.ylabel('Nível de Água (m³)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(df['Hora']) # Garantir que todas as horas sejam mostradas no eixo X

# Exibir o gráfico
plt.show()
