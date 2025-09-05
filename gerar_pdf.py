from fpdf import FPDF
from datetime import datetime
import os

class PDFRelatorio(FPDF):
    def header(self):
        # Cabeçalho
        self.set_font("Arial", "B", 14)
        self.set_text_color(0, 51, 102)
        self.cell(0, 10, "Relatório de Vendas", border=False, ln=True, align="C")
        self.ln(5)

    def footer(self):
        # Rodapé
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(100, 100, 100)
        data = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.cell(0, 10, f"Gerado em {data}", align="C")


def gerar_pdf(df, dados_kpis, caminho_faturamento, caminho_vendas, nome_arquivo):
    if df is None or dados_kpis is None:
        raise ValueError("Dados do DataFrame ou KPIs não fornecidos.")

    pdf = PDFRelatorio()
    pdf.add_page()

    # ---------------------
    # Título
    # ---------------------
    pdf.set_font("Arial", "B", 14)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, "Resumo dos KPIs", ln=True)
    pdf.ln(5)

    # ---------------------
    # Produtos mais e menos vendidos
    # ---------------------
    pdf.set_font("Arial", "B", 12)
    pdf.set_fill_color(0, 102, 204)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(95, 8, "Produto Mais Vendido", border=1, ln=0, align="C", fill=True)
    pdf.cell(95, 8, "Produto Menos Vendido", border=1, ln=1, align="C", fill=True)

    pdf.set_font("Arial", "", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.set_fill_color(224, 235, 255)
    pdf.cell(95, 8, f"{dados_kpis['produto_mais_vendido']} ({dados_kpis['quantidade_mais_vendida']} unidades)",
             border=1, ln=0, align="C", fill=True)
    pdf.cell(95, 8, f"{dados_kpis['produto_menos_vendido']} ({dados_kpis['quantidade_menos_vendida']} unidades)",
             border=1, ln=1, align="C", fill=True)
    pdf.ln(15)

    # ---------------------
    # Análise KPIs
    # ---------------------
    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8,
        f"O faturamento total da empresa foi de R${dados_kpis['faturamento_total']:.2f}.\n\n"
        f"A bebida mais vendida, {dados_kpis['produto_mais_vendido']}, apresentou alta demanda, indicando que vale a pena investir em mais quantidade e reavaliar o estoque para saber se ainda há bastante.\n\n"
        f"A bebida menos vendida, {dados_kpis['produto_menos_vendido']}, teve baixa saída, sendo recomendada a realização de promoções para não gerar perdas de estoque.\n\n"
        f"O cliente que mais gastou, {dados_kpis['nome_top_cliente']} (CPF: {dados_kpis['cpf_top']}), merece ser reconhecido com descontos ou benefícios, fortalecendo a fidelização."
    )
    pdf.ln(5)

    # ---------------------
    # Gráficos
    # ---------------------
    for titulo, caminho in [("Faturamento Diário", caminho_faturamento),
                            ("Produtos Mais Vendidos", caminho_vendas)]:
        if pdf.get_y() > 200:
            pdf.add_page()
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 8, titulo, ln=True, align="C")
        pdf.image(caminho, x=10, w=190)
        pdf.ln(10)

    # ---------------------
    # Conclusão
    # ---------------------
    if pdf.get_y() > 200:
        pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Conclusão", ln=True)
    pdf.set_font("Arial", "I", 12)
    conclusao = (
        f"Analisando o faturamento total, observamos que aproximadamente {dados_kpis['percentual_mais_vendido']:.2f}% "
        f"do faturamento veio do produto {dados_kpis['produto_mais_vendido']}, indicando que neste  mês foi a bebida mais forte da empresa.\n\n"
        "Observando os gráficos de faturamento diário e produtos mais vendidos, é possível identificar tendências de vendas "
        "ao longo do mês, permitindo um planejamento mais eficiente de estoque e ações comerciais.\n\n"
        "Em resumo, os dados indicam que concentrar esforços nos produtos mais vendidos, melhorar a visibilidade dos produtos "
        "menos vendidos e fidelizar clientes-chave pode gerar crescimento consistente do faturamento e otimizar o desempenho da empresa."
    )

    pdf.multi_cell(0, 8, conclusao)

    # ---------------------
    # Salvar PDF (garante que a pasta exista)
    # ---------------------
    os.makedirs(os.path.dirname(nome_arquivo), exist_ok=True)
    pdf.output(nome_arquivo)
    return nome_arquivo
