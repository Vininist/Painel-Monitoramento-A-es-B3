# 📊 Painel de Monitoramento de Ações — B3

## Sobre o projeto
Projeto de análise de dados do mercado de ações brasileiro, desenvolvido como parte do meu portfólio na área de dados. O objetivo é monitorar a performance de 5 ações da B3 (PETR4, VALE3, ITUB4, BBDC4 e WEGE3) ao longo de um ano, identificando tendências, volatilidade e variação de preços.

## Perguntas respondidas
- Qual ação teve maior valorização no último ano?
- Qual ação apresenta maior risco (volatilidade)?
- Qual é o preço atual de cada ação?
- Como foi a evolução de preços ao longo do tempo?

## Tecnologias utilizadas
- **Python** — coleta e tratamento dos dados
- **yfinance** — extração de dados reais da B3
- **Pandas** — manipulação e análise dos dados
- **SQLite** — armazenamento dos dados em banco relacional
- **Power BI** — visualização e dashboard interativo

## Pipeline do projeto
1. Coleta de dados reais via API (yfinance)
2. Armazenamento em banco de dados SQL (SQLite)
3. Análise exploratória com Python e Pandas
4. Exportação para CSV
5. Visualização no Power BI

## Dashboard
![Dashboard](Painel%20B3.jpg)

## Principais insights
- **PETR4** foi a ação com maior valorização no período (+68%)
- **VALE3** apresentou a maior volatilidade, indicando maior risco
- **BBDC4** foi a ação mais estável, com menor oscilação de preço
- **WEGE3** teve a menor valorização no período (+10%)

## Como executar
```bash
# Instalar dependências
pip install yfinance pandas sqlalchemy

# Coletar dados
python coletar_dados.py

# Analisar dados
python analisar_dados.py
```

## Autor
Pedro Vinicius — [LinkedIn](https://www.linkedin.com/in/pedrovpaula/)
