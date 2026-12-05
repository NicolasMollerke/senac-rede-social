from estruturas.Hash import TabelaHash
from estruturas.Grafo import Grafo
from Usuario import Usuario
from estruturas.AVL import AVL

def carregar_estruturas(usuarios, seguidores, post):
    tabelas = criar_hash

def criar_hash(usuarios_id):
    hash = TabelaHash()

    for u in usuarios_id:
        if u is None:
            continue

        hash.inserir(u.usuario, u)

    return hash

def criar_grafo(seguidores, direcionado):

    grafo = Grafo(direcionado)

    for s in seguidores:
        seguidor = s[0]
        seguido = s[1]

        grafo.inserir_aresta(seguidor, seguido)

    return grafo

def criar_indice(usuarios):
    usuarios_id = [None for i in range(len(usuarios) + 1)]

    for u in usuarios:
        id_usuario = int(u[0])
        usuarios_id[id_usuario] = Usuario(u[0], u[1], u[2], u[3])

    return usuarios_id

def criar_AVL(posts):
    avl =  AVL()

    for p in posts:
        avl.adicionar(p.data, p)

    return avl
