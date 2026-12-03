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
                    dados = dados_item()
                    cadastrar_categoria(*dados)
                elif opcao_l == '2': 
                    dados = dados_item()
                    cadastrar_depositante(*dados)
                elif opcao_l == '3':
                    dados = dados_item()
                    cadastrar_item(*dados)
                elif opcao_l == '4':
                    dados = dados_item()
                    cadastrar_retirada(*dados)
                elif opcao_l == '5':
                    break
                else: 
                    print("\n[Opção Inválida]")

                

