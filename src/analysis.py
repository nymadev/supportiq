import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("data/raw/tickets.csv")

os.makedirs("data/processed", exist_ok=True)
os.makedirs("docs/charts", exist_ok=True)

df["data_abertura"] = pd.to_datetime(df["data_abertura"])
df["mes"] = df["data_abertura"].dt.month_name()
df["dia_semana"] = df["data_abertura"].dt.day_name()
df["hora"] = df["data_abertura"].dt.hour

sns.set_theme(style="whitegrid")
cores = "#2563EB"

# 1. Tickets por categoria
plt.figure(figsize=(10, 5))
ordem = df["categoria"].value_counts().index
sns.countplot(data=df, y="categoria", order=ordem, color=cores)
plt.title("Tickets por Categoria", fontsize=14, fontweight="bold")
plt.xlabel("Quantidade")
plt.ylabel("")
plt.tight_layout()
plt.savefig("docs/charts/tickets_por_categoria.png", dpi=150)
plt.close()

# 2. Cumprimento de SLA por prioridade
sla = df.groupby("prioridade")["sla_cumprido"].mean().reset_index()
sla["sla_cumprido"] = sla["sla_cumprido"] * 100
plt.figure(figsize=(8, 5))
sns.barplot(data=sla, x="prioridade", y="sla_cumprido",
            order=["Crítica", "Alta", "Média", "Baixa"], color=cores)
plt.title("% SLA Cumprido por Prioridade", fontsize=14, fontweight="bold")
plt.xlabel("")
plt.ylabel("% Cumprimento")
plt.ylim(0, 110)
plt.tight_layout()
plt.savefig("docs/charts/sla_por_prioridade.png", dpi=150)
plt.close()

# 3. Volume por hora do dia
plt.figure(figsize=(10, 5))
df["hora"].value_counts().sort_index().plot(kind="bar", color=cores)
plt.title("Volume de Tickets por Hora do Dia", fontsize=14, fontweight="bold")
plt.xlabel("Hora")
plt.ylabel("Quantidade")
plt.tight_layout()
plt.savefig("docs/charts/volume_por_hora.png", dpi=150)
plt.close()

# 4. Resumo executivo
print("\n===== RESUMO EXECUTIVO =====")
print(f"Total de tickets: {len(df)}")
print(f"SLA geral cumprido: {df['sla_cumprido'].mean()*100:.1f}%")
print(f"Tempo médio de resolução: {df['tempo_resolucao_h'].mean():.1f}h")
print(f"Satisfação média: {df['satisfacao'].mean():.2f}/5")
print(f"\nTop 3 categorias:")
print(df["categoria"].value_counts().head(3).to_string())
print("\nGráficos salvos em docs/charts/")