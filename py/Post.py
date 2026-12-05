class Post:
    def __init__(self, id, autor, data, curtidas, texto):
        self.id = id
        self.autor = autor
        self.data = data
        self.curtidas = int(curtidas)
        self.texto = texto