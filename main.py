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
        print("só pra nn dar erro, continuo dps")