import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from docx import Document
import markdown
from htmldocx import HtmlToDocx
import os

class ConversorMarkdownApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor Markdown para DOCX")
        self.root.geometry("600x250")
        self.root.resizable(False, False)

        # Variáveis para armazenar os caminhos dos arquivos
        self.caminho_entrada = tk.StringVar()
        self.caminho_saida = tk.StringVar()

        self.criar_interface()

    def criar_interface(self):
        # --- Frame de Seleção de Entrada (Markdown) ---
        frame_entrada = tk.LabelFrame(self.root, text="1. Selecione o arquivo Markdown (.md)", padx=10, pady=10)
        frame_entrada.pack(fill="x", padx=10, pady=5)

        entry_entrada = tk.Entry(frame_entrada, textvariable=self.caminho_entrada, width=50)
        entry_entrada.pack(side="left", expand=True, fill="x", padx=(0, 10))

        btn_buscar_entrada = tk.Button(frame_entrada, text="Abrir", command=self.selecionar_arquivo_entrada)
        btn_buscar_entrada.pack(side="right")

        # --- Frame de Seleção de Saída (Word) ---
        frame_saida = tk.LabelFrame(self.root, text="2. Escolha onde salvar (.docx)", padx=10, pady=10)
        frame_saida.pack(fill="x", padx=10, pady=5)

        entry_saida = tk.Entry(frame_saida, textvariable=self.caminho_saida, width=50)
        entry_saida.pack(side="left", expand=True, fill="x", padx=(0, 10))

        btn_buscar_saida = tk.Button(frame_saida, text="Salvar Como", command=self.selecionar_arquivo_saida)
        btn_buscar_saida.pack(side="right")

        # --- Botão de Converter ---
        frame_acao = tk.Frame(self.root, pady=20)
        frame_acao.pack()

        self.btn_converter = tk.Button(frame_acao, text="Converter", command=self.converter, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=15)
        self.btn_converter.pack()

        # --- Barra de Status ---
        self.status_var = tk.StringVar()
        self.status_var.set("Aguardando seleção...")
        status_bar = tk.Label(self.root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def selecionar_arquivo_entrada(self):
        """Abre diálogo para selecionar o arquivo .md"""
        caminho = filedialog.askopenfilename(
            title="Selecione o arquivo Markdown",
            filetypes=[("Arquivos Markdown", "*.md"), ("Todos os arquivos", "*.*")]
        )
        if caminho:
            self.caminho_entrada.set(caminho)
            # Sugere automaticamente o nome do arquivo de saída
            nome_base = os.path.splitext(caminho)[0]
            self.caminho_saida.set(f"{nome_base}.docx")
            self.status_var.set(f"Arquivo carregado: {os.path.basename(caminho)}")

    def selecionar_arquivo_saida(self):
        """Abre diálogo para escolher onde salvar o .docx"""
        caminho = filedialog.asksaveasfilename(
            title="Salvar arquivo Word",
            defaultextension=".docx",
            filetypes=[("Documento Word", "*.docx"), ("Todos os arquivos", "*.*")]
        )
        if caminho:
            self.caminho_saida.set(caminho)

    def converter(self):
        """Executa a lógica de conversão"""
        entrada = self.caminho_entrada.get()
        saida = self.caminho_saida.get()

        # Validação básica
        if not entrada:
            messagebox.showwarning("Aviso", "Por favor, selecione um arquivo de entrada (.md).")
            return
        if not saida:
            messagebox.showwarning("Aviso", "Por favor, defina o local de saída (.docx).")
            return

        try:
            self.status_var.set("Convertendo... aguarde.")
            self.root.update_idletasks() # Força a atualização da UI

            # 1. Ler o conteúdo Markdown
            with open(entrada, 'r', encoding='utf-8') as f:
                texto_md = f.read()

            # 2. Converter Markdown para HTML
            # Usamos extensões importantes: 'tables' (tabelas) e 'fenced_code' (blocos de código ``` )
            html_content = markdown.markdown(texto_md, extensions=['tables', 'fenced_code'])

            # 3. Inicializar o documento DOCX e o conversor
            doc = Document()
            
            # Instanciar o conversor HTML para DOCX
            html_converter = HtmlToDocx()
            
            # Opcional: Configurações adicionais do conversor
            # html_converter.ignore_tables_without_headers = True 

            # 4. Parsear o HTML para o objeto DOCX
            html_converter.add_html_to_document(html_content, doc)

            # 5. Salvar o arquivo
            doc.save(saida)

            self.status_var.set("Conversão concluída com sucesso!")
            messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{saida}")

        except FileNotFoundError:
            self.status_var.set("Erro: Arquivo não encontrado.")
            messagebox.showerror("Erro", "O arquivo de origem não foi encontrado.")
        except Exception as e:
            self.status_var.set("Erro na conversão.")
            messagebox.showerror("Erro", f"Ocorreu um erro inesperado:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ConversorMarkdownApp(root)
    root.mainloop()