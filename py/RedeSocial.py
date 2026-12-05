from Hash import TabelaHash
from Grafo import Grafo
from servicos import criar_hash, criar_grafo, criar_indice
from Usuario import Usuario

class RedeSocial:
    def __init__(self, usuarios, seguidores, posts):
        self.usuarios_id = criar_indice(usuarios)
        self.tabela_usuarios = criar_hash(self.usuarios_id)

        self.grafo = criar_grafo(seguidores)

        self.definir_seguidores(seguidores)
        self.definir_posts(posts)
        

    def definir_seguidores(self, seguidores):
        for s in seguidores:
            seguido = int(s[1])
            self.usuarios_id[seguido].seguidores += 1

            seguidor = int(s[0])
            self.usuarios_id[seguidor].seguindo += 1

    def definir_posts(self, posts):
        for p in posts:
            self.usuarios_id[int(p[1])].posts += 1


    def buscar(self, nome):
        user = self.tabela_usuarios.buscar(nome)

        if user:
            final = user[0]

            return final

        return None

    def sugerir(self, nome, k):
        user = self.buscar(nome)

        if user is None:
            return None

        sugestoes = self.grafo.sugerir(str(user.id), k)

        final = []

        for s in sugestoes:
            final.append((self.usuarios_id[int(s[1])], s[0]))

        return final

