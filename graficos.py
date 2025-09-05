import matplotlib.pyplot as plt
import os
from datetime import datetime
import pandas as pd

# Pasta base dentro de Downloads
pasta_base = os.path.join(os.path.expanduser("~"), "Downloads", "insights mensais")
pasta_graficos = os.path.join(pasta_base, "graficos")
os.makedirs(pasta_graficos, exist_ok=True)


def grafico_faturamento_diario(df, salvar_png=True, caminho=None):
    #Garantir que a coluna Data seja datetime
    df['Data'] = pd.to_datetime(df['Data'])

    #criar todas as datas do mês
    mes = df['Data'].dt.month.iloc[0]
    ano = df['Data'].dt.year.iloc[0]
    dias_mes = pd.date_range(start=f'{ano}-{mes:02d}-01', end=f'{ano}-{mes:02d}-31', freq='D')

    # Agrupar faturamento por dia e preencher 0 para dias sem vendas
    faturamento = df.groupby('Data')['Valor Total'].sum().reindex(dias_mes, fill_value=0)
    dias = faturamento.index.day
    valores = faturamento.values

    #definindo cores 
    cores = ['green' if v > 50 else 'orange' if 30 <= v <= 50 else 'red' for v in valores]

    plt.figure(figsize=(14, 6))
    plt.bar(dias, valores, color=cores)
    plt.title("Faturamento Diário")
    plt.xlabel("Dia do Mês")
    plt.ylabel("Valor (R$)")
    plt.xticks(dias)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()

    if salvar_png:
        if caminho is None:
            hoje = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            caminho = os.path.join(pasta_graficos, f"faturamento_diario_{hoje}.png")
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        plt.savefig(caminho, dpi=150)

    plt.close()
    return caminho


def grafico_vendas_produtos(df, salvar_png=True, caminho=None):
    ranking = df.groupby('Produto')['Quantidade'].sum().sort_values(ascending=False)
    produtos = ranking.index
    valores = ranking.values

    cores = ['green' if v > 30 else 'orange' if 15 <= v <= 30 else 'red' for v in valores]

    plt.figure(figsize=(10, 6))
    plt.bar(produtos, valores, color=cores)
    plt.title("Quantidade de bebidas vendidas")
    plt.xlabel("Bebidas")
    plt.ylabel("Quantidade")

    for i, v in enumerate(valores):
        plt.text(i, v + 0.3, str(v), ha='center', va='bottom')

    plt.tight_layout()

    if salvar_png:
        if caminho is None:
            hoje = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            caminho = os.path.join(pasta_graficos, f"produtos_mais_vendidos_{hoje}.png")
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        plt.savefig(caminho)

    plt.close()
    return caminho
