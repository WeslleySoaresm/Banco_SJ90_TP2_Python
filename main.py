from tabulate import tabulate
import datetime
from Ingestao.clientes import *
from Ingestao.contas import *
from processamento.validacao import *
from processamento.analise import *
from Ingestao.transacoes import *
from exportacao.relatorio import *




# Novo cliente – deve ser adicionado
atualizar_clientes(clientes, 506, "Fábio Mendes", "Fortaleza", 720.00)

# Cliente existente – deve ter saldo atualizado
atualizar_clientes(clientes, 502, "Bruno Lima", "São Paulo", 1180.90)

# Cliente com saldo negativo – deve ser removido
atualizar_clientes(clientes, 504, "Diego Santos", "Curitiba", -50.00)


# Impressão formatada final usando função do módulo Ingestao.clientes
#função importada lista_final_clientes
lista_final_clientes(clientes)



# -----------------------------
# Relatório final testes de desempenho
# -----------------------------
media_lista = tempo_medio(teste_lista())
media_dict = tempo_medio(teste_dict())

print("\n📊 Relatório de desempenho")
print(f"Tempo médio de busca na LISTA: {media_lista:.10f} segundos")
print(f"Tempo médio de busca no DICIONÁRIO: {media_dict:.10f} segundos")
print(f"Comparação: dicionário foi ~{media_lista/media_dict:.0f}x mais rápido\n")


# -----------------------------
# Teste de CPFs únicos e repetidos
# -----------------------------
cpfs_unicos = cpfs_unicos(cpfs_importados)
print(f"[CPFs únicos]: {cpfs_unicos}\n")

#-----------------------------  
# Teste de CPFs repetidos
#-----------------------------
cpfs_repetidos = cpfs_repetidos(cpfs_importados)
print(f"[CPFs repetidos]: {cpfs_repetidos}\n")

#totais de CPFs
total_original = len(cpfs_importados)
total_unicos = len(cpfs_unicos)
total_duplicados = total_original - total_unicos

#relatorio final de CPFs
print("📋 Relatório de CPFs")
print(f"Total original: {total_original}")
print(f"Total único: {total_unicos}")
print(f"Total duplicados: {total_duplicados}")
print(f"Lista de CPFs repetidos: {sorted(cpfs_repetidos)}")




# -----------------------------
# Teste de campanhas
# -----------------------------
print("\n📢 Relatório de Campanhas")
# Função para identificar clientes em pelo menos duas campanhas
clientes_em_duas_campanhas = clientes_em_duas_campanhas()
print(f"Clientes em pelo menos duas campanhas: {clientes_em_duas_campanhas}")
# Função para identificar clientes exclusivos de cada campanha
cliente_exclusivo_de_cada_campanha()
# Função para identificar clientes em todas as três campanhas
clientes_em_todas_as_tres_campanhas()
# Função para união de todas as campanhas
uniao_campanhas()




# Remover contas inativas com mais de 12 meses e adicionar em uma nova lista o restante
atualizadas, removidas = remover_inativas(contas_inativas, 12)



# -----------------------------
# Teste da função 
# Registrando extratos
# -----------------------------
# Criar TXT
gerenciar_arquivo(transacoes, "extrato_sj90.txt", tipo="txt", modo="w")

# Ler TXT
gerenciar_arquivo(nome_arquivo="extrato_sj90.txt", tipo="txt", modo="r")

# Criar JSON
gerenciar_arquivo(cliente, "clientes_sj90.json", tipo="json", modo="w")

# Ler JSON
gerenciar_arquivo(nome_arquivo="clientes_sj90.json", tipo="json", modo="r")



#filtro JSON de clientes premium

filtrar_clientes_premium("clientes_sj90.json", "clientes_premium.json")

# Pandas
import_csv("./Ingestao/dados_clientes.csv")

ler_arquivo_json("clientes_premium.json")

# ===========================
# Menu interativo
# ===========================
def menu_sj90() -> None:
    """Executa o menu interativo do sistema SJ90."""
    while True:
        print("\n======== MENU SJ90 ========")
        print("1. Cadastrar ou atualizar cliente")
        print("2. Remover contas inativas")
        print("3. Exibir clientes premium")
        print("4. Gerar relatório consolidado")
        print("5. Sair e gerar histórico de ações")
        print("============================")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            # Opção 1: atualizar_clientes() com dados via input()
            cliente_id = input("\nDigite o ID do cliente: ").strip()
            nome = input("Digite o nome: ").strip()
            cidade = input("Digite a cidade: ").strip()
            try:
                saldo_inicial = float(input("Digite o saldo inicial: ").strip())
            except ValueError:
                print("⚠️ Saldo inválido. Operação cancelada.")
                continue

            atualizar_clientes(clientes, cliente_id, nome, cidade, saldo_inicial)
            print("✅ Cliente adicionado/atualizado com sucesso.")
      

        elif opcao == "2":
            # Opção 2: remover_inativas() com limite via input
            try:
                limite_inatividade = int(input("\nInforme o limite de inatividade (meses): ").strip())
            except ValueError:
                print("⚠️ Valor inválido. Operação cancelada.")
                continue

            remover_inativas(contas_inativas, limite_inatividade)
            

        elif opcao == "3":
            # Opção 3: ler clientes_premium.json e exibir nomes
            print("\n📊 Clientes Premium:")
            dados_premium = filtrar_clientes_premium("clientes_sj90.json", "clientes_premium.json" )
            if not dados_premium:
                print("Nenhum cliente premium encontrado ou arquivo ausente.")
            else:
                for nome_cliente in dados_premium.keys():
                    print(f"- {nome_cliente}")
           

        elif opcao == "4":
            # Opção 4: simular geração de relatório consolidado
            gerar_relatorio()
            print("Relatório consolidado gerado (simulado)")

        elif opcao == "5":
            # Opção 5: encerrar e salvar histórico
            print("\nEncerrando o sistema…")
            sair()
            print("Programa encerrado e log gravado com sucesso")
            break

        else:
            print("⚠️ Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu_sj90()





