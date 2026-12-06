from estruturas.MergeSort import MergeSort
from servicos import criar_hash, criar_grafo, criar_indice, criar_AVL
from estruturas.Heap import Heap
from py.models.Post import Post

class RedeSocial:
    """
    Núcleo da rede social: monta todas as estruturas a partir dos dados
    lidos e implementa os comandos do trabalho.

    Estruturas usadas:
        usuarios_id: lista indexada pelo id (acesso direto ao Usuario).
        tabela_usuarios: TabelaHash própria, busca por @usuario (BUSCAR).
        grafo: grafo dirigido de quem segue quem (SUGERIR).
        grafo_nd: grafo não dirigido das mesmas conexões (COMUNIDADES).
        posts: lista de objetos Post (TOP_CURTIDOS).
        avl: árvore AVL de posts indexada por data (POSTS_ENTRE).

    Os métodos devolvem dados (objetos e listas), sem imprimir nada; a
    formatação da saída fica a cargo da interface.

    """
    def __init__(self, usuarios, seguidores, posts):
        """
        Constrói todas as estruturas a partir dos dados dos arquivos CSV.

        Parâmetros:
            usuarios: lista de [id, usuario, nome, data_cadastro].
            seguidores: lista de [seguidor, seguido].
            posts: lista de [id, autor, data, curtidas, texto].

        """
        self.usuarios_id = criar_indice(usuarios)
        self.tabela_usuarios = criar_hash(self.usuarios_id)

        self.grafo = criar_grafo(seguidores, True)
        self.grafo_nd = criar_grafo(seguidores, False) 

        self.definir_seguidores(seguidores)
        self.posts = []
        self.definir_posts(posts)

        self.avl = criar_AVL(self.posts)
        

    def definir_seguidores(self, seguidores):
        """
        Conta, para cada usuário, quantos seguidores tem e quantos segue.
        Cada conexão soma 1 em "seguidores" do seguido e 1 em "seguindo"
        do seguidor.

        Parâmetros:
            seguidores: lista de [seguidor, seguido].
        
        """
        for s in seguidores:
            seguido = int(s[1])
            self.usuarios_id[seguido].seguidores += 1

            seguidor = int(s[0])
            self.usuarios_id[seguidor].seguindo += 1

    def definir_posts(self, posts):
        """
        Cria um objeto Post para cada linha de posts.csv, associando ao
        objeto Usuario do autor, e atualiza no autor a quantidade de posts
        e a soma das curtidas (usada no RANKING).

        Parâmetros:
            posts: lista de [id, autor, data, curtidas, texto].

        """
        for p in posts:
            autor = self.usuarios_id[int(p[1])]

            post = Post(p[0], autor, p[2], p[3], p[4])
            self.posts.append(post)

            autor.posts += 1
            autor.curtidas += int(post.curtidas)


    def buscar(self, nome):
        """
        Procura um usuário pelo @usuario na tabela hash.

        Parâmetros:
            nome: @usuario a ser buscado.

        Retorno:
            Usuario: o objeto com nome, data de cadastro e as contagens de
            seguindo, seguidores e posts; ou None se não existir.

        """
        user = self.tabela_usuarios.buscar(nome)

        if user:
            final = user[0]

            return final

        return None

    def sugerir(self, nome, k):
        """
        Sugere até k pessoas para o usuário seguir ("amigos de
        amigos"), ordenadas pelo número de conexões em comum. A contagem e
        a seleção pela heap são feitas no Grafo; aqui os ids são convertidos
        de volta em objetos Usuario.

        Parâmetros:
            nome: @usuario de quem recebe as sugestões.
            k: quantidade máxima de sugestões.

        Retorno:
            list: tuplas (Usuario sugerido, conexões em comum), da maior
            para a menor contagem; lista vazia se não houver candidatos;
            None se o usuário não existir.

        """
        user = self.buscar(nome)

        if user is None:
            return None

        sugestoes = self.grafo.sugerir(str(user.id), k)

        final = []

        for s in sugestoes:
            final.append((self.usuarios_id[int(s[1])], s[0]))

        return final

    def comunidades(self):
        """
        Encontra os componentes conexos da rede, tratando as
        conexões como não dirigidas, com uma BFS a partir de cada usuário
        ainda não visitado. Usuários sem nenhuma conexão (componente de
        tamanho 1) são contados como isolados, à parte.

        Retorno:
            tupla: (lista dos tamanhos das comunidades, da maior para a
            menor; quantidade de usuários isolados).

        """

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
        """
        K usuários com mais seguidores, usando a heap de
        máximo (insere todos e remove os k maiores).

        Parâmetros:
            k: quantidade de usuários desejada.

        Retorno:
            list: tuplas (seguidores, Usuario), do maior para o menor. Se k
            for maior que o total, devolve todos.

        """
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
        """
        K posts com mais curtidas, usando a heap de
        máximo. Cada Post traz autor, data e texto para a exibição.

        Parâmetros:
            k: quantidade de posts desejada.

        Retorno:
            list: tuplas (curtidas, Post), do maior para o menor. Se k for
            maior que o total, devolve todos.
        """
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
        """
        Ordena todos os usuários por engajamento
        (seguidores × 2 + soma das curtidas) com o Merge Sort próprio.
        Empates são resolvidos pela ordem alfabética do @usuario.

        Retorno:
            list: todos os objetos Usuario, do maior para o menor
            engajamento.

        """
        usuarios = []

        for u in self.usuarios_id:  
            if u is None:
                continue

            usuarios.append(u)

        ordenador = MergeSort(self.comparar_engajamento)

        return ordenador.ordenar(usuarios)


    def comparar_engajamento(self, user1, user2):
        """
        Regra de ordem do ranking, passada ao Merge Sort: maior engajamento
        vem antes; em caso de empate, vem antes o @usuario alfabeticamente
        menor.

        Parâmetros:
            user1: primeiro Usuario.
            user2: segundo Usuario.

        Retorno:
            bool: True se user1 deve aparecer antes de user2.

        """
        eng1 = user1.engajamento()
        eng2 = user2.engajamento()

        if eng1 != eng2:
            return eng1 > eng2

        return user1.usuario < user2.usuario

    def posts_entre(self, d1, d2):
        """
        Posts publicados entre d1 e d2, com as duas datas
        incluídas, em ordem cronológica. A busca é feita na AVL e desce
        apenas pelos ramos que podem conter datas do intervalo.

        Parâmetros:
            d1: data inicial.
            d2: data final.

        Retorno:
            list: objetos Post do intervalo; vazia se não houver posts ou
            se d1 for maior que d2.

        """
        return self.avl.posts_entre(d1, d2)

            



