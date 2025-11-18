import pandas as pd
import datetime
from processamento.validacao import *


# 1. Ler os arquivos
def gerar_relatorio():
    clientes = pd.read_json("clientes_premium.json", orient="index")  # saldo_inicial
    clientes.reset_index(inplace=True)
    clientes.rename(columns={"index": "cliente", "saldo": "saldo_inicial"}, inplace=True)

    transacoes = pd.read_csv("./Ingestao/dados_clientes.csv")

    # 2. Calcular totais de créditos e débitos por cliente
    # Créditos = soma dos valores positivos
    total_creditos = transacoes[transacoes["tipo"] == "credito"].groupby("cliente")["valor"].sum()

    # Débitos = soma dos valores negativos
    total_debitos = transacoes[transacoes["tipo"] == "debito"].groupby("cliente")["valor"].sum()

    # 3. Consolidar em um único DataFrame
    relatorio = clientes.copy()
    relatorio["total_creditos"] = relatorio["cliente"].map(total_creditos).fillna(0)
    relatorio["total_debitos"] = relatorio["cliente"].map(total_debitos).fillna(0)

    # 4. Calcular saldo final
    relatorio["saldo_final"] = relatorio["saldo_inicial"] + relatorio["total_creditos"] + relatorio["total_debitos"]

    # 5. Ordenar por saldo_final (decrescente)
    relatorio = relatorio.sort_values(by="saldo_final", ascending=False)

    # 6. Salvar em CSV
    relatorio.to_csv("relatorio_sj90.csv", index=False, encoding="utf-8")

    # 7. Exibir no console
    print("📊 Relatório Consolidado SJ90")
    print(relatorio)


    historico.append(f"{datetime.datetime.now()} - relatorio gerado")
