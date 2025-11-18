 
import time
import datetime
from Ingestao.contas import *
from processamento.validacao import *
from collections import Counter
# Estruturas iniciais
sensores_lista = [("S1", 34), ("S2", 36), ("S3", 37), ("S4", 38)]
sensores_dict = {"S1": 34, "S2": 36, "S3": 37, "S4": 38}
historico = []
# Função para calcular tempo médio
def tempo_medio(valores):
    """ Calcula o tempo médio de uma lista de valores. """  
    historico.append(f"{datetime.datetime.now()} - Calcula o tempo médio de uma lista de valores gerado")
    return sum(valores) / len(valores)

# -----------------------------
# Teste com LISTA
# -----------------------------
def teste_lista():
    """ teste de busca em lista. """
    tempos_lista = []
    for _ in range(10000):
        inicio = time.perf_counter()
        # Busca linear: percorre a lista até achar "S3"
        for chave, valor in sensores_lista:
            if chave == "S3":
                resultado = valor
                break
        fim = time.perf_counter()
        tempos_lista.append(fim - inicio)
    historico.append(f"{datetime.datetime.now()} - Teste de lista gerado")
    return tempos_lista

# -----------------------------
# Teste com DICIONÁRIO
# -----------------------------
def teste_dict():
    """ Teste de busca em dicionário. """
    tempos_dict = []
    for _ in range(10000):
        inicio = time.perf_counter()
        # Busca direta: acesso por chave
        resultado = sensores_dict["S3"]
        fim = time.perf_counter()
        tempos_dict.append(fim - inicio)
    historico.append(f"{datetime.datetime.now()} - Teste de dict gerado")
    return tempos_dict

# Função para converter lista de contas em dicionário
def lista_dicionario_contas(contas):
    """ Converte uma lista de tuplas de contas em um dicionário. """
    dict_contas = {}
    for conta in contas:
        numero, nome, saldo = conta
        dict_contas[numero] = {"nome": nome, "saldo": saldo}
        historico.append(f"{datetime.datetime.now()} - Convertido lista para dicionário")
    return dict_contas
print(tabulate.tabulate(lista_dicionario_contas(contas).items(), headers=["Número da Conta", "Nome", "Saldo"], tablefmt="grid"))

# Funções para validação de CPFs
def cpfs_unicos(cpfs):
    """Remove CPFs duplicados de uma lista."""
    historico.append(f"{datetime.datetime.now()} - CPFS duplicado removido gerado")
    return list(set(cpfs))


def cpfs_repetidos(cpfs):
    """Retorna uma lista de CPFs que estão repetidos na lista original."""
    vistos = set()
    repetidos = set()
    for cpf in cpfs:
        if cpf in vistos:
            repetidos.add(cpf)
        else:
            vistos.add(cpf)
        historico.append(f"{datetime.datetime.now()} - CPFS repedito na lista original gerado")
    return list(repetidos)

# -----------------------------
# Funções de operações de conjunto
# -----------------------------

def clientes_credito_invest():
    """Clientes que estão em Crédito Rápido e Invest Plus"""
    historico.append(f"{datetime.datetime.now()} - Clientes que estão em Crédito Rápido e Invest Plus gerado")
    return campanha_credito_rapido.intersection(campanha_invest_plus)

def clientes_credito_cashback():
    """Clientes que estão em Crédito Rápido e Cashback Fidelidade"""
    historico.append(f"{datetime.datetime.now()} - Clientes que estão em Crédito Rápido e Cashback Fidelidade gerado")
    return campanha_credito_rapido.intersection(campanha_cashback_fidelidade)

def clientes_invest_cashback():
    """Clientes que estão em Invest Plus e Cashback Fidelidade"""
    historico.append(f"{datetime.datetime.now()} - Clientes que estão em Invest Plus e Cashback Fidelidade gerado")
    return campanha_invest_plus.intersection(campanha_cashback_fidelidade)


def uniao_campanhas():
    """União de todos os clientes das campanhas"""
    todos_clientes = campanha_credito_rapido.union(campanha_invest_plus).union(campanha_cashback_fidelidade)
    print(f"Total de clientes em todas as campanhas: {len(todos_clientes)}")
    historico.append(f"{datetime.datetime.now()} - União de todos os clientes das campanhas gerado")
    return todos_clientes

def cliente_exclusivo_de_cada_campanha():
    """Clientes exclusivos de cada campanha"""
    exclusivo_credito = campanha_credito_rapido - campanha_invest_plus - campanha_cashback_fidelidade
    exclusivo_invest = campanha_invest_plus - campanha_credito_rapido - campanha_cashback_fidelidade
    exclusivo_cashback = campanha_cashback_fidelidade - campanha_credito_rapido - campanha_invest_plus
    print("\n📢 Relatório de Campanhas")
    print("Exclusivos Crédito Rápido:", exclusivo_credito)
    print("Exclusivos Invest Plus:", exclusivo_invest)
    print("Exclusivos Cashback Fidelidade:", exclusivo_cashback)
    historico.append(f"{datetime.datetime.now()} - Clientes exclusivos de cada campanha gerado")
    return exclusivo_credito, exclusivo_invest, exclusivo_cashback

def clientes_em_todas_as_tres_campanhas():
    """Clientes que aparecem em todas as três campanhas"""
    cliente_em_todas_campanha = campanha_credito_rapido.intersection(campanha_invest_plus).intersection(campanha_cashback_fidelidade)
    print("Clientes em todas as três campanhas:", cliente_em_todas_campanha)
    historico.append(f"{datetime.datetime.now()} - Clientes que aparecem em todas as três campanhas gerado")
    return cliente_em_todas_campanha

def clientes_em_duas_campanhas():
    """Clientes que aparecem em pelo menos duas campanhas"""
    historico.append(f"{datetime.datetime.now()} - Clientes que aparecem em pelo menos duas campanhas gerado")
    return (
        clientes_credito_invest()
        .union(clientes_credito_cashback())
        .union(clientes_invest_cashback())
    )



def remover_inativas(contas, limite):
    """
    Remove diretamente do dicionário 'contas' todas as chaves cujo valor
    (meses inativos) seja maior que o limite informado.
    Armazena os códigos removidos em uma lista chamada 'removidas'.
    Retorna o dicionário atualizado e imprime relatório.
    """
    
    # Lista para armazenar os códigos removidos
    removidas = []
    
    # Percorre uma cópia das chaves para evitar erro de modificação durante o loop
    for codigo, meses in list(contas.items()):
        if meses > limite:
            removidas.append(codigo)
            del contas[codigo]  # remove diretamente do dicionário original
    
    # Relatório
    print(f"Contas removidas: {removidas}")
    print(f"Contas restantes: {contas}")
    historico.append(f"{datetime.datetime.now()} - remove contas inativas e retorna atulizado gerado")
    return contas, removidas



def sair():
    print("\n📜 Histórico de ações:")
    for acao in historico:
        print(acao)
    # Salva histórico em arquivo
    with open("historico_sj90.log", "w", encoding="utf-8") as f:
        for acao in historico:
            f.write(acao + "\n")
    print("✅ Histórico salvo em historico_sj90.log")
    exit()