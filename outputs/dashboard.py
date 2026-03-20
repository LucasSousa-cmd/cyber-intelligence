import pandas as pd
import json
import glob
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ===== CARREGAR DADOS =====
arquivos = glob.glob("dados_*.json")
arquivo = sorted(arquivos)[-1]

with open(arquivo, encoding="utf-8") as f:
    dados = json.load(f)

df = pd.DataFrame(dados)

df["first_seen"] = pd.to_datetime(df["first_seen"], errors="coerce")

# ===== KPIs =====
total = len(df)
paises = df["country"].nunique() if "country" in df.columns else 0
malwares = df["malware"].nunique() if "malware" in df.columns else 0

# ===== SUBPLOTS =====
fig = make_subplots(
    rows=3, cols=2,
    specs=[
        [{"colspan": 2}, None],
        [{}, {}],
        [{}, {}]
    ],
    subplot_titles=(
        "📊 Indicadores Gerais",
        "🌍 Ataques por País",
        "🦠 Tipos de Malware",
        "⏳ Timeline",
        "📈 Distribuição"
    )
)

# ===== KPIs (TEXTO GRANDE) =====
fig.add_trace(
    go.Indicator(
        mode="number",
        value=total,
        title={"text": "Total de Registros"}
    ),
    row=1, col=1
)

# ===== PAÍSES =====
if "country" in df.columns:
    contagem = df["country"].value_counts()

    fig.add_trace(
        go.Bar(x=contagem.index, y=contagem.values),
        row=2, col=1
    )

# ===== MALWARE =====
if "malware" in df.columns:
    contagem = df["malware"].value_counts()

    fig.add_trace(
        go.Bar(x=contagem.index, y=contagem.values),
        row=2, col=2
    )

# ===== TIMELINE =====
timeline = df.groupby(df["first_seen"].dt.date).size()

fig.add_trace(
    go.Scatter(x=timeline.index, y=timeline.values, mode="lines+markers"),
    row=3, col=1
)

# ===== DISTRIBUIÇÃO =====
fig.add_trace(
    go.Histogram(x=df[df.columns[0]]),
    row=3, col=2
)

# ===== ESTILO PROFISSIONAL =====
fig.update_layout(
    template="plotly_dark",
    height=900,
    title="🛡️ Cyber Threat Intelligence Report",
    title_x=0.5
)

fig.write_html("dashboard.html")

print("Dashboard profissional criado!")

# ===== ALERTA =====
if len(df) > 10:
    print("⚠️ Aumento de atividade detectado")