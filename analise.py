import pandas as pd

def carregar_dados(caminho_arquivo: str) -> pd.DataFrame:
    """Carrega o Excel e adiciona coluna Valor Total"""
    df = pd.read_excel(caminho_arquivo)
    df['Valor Total'] = df['Quantidade'] * df['Preço Unitário']
    return df

def kpis(df: pd.DataFrame) -> dict:
    """Calcula os principais KPIs"""
    dados = {}

    #Faturamento total
    dados['faturamento_total'] = df['Valor Total'].sum()

    # Produto mais vendido
    ranking_produto = df.groupby('Produto')['Quantidade'].sum()
    dados['produto_mais_vendido'] = ranking_produto.idxmax()
    dados['quantidade_mais_vendida'] = ranking_produto.max()
    #Produto menos vendido
    dados['produto_menos_vendido'] = ranking_produto.idxmin()
    dados['quantidade_menos_vendida'] = ranking_produto.min()

    #Percentual do faturamento do produto mais vendido
    faturamento_mais_vendido = df[df['Produto'] == dados['produto_mais_vendido']]['Valor Total'].sum()
    dados['percentual_mais_vendido'] = (faturamento_mais_vendido / dados['faturamento_total']) * 100


    #Cliente que mais gastou
    gasto_por_cliente = df.groupby('CPF Cliente')['Valor Total'].sum()
    cpf_top = gasto_por_cliente.idxmax()
    dados['valor_top_cliente'] = gasto_por_cliente.max()
    dados['nome_top_cliente'] = df.loc[df['CPF Cliente'] == cpf_top, 'Nome Cliente'].iloc[0]
    dados['cpf_top'] = cpf_top

    #Faturamento diário
    dados['faturamento_diario'] = df.groupby('Data')['Valor Total'].sum()

    return dados
