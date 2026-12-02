from utils import conectar, mostrar

def cadastrar_categoria(nome):

    conn = conectar()

    conn.execute("INSERT INTO categorias(nome) VALUES(?)",
                 (nome,))

    conn.commit()
    conn.close()

    return True

def listar_categorias():

    conn = conectar ()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM categorias")

    resultados = cursor.fetchall()

    linhas = [(linha['id'], linha['nome']) for linha in resultados]

    mostrar(["ID", "Nome"], linhas)

    conn.close()