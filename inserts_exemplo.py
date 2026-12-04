from utils import conectar

def inserir_categorias():

    conn = conectar()

    categorias = [
        ("Livros",),
        ("Calangos",),
        ("Abajures",),
        ("Chocolates",),
        ("Itens Mágico",)
    ]

    conn.executemany(
        "INSERT INTO categorias(nome) VALUES(?)",
        categorias
    )

    conn.commit()
    conn.close()



def inserir_itens():

    conn = conectar()

    itens = [
        ("Noites Brancas", "1890-03-02", "1890", 1, 1, "Identificado"),
        ("Carmilla", "1883-03-11", "1880", 1, 2, "Identificado"),
        ("Calango Vermelho", "2007-08-13", "2000", 2, None, "Depositante desconhecido"),
        ("Calagato", "0890-10-31", "890", 2, None, "Origem desconhecida"),
        ("Abajur com Base de Pato", "2017-12-04", "2010", 3, 3, "Identificado"),
        ("Stikadinho", "2025-09-01", "2020", 4, 4, "Identificado"),
        ("Snugstone", "2017-02-22", "2010", 5, 5, "Identificado")
    ]

    conn.executemany(
        "INSERT INTO itens(nome, data_catalogo, decada_origem, id_categoria, id_depositante, procedencia) VALUES(?, ?, ?, ?, ?, ?)",
        itens
    )

    conn.commit()
    conn.close()



def inserir_depositantes():

    conn = conectar()

    depositantes = [
        ("Ozzy Osbourne",),
        ("Gwayne Ó Doirnáin",),
        ("Simon",),
        ("Pocoyo",),
        ("Olruggio",)
    ]

    conn.executemany(
        "INSERT INTO depositantes(nome) VALUES(?)",
        depositantes
    )

    conn.commit()
    conn.close()



def inserir_retiradas():

    conn = conectar()

    retiradas = [
        ("Noites Brancas", "2026-12-02", "1890-03-02", 1),
        ("Calango Vermelho", "2026-12-02", "2007-08-13", 2)
    ]

    conn.executemany(
        "INSERT INTO retiradas(nome, data_retirada, data_catalogo, id_item) VALUES(?, ?, ?, ?)",
        retiradas
    )

    conn.commit()
    conn.close()

inserir_categorias()
inserir_depositantes()
inserir_itens()
inserir_retiradas()