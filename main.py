import time
from utils import limpa_tela
from cadastros_listas.dados_categorias import cadastrar_categoria, listar_categorias, dados_categoria
from cadastros_listas.dados_depositantes import cadastrar_depositante, listar_depositantes, dados_depositante
from cadastros_listas.dados_itens import cadastrar_item, listar_itens, dados_item
from cadastros_listas.dados_retiradas import cadastrar_retirada, listar_retiradas, dados_retirada

def cabecalho(titulo, subtitulo=None):
    print("\n" + "=" * 45)
    print(f"{titulo:^45}")

    if subtitulo:
        print(f"{subtitulo:^45}")

    print("=" * 45)

def menu():

    while (True):
        limpa_tela()

        cabecalho("✧ ACERVO INFINDO ✧", "Bem-vindo ao menu de opções!")
        print("[1] - Consultar Registros.")
        print("[2] - Cadastrar Aquisições.")
        print("[3] - Sair.")
        print("" + "=" * 45)

        opcao = input("O que você deseja fazer? ")

        if opcao == '1':
            while True:
                limpa_tela()

                cabecalho("♤ CATÁLOGO DO ACERVO ♤", "Registros Arquivados")
                print("[1] - Listar Categorias.")
                print("[2] - Listar Depositantes.")
                print("[3] - Listar Itens.")
                print("[4] - Listar Retiradas.")
                print("[5] - Voltar para o Menu Inicial.")
                print("" + "=" * 45)

                opcao_l = input("Digite a opção desejada: ")

                if opcao_l == '1':
                    limpa_tela()
                    listar_categorias()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == '2':
                    limpa_tela()
                    listar_depositantes()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == '3':
                    limpa_tela()
                    listar_itens()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == '4':
                    limpa_tela()
                    listar_retiradas()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == '5':
                    break

                else:
                    print("[Opção Inválida]")
                    time.sleep(2)

                
        elif opcao == '2':
            while True:
                limpa_tela()

                cabecalho("♧ NOVO REGISTRO ♧", "Adicionar Informações ao Acervo")
                print("[1] - Cadastrar Categorias.")
                print("[2] - Cadastrar Depositantes.")
                print("[3] - Cadastrar Itens.")
                print("[4] - Cadastrar Retiradas.")
                print("[5] - Voltar para o Menu Inicial.")
                print("" + "=" * 45)
        
                opcao_2 = input("Digite a opção desejada: ")
        
                if opcao_2 == '1':
                    dados = dados_categoria()
                    if cadastrar_categoria(*dados):
                        print("\n[Categoria cadastrada com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == '2':
                    dados = dados_depositante()
                    if cadastrar_depositante(*dados):
                        print("\n[Depositante cadastrado com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == '3':
                    dados = dados_item()
                    if cadastrar_item(*dados):
                        print("\n[Item cadastrado com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == '4':
                    dados = dados_retirada()
                    if cadastrar_retirada(*dados):
                        print("\n[Retirada cadastrada com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == '5':
                    break

                else:
                    print("[Opção Inválida]")
                    time.sleep(2)

        elif opcao == "3":
                break

        else:
            print("\n[Opção Inválida]")
            time.sleep(2)

menu ()