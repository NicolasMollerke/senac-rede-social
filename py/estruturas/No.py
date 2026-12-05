class No:
    """
    Nó da árvore AVL de posts.

    Cada nó representa uma data e guarda todos os posts publicados nela,
    evitando nós repetidos para a mesma data. Também guarda a altura da
    sua subárvore, usada para calcular o fator de balanceamento.
    """

    def __init__(self, data):
        self.data = data
        self.posts = []
        self.filho_esq = None
        self.filho_dir = None
        self.altura = 1