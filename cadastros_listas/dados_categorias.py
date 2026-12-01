from utils import conectar

#*categorias* (**id**, nome)  

def cadastrar_categoria(nome):

    conn = conectar ()

    conn.execute("INSERT INTO editoras(nome) VALUES(?)",
                 (nome,))

    conn.commit()
    conn.close()

    