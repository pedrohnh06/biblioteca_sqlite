from database import listar_livros_ordenados
from database import remover_livro
from database import atualizar_livro
from database import buscar_por_titulo
from database import buscar_por_autor
from database import listar_livros
from database import cadastrar_livro

while True:
    print("="*30)
    print("📚 SISTEMA DE BIBLIOTECA ")
    print("="*30)
    print("O QUE VOCÊ DESEJA FAZER?")
    print("1. Cadastrar Livro")
    print("2. Listar todos os livros")
    print("3. Buscar livro por título")
    print("4. Buscar livro por autor")
    print("5. Atualizar livro")
    print("6. Remover livro")
    print("7. Listar livros ordenados")
    print("0. SAIR")

    escolha = input("Digite o número da ação: ").strip()
    try:
        escolha = int(escolha)
    except ValueError:
        print("Valor inválido. Por favor, digite apenas números inteiros.")
        continue

    if escolha == 1: 
        print("Preencha os dados do livro: ")
        titulo = input("Título: ")  
        autor = input("Autor: ")  
        ano_publicacao = input("Ano de publicação: ")  
        genero = input("Gênero: ")  
        cadastrar_livro(titulo, autor, ano_publicacao, genero)
    
    elif escolha == 2: 
        print("--- Livros Cadastrados ---" )
        mostrar_lista = listar_livros()
        for livro in mostrar_lista: 
            print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano de Publicação: {livro[3]} | Gênero: {livro[4]}")
    
    elif escolha == 3:
        title = input("Por qual título você deseja buscar? ")
        buscar = buscar_por_titulo(title)
        for livro in buscar:
            print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano de Publicação: {livro[3]} | Gênero: {livro[4]}")

    elif escolha == 4:
        autor = input("Deseja buscar por livros de qual autor? ")
        buscar = buscar_por_autor(autor)
        for livro in buscar: 
            print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano de Publicação: {livro[3]} | Gênero: {livro[4]}")
    
    elif escolha == 5:
        alterar = input("O que deseja alterar: ").lower().strip()
        id_do_livro = input("De qual livro(de acordo com o id): ")
        try:
            numero = int(id_do_livro)
        except ValueError:
            print("Valor inválido. Por favor, digite apenas números inteiros.")
            continue
        novo = input("Digite o novo valor: ").lower().strip()
        atualizar_livro(alterar, id_do_livro, novo)
    
    elif escolha == 6: 
        remover = input("Qual livro deseja remover: ")
        confirma = int(input(f"Tem certeza que deseja remover o livro {remover}? \n 1 [SIM] | 2 [NÃO]"))
        if confirma == 1:
            print(remover_livro(remover))
        elif confirma == 2:
            continue

    elif escolha == 7:
        ordenar_por = input("Deseja ordenar por qual coluna? ").strip().lower()
        forma = input("Em ordem Decrescente(DES) ou Crescente(ASC?").upper().strip()
        livros = listar_livros_ordenados(ordenar_por, forma)
        for livro in livros: 
            print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano de Publicação: {livro[3]} | Gênero: {livro[4]}")

    elif escolha == 0:
        print("Programa encerrado")
        break