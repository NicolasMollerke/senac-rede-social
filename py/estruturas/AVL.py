from estruturas.No import No

class AVL:
    """
    Árvore AVL de posts indexada pela data.

    Cada nó representa uma data e guarda a lista de todos os posts
    publicados nela. Após cada inserção, as alturas são atualizadas e,
    se algum nó ficar desbalanceado (fator fora de [-1, 1]), são aplicadas
    rotações, mantendo a altura da árvore em O(log d), sendo d o número
    de datas distintas. Usada no comando POSTS_ENTRE.

    """
    
    def __init__(self):
        """Cria uma árvore vazia (sem raiz)."""
        
        self.raiz = None

    def altura(self, no): 
        """
        
        Obtém a altura do no.

        Parâmetros:
            no: no a ser buscado

        Retorno:
            int: altura do no.
        
        """
        if no is None:
            return 0

        return no.altura

    def atualizar_altura(self, no):
        """
        Recalcula a altura de um nó a partir das alturas dos filhos:
        1 + a maior delas. Deve ser chamada sempre que os filhos do nó
        mudarem (após uma inserção ou rotação).

        Parâmetros:
            no: nó cuja altura será atualizada
        """
        maior = max(self.altura(no.filho_esq), self.altura(no.filho_dir))

        no.altura = 1 + maior

    def fator(self, no):
        """
        Calcula o fator de balanceamento do nó: altura da subárvore
        esquerda menos altura da subárvore direita. Valores maiores que 1
        indicam que o nó está pesado à esquerda; menores que -1, pesado à
        direita.

        Parâmetros:
            no: nó a ser avaliado.

        Retorno:
            int: fator de balanceamento.

        """
        return self.altura(no.filho_esq) - self.altura(no.filho_dir)

    def rotacao_direita(self, z):
        """
        
        Realiza uma rotação simples à direita, na qual o filho esquerdo (y) sobe
        e se torna a nova raiz da subárvore, enquanto o nó desbalanceado (z) desce
        e passa a ser o filho direito de y. A subárvore direita de y, cujos valores
        são maiores que y e menores que z, é transferida para a esquerda de z,
        mantendo a ordem da árvore de busca.

        Parâmetros:
            z: nó desbalanceado

        Retorno:
            No: y, a nova raiz da subárvore.
        
        """
        y = z.filho_esq
        z.filho_esq = y.filho_dir
        y.filho_dir = z
        self.atualizar_altura(z)
        self.atualizar_altura(y)
        return y

    def rotacao_esquerda(self, z):
        """
        
        Realiza uma rotação simples à esquerda, na qual o filho direito (y) sobe
        e se torna a nova raiz da subárvore, enquanto o nó desbalanceado (z) desce
        e passa a ser o filho esquerdo de y. A subárvore esquerda de y, cujos valores
        são maiores que z e menores que y, é transferida para a direita de z,
        mantendo a ordem da árvore de busca.

        Parâmetros:
            z: nó desbalanceado

        Retorno:
            No: y, a nova raiz da subárvore.
        
        """
        y = z.filho_dir
        z.filho_dir = y.filho_esq
        y.filho_esq = z
        self.atualizar_altura(z)
        self.atualizar_altura(y)
        return y 

    def inserir(self, no, data, post):
        """
        
        Insere um post na subárvore enraizada em no, de forma recursiva.

        Compara a data com a do nó atual: se for menor, desce à esquerda; se
        for maior, desce à direita; se for igual, o post é acrescentado à
        lista do nó e nenhum nó novo é criado. Ao chegar em uma posição vazia,
        cria um nó para a nova data.

        Na volta da recursão, atualiza a altura de cada nó e calcula o fator de
        balanceamento. Se o fator sair do intervalo [-1, 1], aplica a rotação
        necessária:
            - fator > 1 e nova data à esquerda do filho esquerdo: rotação à direita;
            - fator > 1 e nova data à direita do filho esquerdo: rotação dupla
            (esquerda no filho, depois direita no nó);
            - fator < -1 e nova data à direita do filho direito: rotação à esquerda;
            - fator < -1 e nova data à esquerda do filho direito: rotação dupla
            (direita no filho, depois esquerda no nó).

        Parâmetros:
            no: raiz da subárvore atual.
            data: data do post.
            post: objeto Post a ser inserido.

        Retorno:
            No: nova raiz da subárvore, que pode ter mudado após uma rotação.

        Complexidade: O(log n), sendo n o número de datas distintas.
        
        """
        if no is None:
            novo = No(data)

            novo.posts.append(post)

            return novo

        
        if data < no.data:
            no.filho_esq = self.inserir(no.filho_esq, data, post)
        elif data == no.data:
            no.posts.append(post)
            return no
        else:
            no.filho_dir = self.inserir(no.filho_dir, data, post)
        
        self.atualizar_altura(no)
        fb = self.fator(no)
        
        if fb > 1:
            if data > no.filho_esq.data: # LR
                no.filho_esq = self.rotacao_esquerda(no.filho_esq)
            return self.rotacao_direita(no) # LL
        if fb < -1: # direita pesada
            if data < no.filho_dir.data: # RL
                no.filho_dir = self.rotacao_direita(no.filho_dir)
            return self.rotacao_esquerda(no) # RR
        return no
    
    def adicionar(self, data, post):
        """
        Insere um post na árvore pela sua data.

        É o método usado pelo resto do programa: chama o inserir recursivo a
        partir da raiz e guarda o resultado de volta em self.raiz, porque uma
        rotação pode trocar o nó que está no topo da árvore.

        Parâmetros:
            data: data do post (AAAA-MM-DD).
            post: objeto Post a ser guardado.
        
        """
        self.raiz = self.inserir(self.raiz, data, post)

    def busca_intervalo(self, no, d1, d2, resultado):
        """
        Percorre em ordem (esquerda, nó, direita) apenas os ramos que podem
        conter datas entre d1 e d2, acrescentando em resultado os posts das
        datas dentro do intervalo. Como o percurso é em ordem, os posts saem
        em ordem cronológica.

        Parâmetros:
            no: raiz da subárvore atual.
            d1: data inicial (incluída).
            d2: data final (incluída).
            resultado: lista onde os posts encontrados são acrescentados.

        Complexidade: O(log n + k), sendo k o número de nós no intervalo.
        """

        if no is None:
            return

        if d1 < no.data:
            self.busca_intervalo(no.filho_esq, d1, d2, resultado)

        if d1 <= no.data <= d2:
            for post in no.posts:
                resultado.append(post)


        if no.data < d2:
            self.busca_intervalo(no.filho_dir, d1, d2, resultado)

    def posts_entre(self, d1, d2):
        """
        Devolve os posts publicados entre d1 e d2, com as duas datas
        incluídas, em ordem cronológica.

        Parâmetros:
            d1: data inicial.
            d2: data final.

        Retorno:
            list: objetos Post do intervalo.

        Complexidade: O(log n + k).
        """
        resultado = []
        self.busca_intervalo(self.raiz, d1, d2, resultado)
        return resultado