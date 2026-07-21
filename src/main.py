from repository import livros_por_genero
from repository import contar_livros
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
    print("8. Estatísticas")
    print("0. SAIR")

    escolha = input("\nDigite o número da ação: ").strip()
    try:
        escolha = int(escolha)
    except ValueError:
        print("\nValor inválido. Por favor, digite apenas números inteiros.")
        continue

    if escolha == 1: 
        print("\n--- Cadastrar Novo Livro ---")
        titulo = input("Título: ").strip()
        autor = input("Autor: ").strip()
        ano_publicacao = input("Ano de publicação: ").strip()
        genero = input("Gênero: ").strip()
        
        try:
            ano_publicacao = int(ano_publicacao)
            novo_id = cadastrar_livro(titulo, autor, ano_publicacao, genero)
            print(f"\nSucesso! Livro cadastrado com o ID {novo_id}.")
        except ValueError:
            print("\nErro: O ano de publicação deve ser um número inteiro.")
        
        input("\nPressione Enter para continuar...")
    
    elif escolha == 2: 
        print("\n--- Livros Cadastrados ---")
        mostrar_lista = listar_livros()
        if not mostrar_lista:
            print("Nenhum livro cadastrado.")
        for livro in mostrar_lista:
            print(livro)
        
        input("\nPressione Enter para continuar...")
    
    elif escolha == 3:
        title = input("\nPor qual título você deseja buscar? ").strip()
        buscar = buscar_por_titulo(title)
        print()
        if not buscar:
            print("Nenhum livro encontrado.")
        for livro in buscar:
            print(livro)
        
        input("\nPressione Enter para continuar...")

    elif escolha == 4:
        autor = input("\nDeseja buscar por livros de qual autor? ").strip()
        buscar = buscar_por_autor(autor)
        print()
        if not buscar:
            print("Nenhum livro encontrado.")
        for livro in buscar: 
            print(livro)
        
        input("\nPressione Enter para continuar...")
    
    elif escolha == 5:
        alterar = input("O que deseja alterar: ").lower().strip()
        id_do_livro = input("De qual livro(de acordo com o id): ")
        try:
            numero_id = int(id_do_livro)
        except ValueError:
            print("\nErro: ID inválido. Digite apenas números.")

            continue
            
        print("\nColunas disponíveis: titulo, autor, ano_publicacao, genero")
        alterar = input("O que deseja alterar: ").lower().strip()
        novo = input("Digite o novo valor: ").strip()
        
        if alterar == 'ano_publicacao':
            try:
                novo = int(novo)
            except ValueError:
                print("\nErro: O ano de publicação deve ser um número inteiro.")
                continue
                
        resultado = atualizar_livro(alterar, numero_id, novo)
        print(f"\n{resultado}")

        input("\nPressione Enter para continuar...")
    
    elif escolha == 6: 
        print("\n--- Remover Livro ---")
        remover = input("ID do livro que deseja remover: ").strip()
        try:
            id_remover = int(remover)
        except ValueError:
            print("\nErro: ID inválido. Digite apenas números.")
            continue
            
        confirma = input(f"\nTem certeza que deseja remover o livro de ID {id_remover}? \n 1 [SIM] | 2 [NÃO]\nEscolha: ").strip()
        print()
        if confirma == "1":
            resultado = remover_livro(id_remover)
            print(resultado)
        elif confirma == "2":
            print("Operação cancelada.")
        else:
            print("Opção inválida.")
        input("\nPressione Enter para continuar...")

    elif escolha == 7:
        print("\n--- Listar Livros Ordenados ---")
        print("Deseja ordenar por qual coluna?")
        print("1 - Titulo")
        print("2 - Autor")
        print("3 - Ano de publicação")
        print("4 - Gênero")
        result = input("Digite o número correspondente: ").strip()
        
        print("\nEm qual ordem:")
        print("1 - Crescente (ASC)")
        print("2 - Decrescente (DESC)")
        result_b = input("Digite o número correspondente: ").strip()
        
        try:
            result = int(result)
            result_b = int(result_b)
        except ValueError:
            print("\nErro: Valor inválido. Digite apenas números.")
            continue

        if result_b == 1:
            ordem = "ASC"
        elif result_b == 2:
            ordem = "DESC"
        else:
            print("\nOpção de ordem inválida.")
            continue

        if result == 1:
            coluna = "titulo"
        elif result == 2:
            coluna = "autor"
        elif result == 3:
            coluna = "ano_publicacao"
        elif result == 4:
            coluna = "genero"
        else:
            print("\nOpção de coluna inválida.")
            continue

        livros = listar_livros_ordenados(coluna, ordem)
        print()
        if not livros:
            print("Nenhum livro cadastrado.")
        for livro in livros: 
            print(livro)

        input("\nPressione Enter para continuar...")

    elif escolha == 8:
        print("\n📊 Estatísticas da Biblioteca")
        print("="*30)
        tot = contar_livros()
        generos, total_generos = livros_por_genero()
        print(f"Total de livros: {tot}")
        print(f"Total de gêneros diferentes: {total_generos}")
        print()
        print("Livros por gênero:")
        for genero, quant in generos: 
            nome_formatado = f"  {genero} ".ljust(40, ".")
            print(f"{nome_formatado} {quant} livro(s)")

        input("\nPressione Enter para continuar...")


    elif escolha == 0:
        print("\nPrograma encerrado. Até logo!")
        break
    
    else:
        print("\nOpção inválida. Tente novamente.")

