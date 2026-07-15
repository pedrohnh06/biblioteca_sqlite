import sqlite3

def criar_conexao():
    conexao = sqlite3.connect("biblioteca.db")
    return conexao

def criar_tabela():
    conexao = criar_conexao()
    cursor = conexao.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    ano_publicacao INTEGER,
    genero TEXT)""")
    conexao.commit()
    conexao.close()

if __name__ == "__main__":
    criar_tabela()
    print("Banco e Tabela criados com sucesso!")
