class Livro: 

    def __init__(self, id, titulo, autor, ano_publicacao, genero):
        self.livro_id = id
        self.titulo = titulo    
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.genero = genero

    def __str__(self):
        return (f"ID: {self.livro_id} | Título: {self.titulo} | Autor: {self.autor} | "
        f"Ano de Publicação: {self.ano_publicacao} | Gênero: {self.genero}")
