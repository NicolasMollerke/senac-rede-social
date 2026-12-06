class Usuario:
    def __init__(self, id, usuario, nome, data_cadastro):
        self.id = int(id)
        self.usuario = usuario
        self.nome = nome
        self.data_cadastro = data_cadastro
        self.seguidores = 0
        self.seguindo = 0
        self.posts = 0
        self.curtidas = 0

    def __str__(self):
        return (
            f"{self.usuario} ({self.nome})\n"
            f"Cadastro:   {self.data_cadastro}\n"
            f"Segue:      {self.seguindo}\n"
            f"Seguidores: {self.seguidores}\n"
            f"Posts:      {self.posts}"
        )

    def engajamento(self):
        """
        
        Função que calcula o engajamento de cada usuário.

        Retorno:
            int: resultado de seguidores × 2 + soma das curtidas dos seus posts
        
        """
        return self.seguidores * 2 + self.curtidas

