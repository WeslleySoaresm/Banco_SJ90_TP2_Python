from tabulate import tabulate

# Dicionário inicial de clientes
clientes = { 
    501: {"nome": "Ana Costa", "cidade": "Rio de Janeiro", "saldo": 1250.75},
    502: {"nome": "Bruno Lima", "cidade": "São Paulo", "saldo": 980.40},
    503: {"nome": "Carla Nunes", "cidade": "Belo Horizonte", "saldo": 870.30},
    504: {"nome": "Diego Santos", "cidade": "Curitiba", "saldo": 10.00},
    505: {"nome": "Elaine Martins", "cidade": "Recife", "saldo": 1530.25}
}


#Função para atualizar clientes
def atualizar_clientes(clientes, id, nome, cidade, saldo): 
    """ Atualiza ou adiciona um cliente no dicionário."""
    if saldo < 0: # Remover cliente se saldo for negativo
       if id in clientes: # Verifica se o cliente existe
           del clientes[id] # Remove o cliente do dicionário
           print(f"Cliente {id} removido devido a saldo negativo.")
       else:
           print(f"Cliente {id} não encontrado para remoção.")
    else:
        if id in clientes: # Atualiza cliente existente
            clientes[id] = {"nome": nome, "cidade": cidade, "saldo": saldo}
            print(f"Cliente {id} atualizado.")
        else:
            clientes[id] = {"nome": nome, "cidade": cidade, "saldo": saldo}
            print(f"Cliente {id} adicionado.")
        
    return clientes


#Função para imprimir a lista final de clientes
def lista_final_clientes(clientes):
    """ Imprime a lista final de clientes em formato tabulado."""
    print("\n📋 Lista final de clientes:")
    print(tabulate([[id, dados['nome'], dados['cidade'], f"R$ {dados['saldo']:.2f}"] for id, dados in clientes.items()], headers=["ID", "Nome", "Cidade", "Saldo"], tablefmt="grid"))