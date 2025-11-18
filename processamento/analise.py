import json
import datetime
import pandas as pd
from Ingestao.transacoes import *
from processamento.validacao import *


def gerenciar_arquivo(dados=None, nome_arquivo="extrato.txt", tipo="txt", modo="w"):
    """
    Função única para criar (gravar) e ler arquivos TXT ou JSON.
    - dados: dicionário ou texto a ser gravado (se modo="w")
    - nome_arquivo: nome do arquivo
    - tipo: 'txt' ou 'json'
    - modo: 'w' para gravar, 'r' para ler
    """
    
    if modo == "w":  # Gravar
        if tipo == "txt":
            with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
                for cliente, movimentacoes in dados.items():
                    linha = f"Cliente: {cliente} | Transações: {movimentacoes}\n"
                    arquivo.write(linha)
        elif tipo == "json":
            with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
                json.dump(dados, arquivo, ensure_ascii=False, indent=4)
    
    elif modo == "r":  # Ler
        if tipo == "txt":
            with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read()
                print("\n📄 Conteúdo do TXT:")
                print(conteudo)
        elif tipo == "json":
            with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
                conteudo = json.load(arquivo)
                print("\n📄 Conteúdo do JSON:")
                print(conteudo)
            historico.append(f"{datetime.datetime.now()} - Função única para criar (gravar) e ler arquivos TXT ou JSON gerado")
            return conteudo





def filtrar_clientes_premium(arquivo_entrada="clientes_sj90.json", arquivo_saida="clientes_premium.json"):
    """
    Filtra clientes com saldo > 1000 e salva em um novo arquivo JSON.
    - arquivo_entrada: caminho do JSON de entrada.
    - arquivo_saida: caminho do JSON de saída.
    """
    # 1. Ler o arquivo JSON de entrada
    with open(arquivo_entrada, "r", encoding="utf-8") as f:
        clientes = json.load(f)
    
    # 2. Filtrar clientes com saldo > 1000
    clientes_premium = {nome: dados for nome, dados in clientes.items() if dados["saldo"] > 1000}
    
    # 3. Gravar em novo arquivo JSON
    with open(arquivo_saida, "w", encoding="utf-8") as f:
        json.dump(clientes_premium, f, ensure_ascii=False, indent=4)
    
    # 4. Relatório
    print(f"Clientes premium exportados: {len(clientes_premium)}")
    print(f"Arquivo gerado: {arquivo_saida}")
    print("Lista de clientes premium:", list(clientes_premium.keys()))
    historico.append(f"{datetime.datetime.now()} - Filtra clientes com saldo > 1000 e salva em um novo arquivo JSON gerado")
    return clientes_premium



# 1. Importar o arquivo CSV
def import_csv(arquivo):
    df = pd.read_csv(arquivo)

    # 2. Exibir o DataFrame para conferência
    print("📄 Dados importados:\n")
    print(df)

    # 3. Total de transações por tipo (credito/debito)
    totais_por_tipo = df["tipo"].value_counts()
    print("\n📊 Total de transações por tipo:\n")
    print(totais_por_tipo)

    # 4. Saldo final por cliente (soma dos valores)
    saldo_por_cliente = df.groupby("cliente")["valor"].sum()
    print("\n💰 Saldo final por cliente:")
    print(saldo_por_cliente)
    historico.append(f"{datetime.datetime.now()} - Importar o arquivo CSV gerado")





def ler_arquivo_json(arq_json):
    # Lê o JSON com a biblioteca padrão
    with open(arq_json, "r", encoding="utf-8") as f:
        dados = json.load(f)

    # Converte para DataFrame corretamente
    df = pd.DataFrame.from_dict(dados, orient="index")

    print("📊 Colunas disponíveis e tipos de dados:")
    print(df.dtypes)

    # Filtrar clientes com saldo > 2000
    clientes_filtrados = df[df["saldo"] > 2000]

    print("\n💰 Clientes com saldo superior a 2000:")
    print(clientes_filtrados)