from repository import listar_livros_ordenados
from repository import remover_livro
from repository import atualizar_livro
from repository import buscar_por_titulo
from repository import buscar_por_autor
from repository import listar_livros
from repository import cadastrar_livro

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
            print(livro)
    
    elif escolha == 3:
        title = input("Por qual título você deseja buscar? ")
        buscar = buscar_por_titulo(title)
        for livro in buscar:
            print(livro)

    elif escolha == 4:
        autor = input("Deseja buscar por livros de qual autor? ")
        buscar = buscar_por_autor(autor)
        for livro in buscar: 
            print(livro)
    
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
        print("Deseja ordenar por qual coluna?")
        print("1 - Titulo")
        print("2 - Autor")
        print("3 - Ano de publicação")
        print("4 - Gênero")
        result = input("Digite o número correspondente: ").strip()
        print("Em qual ordem: \n 1 - Crescente(ASC)\n 2 - Decrescente(DES)")
        result_b = input("Digite o número correspondente: ").strip()
        try:
            result = int(result)
            result_b = int(result_b)
        except ValueError:
            print("Valor inválido. Por favor, digite apenas números inteiros.")
            continue

        if result_b == 1:
            ordem = "ASC"
        elif result_b == 2:
            ordem = "DESC"

        if result == 1:
            coluna = "titulo"

        elif result == 2:
            coluna = "autor"

        elif result == 3:
            coluna = "ano_publicacao"

        elif result == 4:
            coluna = "genero"

        livros = listar_livros_ordenados(coluna, ordem)
        for livro in livros: 
                print(livro)


    elif escolha == 0:
        print("Programa encerrado")
        break

        
