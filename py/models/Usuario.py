class Usuario:
    """
    Usuário da rede social.

    Guarda os dados lidos de usuarios.csv (id, @usuario, nome e data de
    cadastro) e as contagens calculadas no carregamento: quantos segue,
    quantos seguidores tem, quantos posts publicou e a soma das curtidas
    desses posts.

    """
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
        """
        Cria o usuário com os dados do CSV e as contagens zeradas.

        Parâmetros:
            id: id do usuário.
            usuario: @usuario, único na rede.
            nome: nome completo.
            data_cadastro: data no formato AAAA-MM-DD.

        """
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

