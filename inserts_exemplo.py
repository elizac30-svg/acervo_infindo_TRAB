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
        ("Noites Brancas", "1890-03-02", "1890", 1, 1, "Identificado", None),
        ("Carmilla", "1883-03-11", "1880", 1, 2, "Identificado", None),
        ("Calango Vermelho", "2007-08-13", "2000", 2, None, "Depositante desconhecido", None),
        ("Calagato", "0890-10-31", "890", 2, None, "Origem desconhecida", None),
        ("Abajur com Base de Pato", "2017-12-04", "2010", 3, 3, "Identificado", None),
        ("Stikadinho", "2025-09-01", "2020", 4, 4, "Identificado", None),
        ("Snugstone", "2017-02-22", "2010", 5, 5, "Identificado", "A Snugstone( em tradução livre 'Rocha confortante' ) é feita de algum tipo de mineral, cortado em pedaços lisos planos, com um glifo desenhado em sua superfície. Esse glifo permite a rocha de produzir um breve calorzinho confortante, sem a necessidade de uma chama acesa. \nSobre o uso do objeto:\n-Use a Snugstone para ter uma boa noite de sono, ela ajuda você a ter um sono mais revigorante por causa de sua calorosidade suave e confortável")
    ]

    conn.executemany(
        "INSERT INTO itens(nome, data_catalogo, decada_origem, id_categoria, id_depositante, procedencia, descricao) VALUES(?, ?, ?, ?, ?, ?, ?)",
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