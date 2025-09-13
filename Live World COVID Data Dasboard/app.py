import requests
import pandas as pd
import plotly.express as px

# Busca os dados da API
url = "https://disease.sh/v3/covid-19/countries"
response = requests.get(url)
data = response.json()

# Cria um DataFrame do pandas com os dados
df = pd.DataFrame(data)

# Seleciona as colunas desejadas e renomeia para melhor clareza
df = df[["country", "cases", "deaths", "recovered", "active"]]

# Ordena os dados por casos em ordem decrescente e pega os 15 primeiros
top_15_df = df.sort_values(by="cases", ascending=False).head(15)

# Cria o gráfico de barras interativo usando Plotly
fig = px.bar(
    top_15_df,
    x="country",
    y="cases",
    color="cases",
    title="Top 15 Países - Casos de COVID-19",
)

# Salva o gráfico como um arquivo HTML
fig.write_html("top_15_covid_cases.html")