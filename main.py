import time
import questionary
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

        opcao = questionary.select(
            "O que você deseja fazer?",

            choices=["Consultar Registros.",
                     "Cadastrar Aquisições.",
                     "Sair."], 

                qmark="",
                instruction=" ").ask()

        if opcao == "Consultar Registros.":
            while True:
                limpa_tela()

                cabecalho("♤ CATÁLOGO DO ACERVO ♤", "Registros Arquivados")

                opcao_l = questionary.select(
                    "O que você deseja consultar?",

                    choices=["Listar Categorias.",
                             "Listar Depositantes.",
                             "Listar Itens.",
                             "Listar Retiradas.",
                             "Voltar para o Menu Inicial."],
               
                        qmark="",
                        instruction=" ").ask()

                if opcao_l == "Listar Categorias.":
                    limpa_tela()
                    listar_categorias()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == "Listar Depositantes.":
                    limpa_tela()
                    listar_depositantes()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == "Listar Itens.":
                    limpa_tela()
                    listar_itens()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == "Listar Retiradas.":
                    limpa_tela()
                    listar_retiradas()
                    input("\nPressione ENTER para continuar.")

                elif opcao_l == "Voltar para o Menu Inicial.":
                    break

        elif opcao == "Cadastrar Aquisições.":
            while True:
                limpa_tela()

                cabecalho("♧ NOVO REGISTRO ♧", "Adicionar Informações ao Acervo")

                opcao_2 = questionary.select(
                    "O que você deseja cadastrar?",
                    
                    choices=["Cadastrar Categorias.",
                             "Cadastrar Depositantes.",
                             "Cadastrar Itens.",
                             "Cadastrar Retiradas.",
                             "Voltar para o Menu Inicial."],
                             
                        qmark="",
                        instruction=" ").ask()

                if opcao_2 == "Cadastrar Categorias.":
                    dados = dados_categoria()
                    if cadastrar_categoria(*dados):
                        print("\n[Categoria cadastrada com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == "Cadastrar Depositantes.":
                    dados = dados_depositante()
                    if cadastrar_depositante(*dados):
                        print("\n[Depositante cadastrado com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == "Cadastrar Itens.":
                    dados = dados_item()
                    if cadastrar_item(*dados):
                        print("\n[Item cadastrado com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == "Cadastrar Retiradas.":
                    dados = dados_retirada()
                    if cadastrar_retirada(*dados):
                        print("\n[Retirada cadastrada com sucesso!]")
                        time.sleep(2)

                elif opcao_2 == "Voltar para o Menu Inicial.":
                    break

        elif opcao == "Sair.":
            break

menu()