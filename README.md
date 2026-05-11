# 🎯 SupportIQ — Help Desk Analytics

Dashboard de análise de tickets de suporte de TI com Python, Pandas e Streamlit.

## 📊 Sobre o Projeto

Análise completa de 500 tickets de suporte com foco em:
- Cumprimento de SLA por prioridade
- Categorias com maior volume de chamados
- Padrões de horário de pico
- Satisfação do usuário

## 🚀 Tecnologias

- Python 3.14
- Pandas — manipulação de dados
- Matplotlib / Seaborn — visualizações
- Streamlit — dashboard interativo

## ▶️ Como Executar

```bash
# Clone o repositório
git clone git@github.com:nymadev/supportiq.git
cd supportiq

# Crie o ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Gere o dataset
python src/generate_data.py

# Rode o dashboard
streamlit run src/dashboard.py
```

## 📈 Resultados

- 500 tickets analisados
- SLA geral: 75.8% de cumprimento
- Tempo médio de resolução: 29.9h
- Satisfação média: 3.03/5

## 👤 Autor

**Amyn Luka** — [LinkedIn](https://linkedin.com/in/nymadev) · [GitHub](https://github.com/nymadev)