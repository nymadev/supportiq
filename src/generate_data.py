import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

random.seed(42)
np.random.seed(42)

categorias = [
    "Acesso ao Sistema", "Falha de Hardware", "Rede/Conectividade",
    "Software/Aplicativo", "E-mail", "Impressora", "VPN", "Backup"
]

prioridades = ["Baixa", "Média", "Alta", "Crítica"]
status = ["Resolvido", "Resolvido", "Resolvido", "Aberto", "Em Andamento"]
agentes = ["Carlos Silva", "Ana Souza", "Pedro Lima", "Amyn Luka", "Julia Mendes"]
turnos = ["Manhã", "Tarde", "Noite"]

def gerar_tickets(n=500):
    tickets = []
    data_inicio = datetime(2024, 1, 1)

    for i in range(1, n + 1):
        abertura = data_inicio + timedelta(
            days=random.randint(0, 364),
            hours=random.randint(8, 18),
            minutes=random.randint(0, 59)
        )
        
        prioridade = random.choices(
            prioridades, weights=[40, 35, 20, 5]
        )[0]
        
        sla = {"Baixa": 72, "Média": 24, "Alta": 8, "Crítica": 2}[prioridade]
        tempo_resolucao = random.gauss(sla * 0.8, sla * 0.3)
        tempo_resolucao = max(0.5, tempo_resolucao)
        
        fechamento = abertura + timedelta(hours=tempo_resolucao)
        sla_cumprido = tempo_resolucao <= sla

        tickets.append({
            "ticket_id": f"TKT-{i:04d}",
            "data_abertura": abertura.strftime("%Y-%m-%d %H:%M"),
            "data_fechamento": fechamento.strftime("%Y-%m-%d %H:%M") if random.random() > 0.1 else None,
            "categoria": random.choice(categorias),
            "prioridade": prioridade,
            "status": random.choice(status),
            "agente": random.choice(agentes),
            "turno": random.choice(turnos),
            "tempo_resolucao_h": round(tempo_resolucao, 2),
            "sla_cumprido": sla_cumprido,
            "satisfacao": random.randint(1, 5) if random.random() > 0.2 else None
        })

    return pd.DataFrame(tickets)

if __name__ == "__main__":
    df = gerar_tickets(500)
    df.to_csv("data/raw/tickets.csv", index=False)
    print(f"Dataset gerado: {len(df)} tickets")
    print(df.head())