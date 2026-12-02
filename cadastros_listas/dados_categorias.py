from utils import conectar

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

    if not resultados:
        print("\n[LISTA VAZIA]")

    else:
        for linha in resultados:
            print(f"\nID: {linha['id']} | nome: {linha['nome']}")

    conn.close()
    return True