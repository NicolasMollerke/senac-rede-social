class Post:
    """
    Post da rede social, criado a partir de uma linha de posts.csv.

    Guarda a data (usada como chave na AVL), as curtidas já convertidas
    para inteiro (para serem comparadas corretamente na heap) e uma
    referência ao objeto Usuario do autor, o que permite mostrar o
    @usuario sem uma nova busca.
    
    """
    def __init__(self, id, autor, data, curtidas, texto):
        """
        Cria o post com os dados do CSV.

        Parâmetros:
            id: id do post.
            autor: objeto Usuario do autor.
            data: data no formato AAAA-MM-DD.
            curtidas: quantidade de curtidas (convertida para inteiro).
            texto: conteúdo do post.

        """
        self.id = int(id)
        self.autor = autor
        self.data = data
        self.curtidas = int(curtidas)
        self.texto = texto