from database import criar_conexao
from models import Livro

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

    livros = []

    for registro in lista:
        livros.append(Livro(*registro))

    return livros

def buscar_por_titulo(valor_digitado): 
    conexao = criar_conexao()
    cursor = conexao.cursor()
    termo = f"%{valor_digitado}%"
    cursor.execute("SELECT * FROM livros WHERE titulo LIKE ?", (termo,))
    resultado = cursor.fetchall()
    conexao.close()

    livros = []

    for registro in resultado:
        livros.append(Livro(*registro))

    return livros

def buscar_por_autor(valor_digitado):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    termo = f"%{valor_digitado}%"
    cursor.execute("SELECT * FROM livros WHERE autor LIKE ?", (termo,))
    resultado = cursor.fetchall()
    conexao.close()

    livros = []

    for registro in resultado:
        livros.append(Livro(*registro))

    return livros


def atualizar_livro(coluna, livro_id, novo_valor):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.execute(f"UPDATE livros SET {coluna} = ? WHERE id = ?", (novo_valor, livro_id,))
    msg = cursor.rowcount
    conexao.commit()
    conexao.close()
    if msg > 0:
        return f"{msg} Livro Atualizado com Sucesso!"
    else:
        return f"Nenhum livro encontrado com esse ID"

def remover_livro(livro_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
    msg = cursor.rowcount
    conexao.commit()
    conexao.close()
    if msg > 0:
        return f"{msg} Livro removido com sucesso!"
    else:
        return f"Nenhum livro encontrado com esse ID"

def listar_livros_ordenados(coluna, ordem):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.execute(f"SELECT * FROM livros ORDER BY {coluna} {ordem}, ano_publicacao ASC")
    tabela_ordenada = cursor.fetchall()
    conexao.close()

    livros = []

    for registro in tabela_ordenada:
        livros.append(Livro(*registro))

    return livros