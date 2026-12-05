class TabelaHash:
    """
    Tabela hash com encadeamento separado: cada posição (balde) guarda uma
    lista de pares [chave, lista de objetos]. Começa com 8 baldes e dobra de
    tamanho quando o fator de carga passa de 0.75. Usada para buscar usuários
    por @usuario e para as listas de adjacência do grafo.

    """
    def __init__(self):
        self.tam  = 8
        self.listas = [[] for i in range(self.tam)]
        self.colisoes = 0
        self.chaves = 0

    def funcao_hash(self, chave):
        """
        
        Função hash que calcula o índice do balde onde a chave será guardada.

        A chave é convertida em texto e percorrida caractere a caractere. A cada
        passo, o acumulador é multiplicado por 31 e somado ao código do caractere
        (ord), e o resultado é reduzido com % tam. Devido ao fato da posição do caractere influenciar no resultado reduz a chance de que anagramas caiam no mesmo balde.

        Parâmetros:
            chave: valor a ser espalhado (convertido para texto).

        Retorno:
            int: índice entre 0 e tam - 1.

        Complexidade: O(m), sendo m o número de caracteres da chave.
        
        """
        texto = str(chave)
        acumulador = 0
        for caractere in texto:
            acumulador = (acumulador * 31 + ord(caractere)) % self.tam
        return acumulador
    
    def inserir(self, chave, objeto):

        """

        Insere um objeto na tabela associado a uma chave, usando encadeamento
        para tratar colisões.

        Calcula o balde pela função hash e percorre a lista desse balde. Se a
        chave já existir, o objeto é acrescentado à lista de objetos dela. Se
        não existir, um novo par [chave, [objeto]] é adicionado ao balde; caso
        o balde já tivesse outras chaves, a colisão é contabilizada. Quando o
        fator de carga (chaves / tamanho) passa de 0.75, a tabela é
        redimensionada para manter os baldes curtos.

        Parâmetros:
            chave: chave de acesso.
            objeto: valor a ser guardado junto da chave.

        Complexidade: O(1) em média; O(n) quando há redimensionamento.

        """

        indice = self.funcao_hash(chave)
        balde = self.listas[indice]

        for chave_guardada, objetos in balde:
            if chave_guardada == chave:
                objetos.append(objeto)
                return

        if balde:
            self.colisoes += 1

        balde.append([chave, [objeto]])
        self.chaves += 1

        if self.chaves / self.tam > 0.75:
            self.redimensionar()

    def buscar(self, chave):
        """

        Busca um objeto na Tabela com base no índice calculado pela função Hash.

        Parâmetros:
            chave: chave de acesso a ser buscada

        Retorno:
            list: lista de objetos encontrados no índice

        Complexidade: O(1).

        """
        indice = self.funcao_hash(chave)
        balde = self.listas[indice]
        
        for chave_guardada, objetos in balde:
            if chave_guardada == chave:
                return objetos

        return None

    def listar_itens(self):
        """

        Lista todos os itens da tabela, separando por (chave, lista de objetos)

        Retorno:
            list: lista com todos os itens

        Complexidade: O(tam + n).

        """
        itens = []
        
        for l in self.listas:
            for chave, objetos in l:
                itens.append((chave, objetos))
        return itens

    def redimensionar(self):
        """
        Dobra o tamanho da tabela quando ela atinge o limite. Como o tamanho influencia no resultado da função Hash, precisa fazer o re-hashing com a lista com tamanho atualizado.

        Complexidade: O(n + tam).

        """

        temp = self.listas

        self.tam = self.tam * 2

        self.listas = [[] for i in range(self.tam)]

        for balde in temp:
            for par in balde:
                chave = par[0]
                indice = self.funcao_hash(chave)
                self.listas[indice].append(par)




