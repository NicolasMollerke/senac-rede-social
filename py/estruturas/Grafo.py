from estruturas.Hash import TabelaHash
from estruturas.Heap import Heap

class Grafo:

    """
    
    Grafo representado por lista de adjacência utilizando a TabelaHah própia. O objeto criado pode ser direcionado ou não.

    """
    
    def __init__(self, direcionado=False):
        self.adjacencias = TabelaHash()
        self.vertices = []
        self.direcionado = direcionado


    def inserir_vertice(self, v):
        """
        Insere um vértice no grafo caso ele ainda não exista.

        Parâmetros:
            v: vértice a ser inserido.
        
        """

        if v not in self.vertices:
            self.vertices.append(v)

    def inserir_aresta(self, a, b):
        """
        
        Insere um aresta no grafo com (origem, destino) e caso o grafo não seja direcionado adiciona a volta também (destino, origem).

        Parâmetros:
            a: vértice de origem.
            b: vérice de destino.
        
        """
        
        self.adjacencias.inserir(a, b)

        if not self.direcionado:
            self.adjacencias.inserir(b, a)

        self.inserir_vertice(a)
        self.inserir_vertice(b)

    def obter_seguidos(self, id_usuario):
        """
        
        Obtém os vizinhos do nó através da busca pela Tabela Hahs Adjacencias.

        Parâmetros:
            id_usuario: id do usuario a ser buscado na Hash.

        Retorno:
            list: ids dos vizinhos, ou lista vazia se o vértice não tiver nenhum (usuário isolado ou que não segue ninguém).
        
        """

        seguidos = self.adjacencias.buscar(id_usuario)


        if seguidos:
            return seguidos

        return []

    def sugerir(self, usuario, k):
        """
        
        Cria uma lista com a tupla (id_usuario, contagem), sendo contagem baseada na quantidade
        de pessoas que o usuário segue e que também seguem esse candidato, ou seja, o número
        de conexões em comum.

        Utiliza de uma Heap própria para colcar essa lista .

        Parâmetros:
            usuario: @ do usuario que vai receber as sugestões em ordem decrescente
            k: número de contas que vão ser sugeridas.

        Retorno:
            list: lista decrescente com tuplas de (usuario, contagem).
        
        """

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

    def bfs(self, inicio, visitados):
        """
        
        BFS própria que recebe um vértice de início e, através de uma fila implementada
        com uma lista simples e um índice de frente, visita todos os vértices alcançáveis
        a partir dele, marcando-os na lista de visitados. Devolve a quantidade de vértices
        visitados, que corresponde ao tamanho do componente conexo (comunidade) do vértice
        inicial.

        Parâmetros:
            inicio: id do vértice inicial
            visitados: lista que que indica quais vértices foram visitados através de Booleans

        Retorno:
            int: quantidade de vértices do componente conexo.
        
        """
        fila = [inicio]

        visitados[int(inicio)] = True

        tamanho = 0
        frente = 0

        while frente < len(fila):
            atual = fila[frente]
            frente += 1
            tamanho += 1

            for vizinho in self.obter_seguidos(atual):
                if not visitados[int(vizinho)]:
                    visitados[int(vizinho)] = True
                    fila.append(vizinho)

        return tamanho
