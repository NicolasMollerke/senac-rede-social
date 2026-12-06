"""
Funções de construção das estruturas de dados a partir dos dados lidos
dos arquivos CSV. Cada função monta uma estrutura e a devolve pronta,
para que a classe RedeSocial apenas as combine.

"""

from estruturas.Hash import TabelaHash
from estruturas.Grafo import Grafo
from py.models.Usuario import Usuario
from estruturas.AVL import AVL

def criar_hash(usuarios_id):
    """
    Cria a tabela hash de usuários, com o @usuario como chave e o objeto
    Usuario como valor.

    Parâmetros:
        usuarios_id: lista de objetos Usuario indexada pelo id.

    Retorno:
        TabelaHash: tabela com todos os usuários.

    """
    hash = TabelaHash()

    for u in usuarios_id:
        if u is None:
            continue

        hash.inserir(u.usuario, u)

    return hash

def criar_grafo(seguidores, direcionado):
    """
    Cria o grafo de conexões a partir das linhas de seguidores.csv. Os
    vértices são os ids dos usuários, como texto.

    Parâmetros:
        seguidores: lista de [seguidor, seguido].
        direcionado: True para o grafo de "quem segue quem" (usado no
                     SUGERIR); False para tratar cada conexão como uma
                     ligação nos dois sentidos (usado no COMUNIDADES).

    Retorno:
        Grafo: grafo com todas as conexões.

    """

    grafo = Grafo(direcionado)

    for s in seguidores:
        seguidor = s[0]
        seguido = s[1]

        grafo.inserir_aresta(seguidor, seguido)

    return grafo

def criar_indice(usuarios):
    """
    Cria a lista de usuários indexada pelo id: a posição i guarda o objeto
    Usuario de id i. Como os ids são inteiros sequenciais (1 a n), o acesso
    é direto, sem necessidade de hash. A posição 0 fica vazia (None).

    Parâmetros:
        usuarios: lista de [id, usuario, nome, data_cadastro].

    Retorno:
        list: objetos Usuario indexados pelo id.

    """
    usuarios_id = [None for i in range(len(usuarios) + 1)]

    for u in usuarios:
        id_usuario = int(u[0])
        usuarios_id[id_usuario] = Usuario(u[0], u[1], u[2], u[3])

    return usuarios_id

def criar_AVL(posts):
    """
    Cria a árvore AVL de posts indexada pela data. Cada nó representa uma
    data e guarda todos os posts publicados nela.

    Parâmetros:
        posts: lista de objetos Post.

    Retorno:
        AVL: árvore com todos os posts.

    """
    avl =  AVL()

    for p in posts:
        avl.adicionar(p.data, p)

    return avl
