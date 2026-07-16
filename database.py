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

def cadastrar_livro(titulo, autor, ano_publicacao, genero):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO livros (titulo, autor, ano_publicacao, genero) VALUES (?, ?, ?, ?)",
     (titulo, autor, ano_publicacao, genero,))

    ultimo_id = cursor.lastrowid

    conexao.commit()
    conexao.close()

    return ultimo_id

def listar_livros():
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.execute("""SELECT * FROM livros""")
    lista = cursor.fetchall()
    conexao.close()

    return lista

def buscar_por_titulo(valor_digitado): 
    conexao = criar_conexao()
    cursor = conexao.cursor()
    termo = f"%{valor_digitado}%"
    cursor.execute("SELECT * FROM livros WHERE titulo LIKE ?", (termo,))
    resultado = cursor.fetchall()
    conexao.close()
    return resultado

def buscar_por_autor(valor_digitado):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    termo = f"%{valor_digitado}%"
    cursor.execute("SELECT * FROM livros WHERE autor LIKE ?", (termo,))
    resultado = cursor.fetchall()
    conexao.close()
    return resultado


if __name__ == "__main__":
    criar_tabela()
    print("Banco e Tabela criados com sucesso!")
    #novo_id = cadastrar_livro("Coraline", "Neil Gaiman", 2002, "Fantasia Sombria/Terror Infantil")
    #print(f"Livro cadastrado com sucesso! O ID gerado foi: {novo_id}")
    
    mostrar_lista = listar_livros()
    
    print("--- Livros Cadastrados ---" )
    for livro in mostrar_lista:
        print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano de Publicação: {livro[3]} | Gênero: {livro[4]}")

    print("---"*20)
    buscar = buscar_por_autor('king')
    for livro in buscar:
        print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano de Publicação: {livro[3]} | Gênero: {livro[4]}")