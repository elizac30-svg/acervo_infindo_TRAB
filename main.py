from utils import limpa_tela, mostrar, ler_inteiro, ler_texto
from bancos import tab_depositantes, tab_categorias, tab_itens, tab_retiradas
from cadastros_listas.dados_categorias import cadastrar_categoria, listar_categorias, dados_categoria
from cadastros_listas.dados_depositantes import cadastrar_depositante, listar_depositantes, dados_depositante
from cadastros_listas.dados_itens import cadastrar_item, listar_itens, dados_item
from cadastros_listas.dados_retiradas import cadastrar_retirada, listar_retiradas, dados_retirada

#dados = dados_item()
#cadastrar_item(*dados)

def menu():

    while (True):
        print("\n---MENU---")
        print("\n[1] - Opções de listas.")
        print("[2] - Opções de cadastro.")
        print("[3] - Sair.")

        opcao = input("O que você deseja fazer? ")

        if opcao == '1':
            while True:

                print("\n--MENU DAS LISTAS--")
                print("[1] - Listar Categorias.")
                print("[2] - Listar Depositantes.")
                print("[3] - Listar Itens.")
                print("[4] - Listar Retiradas.")
                print("[5] - Voltar para o Menu Inicial.")

                opcao_l = input("Digite a opção desejada: ")

                if opcao_l == '1':
                    listar_categorias()

                elif opcao_l == '2': 
                    listar_depositantes()

                elif opcao_l == '3':
                    listar_itens()

                elif opcao_l == '4':
                    listar_retiradas()

                elif opcao_l == '5':
                    break

                
        elif opcao == '2':
            while True:
        
                print("\n---MENU DOS CADASTROS---")
                print("[1] - Cadastrar Categorias.")
                print("[2] - Cadastrar Depositantes.")
                print("[3] - Cadastrar Itens.")
                print("[4] - Cadastrar Retiradas.")
                print("[5] - Voltar para o Menu Inicial.")
        
                opcao_2 = input("Digite a opção desejada: ")
        
                if opcao_2 == '1':
                    dados = dados_categoria()
                    cadastrar_categoria(*dados)

                elif opcao_2 == '2':
                    dados = dados_depositante()
                    cadastrar_depositante(*dados)

                elif opcao_2 == '3':
                    dados = dados_item()
                    cadastrar_item(*dados)

                elif opcao_2 == '4':
                    dados = dados_retirada()
                    cadastrar_retirada(*dados)

                elif opcao_2 == '5':
                    break

        elif opcao == "3":
                break

        else:
            print("\n[Opção Inválida]")

menu ()