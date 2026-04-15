import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

# Config de l'app
st.set_page_config(page_title="Trading IA Pro", layout="wide")
st.title("🚀 Mon IA de Trading en Direct")

# Menu de choix
with st.sidebar:
    st.header("Configuration")
        crypto = st.selectbox("Actif", ["BTC-USD", "ETH-USD", "SOL-USD"])
            vitesse = st.selectbox("Intervalle", ["1m", "5m", "15m", "1h"])

            # Récupération des données
            data = yf.download(crypto, period="1d", interval=vitesse)

            if not data.empty:
                # Calcul du signal
                    dernier = data['Close'].iloc[-1]
                        avant = data['Close'].iloc[-2]
                            diff = dernier - avant

                                c1, c2 = st.columns(2)
                                    c1.metric("Prix Actuel", f"{dernier:.2f} $", f"{diff:.2f} $")
                                        
                                            with c2:
                                                    if diff > 0:
                                                                st.success("🔥 SIGNAL PRO : ACHAT")
                                                                        else:
                                                                                    st.error("📉 SIGNAL PRO : VENTE / ATTENTE")

                                                                                        # Graphique
                                                                                            fig = go.Figure(data=[go.Candlestick(x=data.index,
                                                                                                                open=data['Open'], high=data['High'],
                                                                                                                                    low=data['Low'], close=data['Close'])])
                                                                                                                                        fig.update_layout(template="plotly_dark", height=500)
                                                                                                                                            st.plotly_chart(fig, use_container_width=True)
                                                                                                                                            else:
                                                                                                                                                st.info("Connexion aux marchés en cours...")
                                                                