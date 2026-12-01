#*itens* (**id**, nome, data_catalogo, decada_origem, categoria)                                                
#*categorias* (**id**, nome)                  
#*retirados* (**id**, nome, data_catalogo, data_retirada)

import sqlite3
from utils import conectar
conn = conectar


def tab_itens (id, nome, data_catalogo, decada_origem, categoria):

    conn.execute("CREATE TABLE IF NOT EXISTS itens (id INTEGER PRIMARY KEY, nome NOT NULL)")

def tab_categorias(id, nome):

    conn.execute ("CREATE TABLE IF NOT EXISTS categorias (id INTEGER PRIMARY KEY, nome NOT NULL)")

def tab_retirados(id, nome, data_catalogo, data_retirada):

    conn.execute("CREATE TABLE IF NOT EXISTS retirados (id INTEGER PRIMARY KEY, nome NOT NULL)")


tab_itens()
tab_categorias()
tab_retirados()

conn.commit()
conn.close()