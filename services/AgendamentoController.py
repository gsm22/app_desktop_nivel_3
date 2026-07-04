from datetime import datetime
from models.BancoDeDados import BancoDeDados
from models.Negocio import CorteCabelo, TratamentoBarba, PagamentoPix, PagamentoCartao, StatusAgendamento

class AgendamentoController:
    def __init__(self):
        self.db = BancoDeDados()

    def listar_clientes(self):
        return self.db.listar_clientes()

    def listar_barbeiros(self):
        return self.db.listar_barbeiros()

    def processar_atendimento(self, nome_cliente, idx_barbeiro, tipo_servico, tipo_pagamento):
        barbeiros = self.listar_barbeiros()
        
        if not nome_cliente:
            return False, "Por favor, digite o nome do cliente!"
        if idx_barbeiro == -1:
            return False, "Selecione um barbeiro!"
            
        nome_barbeiro = barbeiros[idx_barbeiro][1]
        
        # Aplica Regras
        servico = CorteCabelo(usa_navalha=True) if tipo_servico == "corte" else TratamentoBarba(toalha_quente=True)
        pagamento = PagamentoPix() if tipo_pagamento == "pix" else PagamentoCartao()
        
        valor_original = servico.calcular_preco()
        valor_final = pagamento.processar_pagamento(valor_original)
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        
        # Salva no DB
        dados_cliente = self.db.obter_ou_criar_cliente(nome_cliente)
        novos_pontos = dados_cliente["pontos"] + 10
        self.db.atualizar_pontos_cliente(dados_cliente["id"], novos_pontos)
        self.db.salvar_agendamento(dados_cliente["nome"], nome_barbeiro, servico.descricao, valor_final, data_hora, StatusAgendamento.CONCLUIDO.value)
        
        # Gera Recibo
        recibo = (
            f"\n{'='*30}\nRECIBO DE ATENDIMENTO\n{'='*30}\n"
            f"Data: {data_hora}\n"
            f"Cliente: {dados_cliente['nome']}\n"
            f"Barbeiro: {nome_barbeiro}\n"
            f"Serviço: {servico.descricao}\n"
            f"Valor Final: R$ {valor_final:.2f}\n"
            f"Status: {StatusAgendamento.CONCLUIDO.value}\n"
            f"\n* BÔNUS: Cliente ganhou 10 pontos!\n(Total acumulado: {novos_pontos})\n"
            f"{'='*30}"
        )
        return True, recibo