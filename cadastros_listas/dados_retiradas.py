import time
from utils import conectar, mostrar, ler_texto
from datetime import date

def cadastrar_retirada(nome_item):

    conn = conectar()
    cursor = conn.cursor()

    data_retirada = date.today().isoformat()

    cursor.execute("SELECT id, nome, data_catalogo FROM itens WHERE nome = ? COLLATE NOCASE",
    (nome_item,))

    resultado = cursor.fetchone()
    if resultado is None:
        print("\n[Item não encontrado.]")
        time.sleep(2)

        conn.close()
        return False

    id_item = resultado['id']

    nome = resultado['nome']
    data_catalogo = resultado['data_catalogo']


    try:
        conn.execute("INSERT INTO retiradas(data_retirada, id_item, nome, data_catalogo) VALUES (?, ?, ?, ?)",
                 (data_retirada, id_item, nome, data_catalogo))

        cursor.execute("DELETE FROM itens WHERE id = ?", (id_item,))

        conn.commit()

    except Exception:
        conn.rollback()
        print("\n[Erro ao realizar retirada.]")
        return False

    finally:
        conn.close()

    return True


def listar_retiradas():

    conn = conectar ()
    cursor = conn.cursor()

    cursor.execute("""SELECT * FROM retiradas
                   ORDER BY nome COLLATE NOCASE""")

    resultados = cursor.fetchall()

    linhas = [
        (linha['id'], linha['nome'], linha['data_retirada'],
         linha['data_catalogo'], linha['id_item'])
        for linha in resultados
    ]

    mostrar(["ID", "Nome", "Data da retirada", "Data do catálogo", "ID do item"], linhas)

    conn.close()

def dados_retirada():
    nome_item = ler_texto("Nome do item: ")
    return (nome_item,)