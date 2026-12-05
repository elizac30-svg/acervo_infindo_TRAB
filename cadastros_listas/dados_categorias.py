from utils import conectar, mostrar, ler_texto

def cadastrar_categoria(nome):

    conn = conectar()

    try:
        conn.execute("INSERT INTO categorias(nome) VALUES(?)",
                     (nome,))

        conn.commit()
        return True

    except Exception:
        conn.rollback()
        print("\n[Erro ao cadastrar categoria.]")
        return False

    finally:
        conn.close()


def listar_categorias():

    conn = conectar ()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM categorias ORDER BY nome COLLATE NOCASE")

    resultados = cursor.fetchall()

    linhas = [(linha['id'], linha['nome']) for linha in resultados]

    mostrar(["ID", "Nome"], linhas)

    conn.close()

def dados_categoria():
    nome = ler_texto("Nome da categoria: ")
    return (nome,)