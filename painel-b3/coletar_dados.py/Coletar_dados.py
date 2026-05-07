import yfinance as yf
import pandas as pd
import sqlite3
from datetime import datetime

# Ações que vamos monitorar
acoes = ['PETR4.SA', 'VALE3.SA', 'ITUB4.SA', 'BBDC4.SA', 'WEGE3.SA']

# Conecta ao banco de dados (cria o arquivo se não existir)
conn = sqlite3.connect('b3.db')

todos_dados = []

print("Coletando dados da B3...")

for acao in acoes:
    print(f"Buscando {acao}...")
    
    ticker = yf.Ticker(acao)
    historico = ticker.history(period="1y")  # Último 1 ano
    
    historico['Acao'] = acao.replace('.SA', '')
    historico.reset_index(inplace=True)
    historico['Date'] = historico['Date'].dt.strftime('%Y-%m-%d')
    
    colunas = historico[['Date', 'Acao', 'Open', 'High', 'Low', 'Close', 'Volume']]
    todos_dados.append(colunas)

# Junta tudo num único dataframe
df_final = pd.concat(todos_dados, ignore_index=True)

# Renomeia colunas para português
df_final.columns = ['Data', 'Acao', 'Abertura', 'Maxima', 'Minima', 'Fechamento', 'Volume']

# Salva no banco de dados
df_final.to_sql('historico_acoes', conn, if_exists='replace', index=False)

print(f"\nDados salvos com sucesso! Total de registros: {len(df_final)}")
print(df_final.head(10))

conn.close()