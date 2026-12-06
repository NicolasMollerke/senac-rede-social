class MergeSort:
    """
    Ordenação por intercalação (Merge Sort), baseada no algoritmo
    apresentado na aula 3 de AED II e adaptada para receber a regra de
    comparação como parâmetro.

    A regra de ordem é recebida no construtor, como uma função
    antes(a, b) que devolve True quando a deve ficar antes de b.
    Assim a mesma classe pode ordenar números, usuários ou posts por
    qualquer critério. Se nenhuma função for passada, ordena do menor
    para o maior usando o operador <.

    Complexidade: O(n log n) em todos os casos.
    """
    def __init__(self, antes=None):
        self.antes = antes

    def comparar(self, a, b):
        """
        Decide se o elemento a deve ficar antes do elemento b.

        Parâmetros:
            a: primeiro elemento.
            b: segundo elemento.

        Retorno:
            bool: True se a deve vir antes de b.

        """
        if self.antes is not None:
            return self.antes(a, b)

        return a < b

    def ordenar(self, lista):
        """
        Ordena uma lista dividindo-a ao meio, ordenando cada metade
        recursivamente e intercalando as duas metades ordenadas.

        Parâmetros:
            lista: lista de elementos a ordenar (não é alterada).

        Retorno:
            list: nova lista com os elementos ordenados.

        Complexidade: O(n log n), pois a lista é dividida ao meio
        log n vezes e cada nível de divisão faz O(n) de intercalação.
        """
        if len(lista) <= 1:
            return lista

        meio = len(lista) // 2            
        metade_esquerda = lista[:meio]    
        metade_direita = lista[meio:]

        esquerda_ordenada = self.ordenar(metade_esquerda)
        direita_ordenada = self.ordenar(metade_direita)

        return self.intercalar(esquerda_ordenada, direita_ordenada)

    def intercalar(self, esquerda, direita):
        """
        Junta duas listas já ordenadas em uma única lista ordenada.

        A cada passo compara o primeiro elemento ainda não usado de cada
        lista e copia para o resultado o que deve vir antes. Quando uma
        das listas acaba, o restante da outra é copiado no final.

        Parâmetros:
            esquerda: lista ordenada.
            direita: lista ordenada.

        Retorno:
            list: lista ordenada com todos os elementos das duas.

        Complexidade: O(n), sendo n o total de elementos das duas listas.
        """
        resultado = []
        indice_esquerda = 0
        indice_direita = 0

        while indice_esquerda < len(esquerda) and indice_direita < len(direita):
            if self.comparar(esquerda[indice_esquerda], direita[indice_direita]):
                resultado.append(esquerda[indice_esquerda])
                indice_esquerda += 1
            else:
                resultado.append(direita[indice_direita])
                indice_direita += 1

        while indice_esquerda < len(esquerda):
            resultado.append(esquerda[indice_esquerda])
            indice_esquerda += 1

        while indice_direita < len(direita):
            resultado.append(direita[indice_direita])
            indice_direita += 1

        return resultado