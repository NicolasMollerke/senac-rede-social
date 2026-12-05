class Heap:

    """
    
    Heap de máximo implementada sobre uma lista simples.

    Cada elemento é uma tupla (prioridade, item); o maior valor de
    prioridade fica sempre na posição 0. A árvore binária é guardada
    na própria lista: para o índice i, o pai está em (i - 1) // 2 e
    os filhos em 2i + 1 e 2i + 2. Usada no SUGERIR, nos TOPs e para
    ordenar os tamanhos das comunidades.

    """
    
    def __init__(self):
        self.lista = []

    def tamanho(self):
        """
        Retorna o tamanho atual da Heap

        Retorno:
            int: número de elementos na Heap
        
        """
        return len(self.lista)

    def pai(self, i):
        """
        Calcula o índice do pai de um elemento.

        Parâmetros:
            i: índice do elemento na lista.

        Retorno:
            int: índice do pai (-1 se i for a raiz).

        """
        return (i - 1) // 2

    def filho_esquerda(self, i):
        """
        Calcula o índice do filho da esquerda de um elemento.

        Parâmetros:
            i: índice do elemento na lista.

        Retorno:
            int: índice do filho da esquerda (pode estar fora da lista,
            se o filho não existir).

        """
        return (2*i) + 1

    def filho_direita(self, i):
        """
        Calcula o índice do filho da direita de um elemento.

        Parâmetros:
            i: índice do elemento na lista.

        Retorno:
            int: índice do filho da direita (pode estar fora da lista,
            se o filho não existir).

        """
            
        return (2*i) + 2

    def trocar(self, i, j):
        """
        Troca de lugar os elementos de duas posições da lista, usando
        uma variável auxiliar para não perder nenhum dos valores.

        Parâmetros:
            i: índice do primeiro elemento.
            j: índice do segundo elemento.

        Complexidade: O(1).
    
        """
        temp = self.lista[i]

        self.lista[i] = self.lista[j]

        self.lista[j] = temp

    def vazia(self):
        """
        Indica se a heap não tem elementos.

        Retorno:
            bool: True se a heap estiver vazia.

        Complexidade: O(1).

        """

        return self.tamanho() == 0

    def maior(self, i, j):
        """
        Compara as prioridades (posição 0 da tupla) de dois elementos.

        Parâmetros:
            i: índice do primeiro elemento.
            j: índice do segundo elemento.

        Retorno:
            bool: True se a prioridade em i for estritamente maior que
            a prioridade em j (empates retornam False e não geram troca).

        """

        return self.lista[i][0] > self.lista[j][0]

    def inserir(self, elemento):
        """
        Insere um elemento mantendo a propriedade de heap de máximo
        (todo pai é maior ou igual aos filhos).

        O elemento entra no fim da lista, que é a próxima vaga livre da
        árvore, e depois "sobe": enquanto for maior que o pai, troca de
        lugar com ele.

        Parâmetros:
            elemento: tupla (prioridade, item).

        Complexidade: O(log n), pois sobe no máximo a altura da árvore.

        """

        self.lista.append(elemento)
        atual = self.tamanho() - 1

        while atual > 0 and self.maior(atual, self.pai(atual)):
            self.trocar(atual, self.pai(atual))
            atual = self.pai(atual)

    def remover(self):
        """
        Remove e devolve o elemento de maior prioridade (a raiz).

        O último elemento da lista é movido para a raiz, para não deixar
        um buraco na árvore, e depois desce até a posição correta.

        Retorno:
            tupla: o elemento de maior prioridade, ou None se a heap
            estiver vazia.

        Complexidade: O(log n).

        """
        if self.vazia():
            return None

        topo = self.lista[0]

        ultimo = self.lista.pop()

        if not self.vazia():
            self.lista[0] = ultimo
            self.descer(0)

        return topo

    def descer(self, atual):
        """
        Faz um elemento descer na árvore até que seja maior ou igual aos
        seus filhos, restaurando a propriedade de heap.

        A cada passo, compara o elemento com os dois filhos e troca com o
        MAIOR deles. Trocar com o menor quebraria a regra, pois ele ficaria
        acima de um irmão maior.

        Parâmetros:
            atual: índice de onde o elemento começa a descer.

        Complexidade: O(log n), pois desce no máximo a altura da árvore.

        """
        
        while True:
            maior_pos = atual
            esq = self.filho_esquerda(atual)
            dir = self.filho_direita(atual)

            if esq < len(self.lista) and self.maior(esq, maior_pos):
                maior_pos = esq

            if dir < len(self.lista) and self.maior(dir, maior_pos):
                maior_pos = dir

            if maior_pos == atual:
                break

            self.trocar(atual, maior_pos)

            atual = maior_pos
