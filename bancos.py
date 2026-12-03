# *depositantes* (**id**, nome)                                                               
# *categorias* (**id**, nome)                  
# *retiradas* (**id**, nome, data_retirada, data_catalogo, id_item)
# *itens* (**id**, nome, data_catalogo, decada_origem, origem, depositante, id_categoria)       
 
import sqlite3
from utils import conectar
conn = conectar()


def tab_depositantes ():

    conn.execute("CREATE TABLE IF NOT EXISTS depositantes (id INTEGER PRIMARY KEY AUTOINCREMENT, " \
    "nome TEXT NOT NULL)")

def tab_categorias():

    conn.execute ("CREATE TABLE IF NOT EXISTS categorias (id INTEGER PRIMARY KEY AUTOINCREMENT, " \
            "nome TEXT NOT NULL)")

def tab_itens ():

    conn.execute("CREATE TABLE IF NOT EXISTS itens (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, "
            "data_catalogo TEXT NOT NULL, decada_origem INTEGER, depositante TEXT, descricao TEXT, " \
            "id_categoria INTEGER, id_depositante INTEGER, procedencia TEXT," \
            "FOREIGN KEY (id_depositante) REFERENCES depositantes(id) " \
            "FOREIGN KEY (id_categoria) REFERENCES categorias(id))")
    
def tab_retiradas():

    conn.execute("CREATE TABLE IF NOT EXISTS retiradas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, " \
            "data_catalogo TEXT NOT NULL, data_retirada TEXT NOT NULL, id_item INTEGER UNIQUE NOT NULL)")

tab_itens()
tab_categorias()
tab_retiradas()
tab_depositantes()

conn.commit()
conn.close()