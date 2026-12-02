from datetime import date
from utils import conectar

def cadastrar_retirada(nome_item):

    conn = conectar()
    cursor = conn.cursor()


    data_retirada = date.today().isoformat()

    cursor.execute("SELECT id, nome, data_catalogo FROM itens WHERE nome = ?",
    (nome_item,))
    
    resultado = cursor.fetchone()
    if resultado is None:
            print("\n[Item não encontrado.]")
            conn.close()
            return False
    id_item = resultado['id']
    
    nome = resultado['nome']
    data_catalogo = resultado['data_catalogo']
    

    conn.execute("INSERT INTO retiradas(data_retirada, id_item, nome, data_catalogo)"
                 "VALUES (?, ?, ?, ?) ", 
                 (data_retirada, id_item, nome, data_catalogo))

    cursor.execute("DELETE FROM itens WHERE id = ?", (id_item,))

    conn.commit()
    conn.close()

    return True


def listar_retiradas():

    conn = conectar ()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM retiradas")

    resultados = cursor.fetchall()

    if not resultados:
        print("\n[LISTA VAZIA]")

    else:
        for linha in resultados:
            print(f"\nID: {linha['id']} | nome: {linha['nome']} "
                  f"| Data da retirada: {linha['data_retirada']} "
                  f"| Data do catálogo: {linha['data_catalogo']}")

    conn.close()

    return True