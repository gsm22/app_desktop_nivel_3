import tkinter as tk
from tkinter import messagebox, ttk

class AppPrincipal:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        
        self.root.title("Sistema Barbearia - Desk App III (MVC Separado)")
        self.root.geometry("550x650")
        
        self.criar_menu_superior()
        
        self.painel_botoes = tk.Frame(self.root, pady=10)
        self.painel_botoes.pack(fill=tk.X)
        
        btn_estilo = {"font": ("Arial", 11, "bold"), "bg": "#007BFF", "fg": "white", "padx": 10, "pady": 5}
        
        tk.Button(self.painel_botoes, text="Clientes", command=self.mostrar_clientes, **btn_estilo).pack(side=tk.LEFT, expand=True, padx=5)
        tk.Button(self.painel_botoes, text="Barbeiros", command=self.mostrar_barbeiros, **btn_estilo).pack(side=tk.LEFT, expand=True, padx=5)
        tk.Button(self.painel_botoes, text="Novo Agendamento", command=self.mostrar_agendamento, **btn_estilo).pack(side=tk.LEFT, expand=True, padx=5)
        
        ttk.Separator(self.root, orient='horizontal').pack(fill='x', padx=10, pady=5)
        
        self.container = tk.Frame(self.root)
        self.container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.mostrar_home()

    def criar_menu_superior(self):
        barra_menu = tk.Menu(self.root)
        
        menu_cadastros = tk.Menu(barra_menu, tearoff=0)
        menu_cadastros.add_command(label="Clientes", command=self.mostrar_clientes)
        menu_cadastros.add_command(label="Barbeiros", command=self.mostrar_barbeiros)
        barra_menu.add_cascade(label="Cadastros", menu=menu_cadastros)
        
        menu_atendimentos = tk.Menu(barra_menu, tearoff=0)
        menu_atendimentos.add_command(label="Novo Agendamento", command=self.mostrar_agendamento)
        barra_menu.add_cascade(label="Atendimentos", menu=menu_atendimentos)
        
        menu_sistema = tk.Menu(barra_menu, tearoff=0)
        menu_sistema.add_command(label="Sair", command=self.root.quit)
        barra_menu.add_cascade(label="Sistema", menu=menu_sistema)
        
        self.root.config(menu=barra_menu)

    def limpar_tela(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def mostrar_home(self):
        self.limpar_tela()
        tk.Label(self.container, text="Bem-vindo ao Sistema (Nível 3)", font=("Arial", 18, "bold")).pack(pady=40)
        tk.Label(self.container, text="Os dados agora são salvos de forma permanente\nno banco de dados SQLite.\n\nArquitetura de Pastas MVC Aplicada.", justify="center", font=("Arial", 11)).pack()

    def mostrar_clientes(self):
        self.limpar_tela()
        tk.Label(self.container, text="Clientes Cadastrados", font=("Arial", 14, "bold")).pack(pady=10)
        lista = tk.Listbox(self.container, width=55, font=("Arial", 10))
        lista.pack(pady=10)
        
        # Chama o Controller para buscar os dados
        clientes = self.controller.listar_clientes()
        if not clientes:
            lista.insert(tk.END, " Nenhum cliente cadastrado ainda.")
        else:
            for nome, pontos in clientes:
                lista.insert(tk.END, f" Nome: {nome} | Pontos Fidelidade: {pontos}")

    def mostrar_barbeiros(self):
        self.limpar_tela()
        tk.Label(self.container, text="Equipe de Barbeiros", font=("Arial", 14, "bold")).pack(pady=10)
        lista = tk.Listbox(self.container, width=55, font=("Arial", 10))
        lista.pack(pady=10)
        
        barbeiros = self.controller.listar_barbeiros()
        for b_id, nome, telefone in barbeiros:
            lista.insert(tk.END, f" Nome: {nome} | Telefone: {telefone}")

    def mostrar_agendamento(self):
        self.limpar_tela()
        tk.Label(self.container, text="Novo Agendamento", font=("Arial", 14, "bold")).pack(pady=10)
        
        tk.Label(self.container, text="Nome do Cliente:", font=("Arial", 10, "bold")).pack(pady=(5,0))
        self.entry_cliente = tk.Entry(self.container, width=40, font=("Arial", 10))
        self.entry_cliente.pack(pady=5)
        
        tk.Label(self.container, text="Selecione o Barbeiro:", font=("Arial", 10, "bold")).pack(pady=(10,0))
        
        barbeiros = self.controller.listar_barbeiros()
        nomes_barbeiros = [b[1] for b in barbeiros]
        
        self.combo_barbeiro = ttk.Combobox(self.container, values=nomes_barbeiros, state="readonly", width=37, font=("Arial", 10))
        if nomes_barbeiros: 
            self.combo_barbeiro.current(0)
        self.combo_barbeiro.pack(pady=5)
        
        tk.Label(self.container, text="Serviço:", font=("Arial", 10, "bold")).pack(pady=(10,0))
        self.var_servico = tk.StringVar(value="corte")
        tk.Radiobutton(self.container, text="Corte Cabelo + Navalha (R$ 50)", variable=self.var_servico, value="corte", font=("Arial", 10)).pack()
        tk.Radiobutton(self.container, text="Barba + Toalha Quente (R$ 45)", variable=self.var_servico, value="barba", font=("Arial", 10)).pack()
        
        tk.Label(self.container, text="Pagamento:", font=("Arial", 10, "bold")).pack(pady=(10,0))
        self.var_pagamento = tk.StringVar(value="pix")
        tk.Radiobutton(self.container, text="PIX (5% Desconto)", variable=self.var_pagamento, value="pix", font=("Arial", 10)).pack()
        tk.Radiobutton(self.container, text="Cartão (Normal)", variable=self.var_pagamento, value="cartao", font=("Arial", 10)).pack()
        
        tk.Button(self.container, text="FINALIZAR ATENDIMENTO", bg="#28A745", fg="white", font=("Arial", 11, "bold"), width=30, command=self.tratar_agendamento).pack(pady=20)
        
        self.txt_recibo = tk.Text(self.container, height=10, width=55, font=("Courier", 9))
        self.txt_recibo.pack()

    def tratar_agendamento(self):
        nome_cliente = self.entry_cliente.get().strip()
        idx_barbeiro = self.combo_barbeiro.current()
        servico = self.var_servico.get()
        pagamento = self.var_pagamento.get()
        
        # Manda para o Controller fazer o trabalho pesado
        sucesso, mensagem = self.controller.processar_atendimento(nome_cliente, idx_barbeiro, servico, pagamento)
        
        if not sucesso:
            messagebox.showwarning("Aviso", mensagem)
        else:
            self.txt_recibo.delete(1.0, tk.END)
            self.txt_recibo.insert(tk.END, mensagem)