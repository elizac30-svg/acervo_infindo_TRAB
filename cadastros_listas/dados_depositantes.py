from utils import conectar, mostrar, ler_texto

def cadastrar_depositante(nome):

    conn = conectar ()

    try:
        conn.execute("INSERT INTO depositantes(nome) VALUES(?)",
                     (nome,))

        conn.commit()
        return True

    except Exception:
        conn.rollback()
        print("\n[Erro ao cadastrar depositante.]")
        return False

    finally:
        conn.close()


def listar_depositantes():

    conn = conectar ()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM depositantes ORDER BY nome COLLATE NOCASE")

    resultados = cursor.fetchall()

    linhas = [(linha['id'], linha['nome']) for linha in resultados]

    mostrar(["ID", "Nome"], linhas)

    conn.close()

def dados_depositante():
    nome = ler_texto("Nome do depositante: ")
    return (nome,)