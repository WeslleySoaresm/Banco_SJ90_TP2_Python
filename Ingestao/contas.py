import tabulate



# Conjuntos de campanhas
campanha_credito_rapido = {
    1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1010, 1012
}

campanha_invest_plus = {
    1005, 1006, 1009, 1010, 1011, 1012, 1013, 1014
}

campanha_cashback_fidelidade = {
    1001, 1003, 1005, 1011, 1015, 1016, 1017, 1018
}

# Dicionário de contas inativas com número de dias inativas
contas_inativas = {
    "C101": 5,
    "C102": 13,
    "C103": 8,
    "C104": 15,
    "C105": 3,
    "C106": 24,
    "C107": 11
}


# Lista de contas
contas = [
    ("001-RJ", "Ana Costa", 1250.75),
    ("001-RJ", "Bruno Lima", 980.40),
    ("002-SP", "Carla Nunes", 870.30),
    ("002-SP", "Daniel Souza", 1150.10)
]

# Lista inicial de CPFs importados
cpfs_importados = [
    "12345678900", "98765432100", "11122233344", "55566677788",
    "12345678900", "98765432100", "22233344455", "33344455566",
    "44455566677", "55566677788", "66677788899", "77788899900",
    "88899900011", "99900011122", "11122233344", "12312312312",
    "23423423423", "34534534534", "45645645645", "56756756756",
    "67867867867", "78978978978", "89089089089", "90190190190",
    "98765432100", "55566677788", "44455566677", "44455566677"
]


# Função para converter lista de contas em dicionário
def lista_dicionario_contas(contas):
    dict_contas = {}
    for conta in contas:
        numero, nome, saldo = conta
        dict_contas[numero] = {"nome": nome, "saldo": saldo}
    return dict_contas
print(tabulate.tabulate(lista_dicionario_contas(contas).items(), headers=["Número da Conta", "Nome", "Saldo"], tablefmt="grid"))