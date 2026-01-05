import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.express as px
from datetime import datetime

# ---------------- CONFIG GERAL ----------------
st.set_page_config(
    page_title="Live Bets Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CSS MODERNO ----------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.metric-box {
    background-color: #1c1f26;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
}
.ad-box {
    background-color: #111;
    border: 2px dashed #444;
    padding: 25px;
    text-align: center;
    border-radius: 12px;
    color: #888;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎯 Live Bets")
st.sidebar.markdown("Plataforma de estatísticas em tempo real")

refresh_rate = st.sidebar.slider(
    "Atualização (segundos)", 2, 15, 5
)

st.sidebar.markdown("---")
st.sidebar.markdown("🔒 Dados simulados")
st.sidebar.markdown("Pronto para API real")

# ---------------- FUNÇÃO DE DADOS SIMULADOS ----------------
def gerar_dados():
    jogos = [
        "Flamengo x Palmeiras",
        "Corinthians x São Paulo",
        "Real Madrid x Barcelona",
        "Manchester City x Arsenal",
        "PSG x Bayern"
    ]

    data = []
    for jogo in jogos:
        odd_home = round(np.random.uniform(1.3, 3.5), 2)
        odd_draw = round(np.random.uniform(2.8, 4.5), 2)
        odd_away = round(np.random.uniform(1.3, 3.8), 2)

        data.append({
            "Jogo": jogo,
            "Odd Casa": odd_home,
            "Empate": odd_draw,
            "Odd Fora": odd_away,
            "Volume Apostado (R$)": np.random.randint(50_000, 500_000),
            "Atualizado": datetime.now().strftime("%H:%M:%S")
        })

    return pd.DataFrame(data)

# ---------------- HEADER ----------------
st.title("📊 Estatísticas de Apostas ao Vivo")
st.caption("Odds, volume e variações em tempo quase real")

# ---------------- LOOP DE ATUALIZAÇÃO ----------------
placeholder = st.empty()

while True:
    df = gerar_dados()

    with placeholder.container():

        # -------- MÉTRICAS --------
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Jogos ao Vivo", len(df))
        col2.metric("Volume Total (R$)", f"{df['Volume Apostado (R$)'].sum():,.0f}")
        col3.metric("Odd Média Casa", round(df["Odd Casa"].mean(), 2))
        col4.metric("Odd Média Fora", round(df["Odd Fora"].mean(), 2))

        st.markdown("---")

        # -------- TABELA --------
        st.subheader("🎲 Jogos e Odds")
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        # -------- GRÁFICO --------
        fig = px.bar(
            df,
            x="Jogo",
            y="Volume Apostado (R$)",
            color="Jogo",
            title="Volume Apostado por Jogo"
        )

        fig.update_layout(
            plot_bgcolor="#0e1117",
            paper_bgcolor="#0e1117",
            font_color="white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        # -------- ANÚNCIOS --------
        col_ad1, col_ad2 = st.columns(2)

        with col_ad1:
            st.markdown("""
            <div class="ad-box">
                📢 Espaço para anúncio<br>
                Google AdSense / Afiliados<br>
                728x90
            </div>
            """, unsafe_allow_html=True)

        with col_ad2:
            st.markdown("""
            <div class="ad-box">
                📢 Espaço para anúncio<br>
                Casas de apostas<br>
                CPA / RevShare
            </div>
            """, unsafe_allow_html=True)

    time.sleep(refresh_rate)
