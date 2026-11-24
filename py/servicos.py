from Hash import TabelaHash
from Grafo import Grafo

def criar_hash(usuarios):
    hash = TabelaHash()

    for u in usuarios:
        hash.inserir(u[1], u)

    return hash

def criar_grafo(seguidores):

    grafo = Grafo(True)

    for s in seguidores:
        seguidor = s[0]
        seguido = s[1]

        grafo.inserir_aresta(seguidor, seguido)

    return grafo

        