import os
import tkinter as tk
from tkinter import filedialog, messagebox
from analise import carregar_dados, kpis
from gerar_pdf import gerar_pdf
from graficos import grafico_vendas_produtos, grafico_faturamento_diario
from datetime import datetime

df = None

# -----------------------------
# Criação das pastas principais
# -----------------------------
pasta_base = os.path.join(os.path.expanduser("~"), "Downloads", "insights mensais")
pasta_graficos = os.path.join(pasta_base, "graficos")
pasta_relatorios = os.path.join(pasta_base, "relatorios")

for pasta in [pasta_base, pasta_graficos, pasta_relatorios]:
    os.makedirs(pasta, exist_ok=True)

# -----------------------------
# Funções
# -----------------------------
def carregar_arquivo():
    global df
    caminho = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx *.xls")])
    if caminho:
        df = carregar_dados(caminho)
        messagebox.showinfo("OK", "Arquivo carregado com sucesso!")

def gerar_relatorio_pdf():
    if df is None:
        messagebox.showwarning("Erro", "Nenhum arquivo carregado!")
        return

    # Calcula KPIs
    dados_kpis = kpis(df)

    # Gera caminhos completos para gráficos
    hoje = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    caminho_vendas = os.path.join(pasta_graficos, f"produtos_mais_vendidos_{hoje}.png")
    caminho_faturamento = os.path.join(pasta_graficos, f"faturamento_diario_{hoje}.png")

    # Gera gráficos e salva nos caminhos especificados
    grafico_vendas_produtos(df, salvar_png=True, caminho=caminho_vendas)
    grafico_faturamento_diario(df, salvar_png=True, caminho=caminho_faturamento)

    # Caminho do PDF
    nome_pdf = os.path.join(pasta_relatorios, f"relatorio_{hoje}.pdf")
    os.makedirs(os.path.dirname(nome_pdf), exist_ok=True)  # garante que a pasta existe

    # Gera o PDF
    gerar_pdf(df, dados_kpis, caminho_faturamento, caminho_vendas, nome_pdf)

    messagebox.showinfo("OK", f"PDF gerado com sucesso!\nArquivo salvo em:\n{nome_pdf}")

# -----------------------------
# Interface Tkinter
# -----------------------------
root = tk.Tk()
root.title("Sistema de Relatórios")
root.geometry("450x250")
root.resizable(False, False)
root.configure(bg="#f0f2f5")

frame = tk.Frame(root, bg="#f0f2f5")
frame.pack(expand=True)

btn_carregar = tk.Button(
    frame,
    text="📂 Carregar Arquivo Excel",
    command=carregar_arquivo,
    width=30,
    height=2,
    bg="#4caf50",
    fg="white",
    font=("Arial", 12, "bold"),
    relief="raised",
    bd=3
)
btn_carregar.pack(pady=15)

btn_pdf = tk.Button(
    frame,
    text="📄 Gerar Relatório PDF",
    command=gerar_relatorio_pdf,
    width=30,
    height=2,
    bg="#2196f3",
    fg="white",
    font=("Arial", 12, "bold"),
    relief="raised",
    bd=3
)
btn_pdf.pack(pady=15)

root.mainloop()
