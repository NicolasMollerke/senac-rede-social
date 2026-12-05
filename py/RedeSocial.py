from estruturas.MergeSort import MergeSort
from servicos import criar_hash, criar_grafo, criar_indice, criar_AVL
from estruturas.Heap import Heap
from Post import Post

class RedeSocial:
    def __init__(self, usuarios, seguidores, posts):
        self.usuarios_id = criar_indice(usuarios)
        self.tabela_usuarios = criar_hash(self.usuarios_id)

        self.grafo = criar_grafo(seguidores, True)
        self.grafo_nd = criar_grafo(seguidores, False) 

        self.definir_seguidores(seguidores)
        self.posts = []
        self.definir_posts(posts)

        self.avl = criar_AVL(self.posts)
        

    def definir_seguidores(self, seguidores):
        for s in seguidores:
            seguido = int(s[1])
            self.usuarios_id[seguido].seguidores += 1

            seguidor = int(s[0])
            self.usuarios_id[seguidor].seguindo += 1

    def definir_posts(self, posts):
        for p in posts:
            autor = self.usuarios_id[int(p[1])]

            post = Post(p[0], autor, p[2], p[3], p[4])
            self.posts.append(post)

            autor.posts += 1
            autor.curtidas += int(post.curtidas)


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

    def comunidades(self):
        visitados = [False for _ in range(len(self.usuarios_id))]

        tamanhos = []
        isolados = 0
        
        for u in self.usuarios_id:
            if u is None:
                continue

            if visitados[u.id] is False:
                tamanho = self.grafo_nd.bfs(str(u.id), visitados)

                if tamanho == 1:
                    isolados += 1
                else:
                    tamanhos.append(tamanho)

        heap = Heap()
        
        for t in tamanhos:
            heap.inserir((t, t))

        resultado = []

        while not heap.vazia():
            resultado.append(heap.remover()[0])
        
        return resultado, isolados

    def top_seguidos(self, k):
        heap = Heap()

        for u in self.usuarios_id:
            if u is None:
                continue

            heap.inserir((u.seguidores, u))

        resultado = []

        while len(resultado) < k and not heap.vazia():
            resultado.append(heap.remover())

        return resultado
    
    def top_curtidos(self, k):
        heap = Heap()

        for p in self.posts:
            if p is None:
                continue

            heap.inserir((p.curtidas, p))

        resultado = []

        while len(resultado) < k and not heap.vazia():
            resultado.append(heap.remover())

        return resultado

    def ranking(self):
        usuarios = []

        for u in self.usuarios_id:  
            if u is None:
                continue

            usuarios.append(u)

        ordenador = MergeSort(self.comparar_engajamento)

        return ordenador.ordenar(usuarios)


    def comparar_engajamento(self, user1, user2):
        eng1 = user1.engajamento()
        eng2 = user2.engajamento()

        if eng1 != eng2:
            return eng1 > eng2

        return user1.usuario < user2.usuario

    def posts_entre(self, d1, d2):
        return self.avl.posts_entre(d1, d2)

            



