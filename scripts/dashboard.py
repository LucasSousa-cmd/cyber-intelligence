import pandas as pd
import json
import glob
import plotly.graph_objects as go
from plotly.subplots import make_subplots

arquivos = glob.glob("../data/dados_*.json")
arquivo = sorted(arquivos)[-1]

with open(arquivo, encoding="utf-8") as f:
    dados = json.load(f)

df = pd.DataFrame(dados)

df["first_seen"] = pd.to_datetime(df["first_seen"], errors="coerce")

fig = make_subplots(rows=2, cols=2)

# Países
if "country" in df.columns:
    contagem = df["country"].value_counts()
    fig.add_trace(go.Bar(x=contagem.index, y=contagem.values), row=1, col=1)

# Malware
if "malware" in df.columns:
    contagem = df["malware"].value_counts()
    fig.add_trace(go.Bar(x=contagem.index, y=contagem.values), row=1, col=2)

# Timeline
timeline = df.groupby(df["first_seen"].dt.date).size()
fig.add_trace(go.Scatter(x=timeline.index, y=timeline.values), row=2, col=1)

# Distribuição
fig.add_trace(go.Histogram(x=df[df.columns[0]]), row=2, col=2)

fig.update_layout(template="plotly_dark", title="Cyber Intelligence Dashboard")

fig.write_html("../outputs/dashboard.html")

print("Dashboard criado com sucesso!")