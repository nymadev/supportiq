import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="SupportIQ — Help Desk Analytics",
    page_icon="🎯",
    layout="wide"
)

@st.cache_data
def carregar_dados():
    df = pd.read_csv("data/raw/tickets.csv")
    df["data_abertura"] = pd.to_datetime(df["data_abertura"])
    df["mes"] = df["data_abertura"].dt.month
    df["hora"] = df["data_abertura"].dt.hour
    df["dia_semana"] = df["data_abertura"].dt.day_name()
    return df

df = carregar_dados()

st.title("🎯 SupportIQ — Help Desk Analytics")
st.markdown("Análise de tickets de suporte de TI · 2024")
st.divider()

# KPIs
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de Tickets", len(df))
col2.metric("SLA Cumprido", f"{df['sla_cumprido'].mean()*100:.1f}%")
col3.metric("Tempo Médio", f"{df['tempo_resolucao_h'].mean():.1f}h")
col4.metric("Satisfação Média", f"{df['satisfacao'].mean():.2f}/5")

st.divider()

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Tickets por Categoria")
    fig, ax = plt.subplots(figsize=(8, 4))
    ordem = df["categoria"].value_counts().index
    sns.countplot(data=df, y="categoria", order=ordem, color="#2563EB", ax=ax)
    ax.set_xlabel("Quantidade")
    ax.set_ylabel("")
    st.pyplot(fig)
    plt.close()

with col_b:
    st.subheader("SLA por Prioridade")
    sla = df.groupby("prioridade")["sla_cumprido"].mean().reset_index()
    sla["sla_cumprido"] = sla["sla_cumprido"] * 100
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.barplot(data=sla, x="prioridade", y="sla_cumprido",
                order=["Crítica", "Alta", "Média", "Baixa"],
                color="#2563EB", ax=ax)
    ax.set_ylabel("% Cumprimento")
    ax.set_xlabel("")
    ax.set_ylim(0, 110)
    st.pyplot(fig)
    plt.close()

st.subheader("Volume de Tickets por Hora do Dia")
fig, ax = plt.subplots(figsize=(12, 3))
df["hora"].value_counts().sort_index().plot(kind="bar", color="#2563EB", ax=ax)
ax.set_xlabel("Hora")
ax.set_ylabel("Quantidade")
st.pyplot(fig)
plt.close()

st.divider()
st.subheader("Filtrar Tickets")
categoria = st.selectbox("Categoria", ["Todas"] + list(df["categoria"].unique()))
if categoria != "Todas":
    df_filtrado = df[df["categoria"] == categoria]
else:
    df_filtrado = df
st.dataframe(df_filtrado[[
    "ticket_id", "data_abertura", "categoria",
    "prioridade", "agente", "tempo_resolucao_h", "sla_cumprido"
]].head(50), use_container_width=True)