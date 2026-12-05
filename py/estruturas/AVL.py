from estruturas.No import No

class AVL:
    def __init__(self):
        self.raiz = None

    def altura(self, no): 
        if no is None:
            return 0

        return no.altura

    def atualizar_altura(self, no):
        maior = max(self.altura(no.filho_esq), self.altura(no.filho_dir))

        no.altura = 1 + maior

    def fator(self, no):
        return self.altura(no.filho_esq) - self.altura(no.filho_dir)

    def rotacao_direita(self, z):
        y = z.filho_esq
        z.filho_esq = y.filho_dir
        y.filho_dir = z
        self.atualizar_altura(z)
        self.atualizar_altura(y)
        return y

    def rotacao_esquerda(self, z):
        y = z.filho_dir
        z.filho_dir = y.filho_esq
        y.filho_esq = z
        self.atualizar_altura(z)
        self.atualizar_altura(y)
        return y 

    def inserir(self, no, data, post):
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