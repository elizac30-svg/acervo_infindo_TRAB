import time
from utils import conectar, mostrar, ler_texto, ler_inteiro
from datetime import date

def cadastrar_item(nome, decada_origem, nome_categoria):

    conn = conectar ()
    cursor = conn.cursor()

    data_catalogo = date.today().isoformat()

    cursor.execute("SELECT id, nome FROM categorias WHERE nome = ? COLLATE NOCASE",
    (nome_categoria,))

    resultado = cursor.fetchone()
    if resultado is None:
            print("\n[Categoria não encontrada.]")
            time.sleep(2)
            conn.close()
            return False

    id_categoria = resultado['id']

    print("\n[1] - Depositante identificado")
    print("[2] - Depositante desconhecido")
    print("[3] - Origem desconhecida")

    opcao = input("\nEscolha uma opção desejada: ")

    id_depositante = None

    if opcao == "1":

        nome_depositante = input("\nNome do depositante: ")

        cursor.execute("SELECT id FROM depositantes WHERE nome = ? COLLATE NOCASE",
        (nome_depositante,))

        resultado = cursor.fetchone()

        if resultado is None:
            print("\n[Depositante não encontrado.]")
            time.sleep(2)
            conn.close()
            return False

        id_depositante = resultado['id']
        procedencia = "Identificado"

    elif opcao == "2":

        procedencia = "Depositante desconhecido"

    elif opcao == "3":

        procedencia = "Origem desconhecida"

    else:
        print("\n[Opção inválida.]")
        time.sleep(2)
        conn.close()
        return False

    try:
        conn.execute("INSERT INTO itens(nome, data_catalogo, decada_origem, id_categoria, id_depositante, procedencia) VALUES(?, ?, ?, ?, ?, ?)",
                     (nome, data_catalogo, decada_origem, id_categoria, id_depositante, procedencia))

        conn.commit()
        return True

    except Exception:
        conn.rollback()
        print("\n[Erro ao cadastrar item.]")
        return False

    finally:
        conn.close()


def listar_itens():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT itens.id, itens.nome, itens.data_catalogo, itens.decada_origem,
               categorias.nome AS categoria,
               COALESCE(depositantes.nome, itens.procedencia) AS depositante
        FROM itens
        INNER JOIN categorias ON itens.id_categoria = categorias.id
        LEFT JOIN depositantes ON itens.id_depositante = depositantes.id
        ORDER BY itens.nome COLLATE NOCASE
    """)

    resultados = cursor.fetchall()

    linhas = [
        (linha['id'], linha['nome'], linha['data_catalogo'],
         linha['decada_origem'], linha['categoria'], linha['depositante'])
        for linha in resultados
    ]

    mostrar(
        ["ID", "Nome", "Data do catálogo", "Década", "Categoria", "Depositante"], linhas)

    conn.close()

def dados_item():
    nome = ler_texto("Nome do item: ")
    decada_origem = ler_inteiro("Década de origem: ")
    nome_categoria = ler_texto("Nome da categoria: ")

    return (nome, decada_origem, nome_categoria)