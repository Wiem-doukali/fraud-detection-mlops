import pandas as pd
df = pd.read_csv('data.csv')
print(df.head())
# Analyse exploratoire avancée
print('Statistiques descriptives')
df.describe()
