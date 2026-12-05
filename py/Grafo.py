from Hash import TabelaHash
from Heap import Heap

class Grafo:
    def __init__(self, direcionado=False):
        self.adjacencias = TabelaHash()
        self.vertices = []
        self.direcionado = direcionado


    def inserir_vertice(self, v):
        if v not in self.vertices:
            self.vertices.append(v)

    def inserir_aresta(self, a, b):
        self.adjacencias.inserir(a, b)

        if not self.direcionado:
            self.adjacencias.inserir(b, a)

        self.inserir_vertice(a)
        self.inserir_vertice(b)

    def obter_seguidos(self, usuario):
        seguidos = self.adjacencias.buscar(usuario)

        if seguidos:
            return seguidos

        return []

from Hash import TabelaHash
from Heap import Heap

class Grafo:
    def __init__(self, direcionado=False):
        self.adjacencias = TabelaHash()
        self.vertices = []
        self.direcionado = direcionado


    def inserir_vertice(self, v):
        if v not in self.vertices:
            self.vertices.append(v)

    def inserir_aresta(self, a, b):
        self.adjacencias.inserir(a, b)

        if not self.direcionado:
            self.adjacencias.inserir(b, a)

        self.inserir_vertice(a)
        self.inserir_vertice(b)

    def obter_seguidos(self, usuario):
        seguidos = self.adjacencias.buscar(usuario)

        if seguidos:
            return seguidos

        return []

    def sugerir(self, usuario, k):

        seguidos = self.obter_seguidos(usuario)

        sugestoes = TabelaHash()

        for s in seguidos:
            suges = self.obter_seguidos(s)

            for i in suges:
                if i != usuario and i not in seguidos:
                    contagem = sugestoes.buscar(i)

                    if contagem is None:
                        sugestoes.inserir(i, 1)
                    else:
                        contagem[0] += 1

        escolhas = Heap()
        
        candidatos = sugestoes.listar_itens()

        for id_candidato, peso in candidatos:
            escolhas.inserir((peso[0], id_candidato))

        
        resultado = []

        while len(resultado) < k and not escolhas.vazia():
            resultado.append(escolhas.remover())

        return resultado

    def listar(self, limite=None):
        for i, v in enumerate(self.vertices):
            if limite is not None and i >= limite:
                break
            print(f"{v} -> {self.obter_seguidos(v)}")


    def listar(self, limite=None):
        for i, v in enumerate(self.vertices):
            if limite is not None and i >= limite:
                break
            print(f"{v} -> {self.obter_seguidos(v)}")
