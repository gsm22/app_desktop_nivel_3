import tkinter as tk
from services.AgendamentoController import AgendamentoController
from interface.app import AppPrincipal

def run_app():
    print('Aplicativo Barbearia Iniciado')
    
    # 1. Inicia o Controle e Banco de Dados
    controller = AgendamentoController()
    
    # 2. Inicia a Interface Gráfica
    janela_raiz = tk.Tk()
    app = AppPrincipal(janela_raiz, controller)
    
    # 3. Mantém a janela aberta
    janela_raiz.mainloop()

if __name__ == '__main__':
    run_app()