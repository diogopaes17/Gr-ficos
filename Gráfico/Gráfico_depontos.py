import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Dados Fictícios de Tamanho de Torcida (milhões de torcedores) e Audiência Média (milhões de espectadores)
data = {
    'Time': ['Flamengo', 'Corinthians', 'São Paulo', 'Palmeiras', 'Vasco', 'Grêmio', 'Santos', 'Internacional'],
    'Tam_Torcida_Milhoes': [40, 30, 18, 15, 10, 8, 6, 6],
    'Aud_Jogo_Milhoes': [5.5, 4.2, 3.1, 2.8, 1.9, 1.6, 1.2, 1.3]
}

df_futebol = pd.DataFrame(data)

# Plotagem do Gráfico de Dispersão
plt.figure(figsize=(10, 6))
plt.scatter(df_futebol['Tam_Torcida_Milhoes'], df_futebol['Aud_Jogo_Milhoes'], color='red', alpha=0.8, s=100, edgecolors='black')

# Adiciona rótulos para os times específicos
for i, time in enumerate(df_futebol['Time']):
    plt.text(df_futebol['Tam_Torcida_Milhoes'][i] + 0.5, df_futebol['Aud_Jogo_Milhoes'][i] - 0.05, time, fontsize=9)

# Configuração
plt.title('Relação entre Tamanho da Torcida e Audiência Média de Jogos', fontsize=14)
plt.xlabel('Tamanho da Torcida (Milhões de Pessoas)', fontsize=12)
plt.ylabel('Audiência Média do Jogo (Milhões de Espectadores)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()
