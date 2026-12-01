#*itens* (**id**, nome, data_catalogo, decada_origem, categoria)                                                
#*categorias* (**id**, nome)                  
#*retirados* (**id**, nome, data_catalogo, data_retirada)

import sqlite3
from utils import conectar

def tab_itens ():

    conn = conectar

    