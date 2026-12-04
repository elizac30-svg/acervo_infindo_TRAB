def conectar():

    import sqlite3

    conn = sqlite3.connect("acervo_infindo_TRAB/zacervo.db")
    conn.row_factory = sqlite3.Row

    return conn
    

def limpa_tela():

    import sys
    import subprocess

    if sys.platform == 'win32':
        subprocess.run(['cmd', '/c', 'cls'])
    else:
        subprocess.run(['clear'])


def mostrar(colunas, linhas):
    
    if not linhas:
        print("  Nenhum registro encontrado.")
        return
    
    larguras = []

    for i, nome in enumerate(colunas):
        maior = max(len(str(linha[i])) for linha in linhas)
        larguras.append(max(len(nome), maior))

    print("  " + " | ".join(nome.ljust(l) for nome, l in zip(colunas, larguras)))
    print("  " + "-+-".join("-" * l for l in larguras))

    for linha in linhas:
        print("  " + " | ".join(str(v).ljust(l) for v, l in zip(linha, larguras)))


def ler_inteiro(mensagem):

    while True:
        texto = input(mensagem).strip()
        if texto.isdigit():
            return int(texto)
        print("[Digite um número inteiro.]")


def ler_texto(mensagem):

    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("[Este campo não pode ficar vazio.]")