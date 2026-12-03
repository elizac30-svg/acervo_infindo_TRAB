from utils import conectar, mostrar, ler_texto, ler_inteiro

def cadastrar_depositante(nome):

    conn = conectar ()

    conn.execute("INSERT INTO depositantes(nome) VALUES(?)",
                 (nome,))

    conn.commit()
    conn.close()

    return True


def listar_depositantes():

    conn = conectar ()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM depositantes")

    resultados = cursor.fetchall()

    linhas = [(linha['id'], linha['nome']) for linha in resultados]

    mostrar(["ID", "Nome"], linhas)

    conn.close()

def dados_depositante():
    nome = ler_texto("Nome do depositante: ")
    return (nome,)