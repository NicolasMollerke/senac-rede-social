"""
Atividade Final - AED II - Rede Social.

api.py: interface de linha de comando (API). Lê os argumentos, chama o
método correspondente da RedeSocial e mostra o resultado em texto ou em
JSON (opção --json). Não contém estruturas de dados: a lógica fica na
RedeSocial e na pasta estruturas/.

Todo comando produz uma lista de registros, e cada registro é uma lista
de pares (campo, valor). A função mostrar() transforma esses registros
em texto ou em JSON, então nenhum comando precisa formatar a saída.
"""
import json
import sys

import aedlib
from models.RedeSocial import RedeSocial


AJUDA = """Comandos disponíveis:
  buscar <@usuario>              Dados de um usuário
  sugerir <@usuario> <k>         Até k sugestões de quem seguir
  comunidades                    Comunidades da rede e usuários isolados
  posts-entre <data1> <data2>    Posts entre as datas (AAAA-MM-DD)
  top-seguidos <k>               Os k usuários com mais seguidores
  top-curtidos <k>               Os k posts com mais curtidas
  ranking [--limite N]           Ranking por engajamento (padrão: 20)
  ajuda                          Mostra esta ajuda

Opção: --json (saída em JSON válido)

Exemplo: python3 py/main.py sugerir @ana_moreira 5 --json
"""


def erro(mensagem):
    """Mostra a mensagem de erro e encerra o programa com código 1."""
    print("Erro: " + mensagem, file=sys.stderr)
    sys.exit(1)


def ler_k(texto, nome="k"):
    """Converte o parâmetro para inteiro maior que zero, ou encerra com erro."""
    if not texto.isdigit() or int(texto) == 0:
        erro(f"{nome} deve ser um número inteiro maior que zero (recebido: '{texto}').")
    return int(texto)


def validar_data(texto):
    """Confere se a data tem o formato AAAA-MM-DD, ou encerra com erro."""
    partes = texto.split("-")
    if (len(texto) != 10 or len(partes) != 3
            or not (partes[0] + partes[1] + partes[2]).isdigit()
            or not 1 <= int(partes[1]) <= 12
            or not 1 <= int(partes[2]) <= 31):
        erro(f"data mal formatada '{texto}'. Use o formato AAAA-MM-DD.")
    return texto


def mostrar(registros, usar_json):
    """
    Mostra uma lista de registros em texto (um registro por linha) ou em
    JSON (uma lista de objetos). Cada registro é uma lista de pares
    (campo, valor). O JSON é montado como texto, sem dict, e o json.dumps
    é usado só para escrever cada valor com aspas e escapes corretos.
    """
    if usar_json:
        objetos = []
        for registro in registros:
            campos = []
            for campo, valor in registro:
                campos.append(json.dumps(campo) + ": "
                              + json.dumps(valor, ensure_ascii=False))
            objetos.append("{" + ", ".join(campos) + "}")
        print("[" + ", ".join(objetos) + "]")
    else:
        if len(registros) == 0:
            print("Nenhum resultado encontrado.")
        for registro in registros:
            campos = []
            for campo, valor in registro:
                campos.append(f"{campo}: {valor}")
            print(" | ".join(campos))


def executar_comando(rede, comando, args):
    """
    Chama o método da RedeSocial pedido e devolve o resultado como uma
    lista de registros. Encerra com erro se os parâmetros forem inválidos.
    """
    if comando == "buscar" and len(args) == 1:
        u = rede.buscar(args[0])
        if u is None:
            erro(f"usuário '{args[0]}' não encontrado.")
        return [[("usuario", u.usuario), ("nome", u.nome),
                 ("cadastro", u.data_cadastro), ("segue", u.seguindo),
                 ("seguidores", u.seguidores), ("posts", u.posts)]]

    if comando == "sugerir" and len(args) == 2:
        k = ler_k(args[1])
        sugestoes = rede.sugerir(args[0], k)
        if sugestoes is None:
            erro(f"usuário '{args[0]}' não encontrado.")
        registros = []
        for u, contagem in sugestoes:
            registros.append([("usuario", u.usuario),
                              ("conexoes_em_comum", contagem)])
        return registros

    if comando == "comunidades" and len(args) == 0:
        tamanhos, isolados = rede.comunidades()
        registros = []
        for i in range(len(tamanhos)):
            registros.append([("comunidade", i + 1), ("tamanho", tamanhos[i])])
        registros.append([("total_comunidades", len(tamanhos)),
                          ("isolados", isolados)])
        return registros

    if comando == "posts-entre" and len(args) == 2:
        d1 = validar_data(args[0])
        d2 = validar_data(args[1])
        if d1 > d2:
            erro("a data inicial é maior que a data final.")
        posts = rede.posts_entre(d1, d2)
        registros = []
        for p in posts:
            registros.append([("data", p.data), ("autor", p.autor.usuario),
                              ("curtidas", p.curtidas), ("texto", p.texto)])
        registros.append([("posts_encontrados", len(posts))])
        return registros

    if comando == "top-seguidos" and len(args) == 1:
        registros = []
        for seguidores, u in rede.top_seguidos(ler_k(args[0])):
            registros.append([("usuario", u.usuario), ("seguidores", seguidores)])
        return registros

    if comando == "top-curtidos" and len(args) == 1:
        registros = []
        for curtidas, p in rede.top_curtidos(ler_k(args[0])):
            registros.append([("curtidas", curtidas), ("data", p.data),
                              ("autor", p.autor.usuario), ("texto", p.texto)])
        return registros

    if comando == "ranking" and (len(args) == 0 or
                                 (len(args) == 2 and args[0] == "--limite")):
        limite = 20
        if len(args) == 2:
            limite = ler_k(args[1], "--limite")
        ranking = rede.ranking()
        registros = []
        for i in range(min(limite, len(ranking))):
            u = ranking[i]
            registros.append([("posicao", i + 1), ("usuario", u.usuario),
                              ("engajamento", u.engajamento())])
        return registros

    # Comando desconhecido ou com parâmetros errados.
    print(f"Erro: comando ou parâmetros inválidos: {comando} {' '.join(args)}\n",
          file=sys.stderr)
    print(AJUDA, file=sys.stderr)
    sys.exit(1)


def main():
    """
    Lê os argumentos, monta a RedeSocial, executa o comando e mostra o
    resultado. Termina com código 0 em caso de sucesso e 1 em caso de erro.
    """
    usar_json = "--json" in sys.argv
    args = []
    for a in sys.argv[1:]:
        if a != "--json":
            args.append(a)

    if len(args) == 0 or args[0] == "ajuda":
        print(AJUDA)
        sys.exit(0)

    usuarios, seguidores, posts = aedlib.social_carregar_dados()
    rede = RedeSocial(usuarios, seguidores, posts)

    registros = executar_comando(rede, args[0], args[1:])
    mostrar(registros, usar_json)
    sys.exit(0)