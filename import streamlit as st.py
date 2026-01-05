import streamlit as st
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# ===============================
# CONFIGURAÇÃO GERAL
# ===============================
st.set_page_config(
    page_title="Dashboard de Apostas",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===============================
# SEGURANÇA BÁSICA (LOGIN SIMPLES)
# ===============================
APP_PASSWORD = "1234"  # TROQUE EM PRODUÇÃO

if "auth" not in st.session_state:
    st.session_state.auth = False

if not st.session_state.auth:
    st.title("🔒 Acesso Restrito")
    senha = st.text_input("Digite a senha", type="password")
    if senha == APP_PASSWORD:
        st.session_state.auth = True
        st.experimental_rerun()
    else:
        st.stop()

# ===============================
# SIDEBAR (MONETIZAÇÃO)
# ===============================
with st.sidebar:
    st.markdown("## 📢 Patrocinado")
    st.image("https://via.placeholder.com/300x250")
    st.caption("Espaço para Google AdSense / Afiliados")

    st.markdown("---")
    st.markdown("## 📂 Dados")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

# ===============================
# DADOS (DEFAULT OU UPLOAD)
# ===============================
if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.DataFrame({
        "data": ["2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05"],
        "esporte": ["Futebol", "Basquete", "Tênis", "Futebol"],
        "mercado": ["Over 2.5", "Moneyline", "Handicap", "Under 2.5"],
        "odd": [1.85, 1.60, 2.10, 1.95],
        "stake": [50, 40, 30, 60],
        "resultado": ["win", "loss", "win", "loss"]
    })

# ===============================
# PRÉ-PROCESSAMENTO
# ===============================
df["data"] = pd.to_datetime(df["data"])
df["retorno"] = np.where(
    df["resultado"].str.lower() == "win",
    (df["odd"] - 1) * df["stake"],
    -df["stake"]
)

df = df.sort_values("data")
df["lucro_acumulado"] = df["retorno"].cumsum()

# ===============================
# FILTROS
# ===============================
st.title("📊 Dashboard de Apostas & Bets")

col_f1, col_f2 = st.columns(2)

with col_f1:
    esportes = st.multiselect(
        "Esporte",
        df["esporte"].unique(),
        default=df["esporte"].unique()
    )

with col_f2:
    mercados = st.multiselect(
        "Mercado",
        df["mercado"].unique(),
        default=df["mercado"].unique()
    )

df = df[
    (df["esporte"].isin(esportes)) &
    (df["mercado"].isin(mercados))
]

# ===============================
# KPIs
# ===============================
total_apostado = df["stake"].sum()
lucro = df["retorno"].sum()
roi = (lucro / total_apostado) * 100 if total_apostado > 0 else 0
taxa_acerto = (df["resultado"] == "win").mean() * 100

c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Total Apostado", f"R$ {total_apostado:.2f}")
c2.metric("📈 Lucro Líquido", f"R$ {lucro:.2f}")
c3.metric("📊 ROI", f"{roi:.2f}%")
c4.metric("🎯 Taxa de Acerto", f"{taxa_acerto:.1f}%")

# ===============================
# GRÁFICOS
# ===============================
st.subheader("📈 Evolução do Lucro")

fig1 = px.line(
    df,
    x="data",
    y="lucro_acumulado",
    markers=True
)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("📊 Resultado por Esporte")

fig2 = px.bar(
    df.groupby("esporte")["retorno"].sum().reset_index(),
    x="esporte",
    y="retorno"
)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("📉 Distribuição de Odds")

fig3 = px.histogram(
    df,
    x="odd",
    nbins=10
)
st.plotly_chart(fig3, use_container_width=True)

# ===============================
# TABELA INTERATIVA
# ===============================
st.subheader("📋 Histórico de Apostas")
st.dataframe(df, use_container_width=True)

# ===============================
# AVISO LEGAL
# ===============================
st.warning(
    "⚠️ Este sistema fornece apenas análise estatística e controle de dados. "
    "Não garante ganhos financeiros. Aposte com responsabilidade."
)

# ===============================
# ESTABILIDADE
# ===============================
st.caption(
    f"Última atualização: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
)
