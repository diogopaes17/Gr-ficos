import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm # Importa a biblioteca com o método LOESS/LOWESS

# 1. Gerar dados de exemplo com ruído (simulando preços de ações)
np.random.seed(42)
dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
# Adiciona uma tendência geral (um seno suave) + muito ruído aleatório
y_noisy = np.sin(np.linspace(0, 4 * np.pi, 100)) * 20 + np.random.normal(0, 2, 100).cumsum()

# Criar DataFrame
df = pd.DataFrame({'Date': dates, 'Price': y_noisy})

# A função lowess do statsmodels espera arrays numpy, não objetos Date,
# então usamos o índice numérico ou convertemos as datas para um formato numérico para o cálculo.
x_numeric = np.arange(len(df))

# 2. Aplicar o método LOESS/LOWESS
# endog=y (variável dependente/preço), exog=x (variável independente/tempo)
# frac: Define a suavidade. Um valor maior (ex: 0.6) resulta em uma curva mais suave, olhando mais longe.
#       Um valor menor (ex: 0.1) resulta em uma curva mais próxima dos dados, menos suave.
smoothed = sm.nonparametric.lowess(endog=df['Price'], exog=x_numeric, frac=0.2)

# O resultado de lowess é um array numpy ordenado com as coordenadas X e Y suavizadas
smoothed_x = smoothed[:, 0]
smoothed_y = smoothed[:, 1]

# 3. Plotar os dados originais e a linha suavizada (Tendência LOESS)
plt.figure(figsize=(12, 6))

# Dados originais (com ruído/volatilidade)
plt.plot(df['Date'], df['Price'], label='Preço Original (com ruído)', color='lightgrey', marker='.', linestyle='None')

# Linha de tendência LOESS suavizada
# Usamos as datas originais para o eixo X do plot, mas os valores Y suavizados
plt.plot(df['Date'], smoothed_y, label='Tendência Suavizada (LOESS)', color='red', linewidth=3)

plt.title('Suavização de Série Temporal Usando LOESS')
plt.xlabel('Data')
plt.ylabel('Preço (R$)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
