class Heap:

    """
    
    Heap de máximo implementada sobre uma lista simples.

    Cada elemento é uma tupla (prioridade, item); o maior valor de
    prioridade fica sempre na posição 0. Usada no SUGERIR, nos TOPs
    e para ordenar os tamanhos das comunidades

    """
    
    def __init__(self):
        self.lista = []

    def tamanho(self):
        return len(self.lista)

    def pai(self, i):
        return (i - 1) // 2

    def filho_esquerda(self, i):
        return (2*i) + 1

    def filho_direita(self, i):
        return (2*i) + 2

    def trocar(self, i, j):
        temp = self.lista[i]

        self.lista[i] = self.lista[j]

        self.lista[j] = temp

    def vazia(self):
        return self.tamanho() == 0

    def maior(self, i, j):
        return self.lista[i][0] > self.lista[j][0]

    def inserir(self, elemento):
        self.lista.append(elemento)
        atual = self.tamanho() - 1

        while atual > 0 and self.maior(atual, self.pai(atual)):
            self.trocar(atual, self.pai(atual))
            atual = self.pai(atual)

    def remover(self):
        if self.vazia():
            return None

        topo = self.lista[0]

        ultimo = self.lista.pop()

        if not self.vazia():
            self.lista[0] = ultimo
            self.descer(0)

        return topo

    def descer(self, atual):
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
