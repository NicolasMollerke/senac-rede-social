# Relatório — Atividade Final de AED II: Rede Social

**Aluno:** Nicolas Fonseca Mollerke

---

## 1. O que foi feito

| Item | Comando | Estrutura usada | Situação |
|---|---|---|---|
| 3.1 | BUSCAR | Tabela hash própria | Completo |
| 3.2 | SUGERIR | Grafo dirigido + heap própria | Completo |
| 3.3 | COMUNIDADES | Grafo não dirigido + BFS própria | Completo |
| 3.4 | POSTS_ENTRE | Árvore AVL própria | Completo |
| 3.5 | TOP_SEGUIDOS / TOP_CURTIDOS | Heap própria | Completo |
| 3.6 | RANKING | Merge Sort próprio | Completo |
| 3.7 | API de linha de comando (bônus) | — | Completo |

---

## 2. Como foi feito

```
py/
|-- main.py              # ponto de entrada: apenas chama a API
|-- api.py               # interface: lê os argumentos, valida os parâmetros,
|                        # chama a RedeSocial e mostra a saída (texto ou JSON)
|-- servicos.py          # funções que constroem cada estrutura (índice, hash,
|                        # grafos e AVL) a partir dos dados lidos
|-- aedlib.py            # leitura dos CSV (fornecido pelo professor)
|-- models/
|   |-- RedeSocial.py    # núcleo: monta as estruturas e implementa os comandos,
|   |                    # devolvendo dados sem imprimir nada
|   |-- Usuario.py       # usuário: dados do CSV, contagens e engajamento
|   `-- Post.py          # post: data, curtidas, texto e referência ao autor
`-- estruturas/
    |-- Hash.py          # TabelaHash com encadeamento e redimensionamento
    |-- Grafo.py         # Grafo por lista de adjacência + sugerir + BFS
    |-- Heap.py          # Heap de máximo
    |-- AVL.py           # Árvore AVL de posts por data + busca por intervalo
    |-- No.py            # Nó da AVL (uma data e seus posts)
    `-- MergeSort.py     # Merge Sort com regra de comparação configurável
```

---

## 3. Escolhas tomadas e por quê

### 3.1 Tabela hash

- Função de hash: polinomial com base 31, aplicada caractere a caractere, com `% tam` a cada passo. O 31 foi escolhido por se um número primo, ímpar e relativamente "grande" para a quantidade de dados, permitindo que se espalhem melhor pela Hash.
- Tratamento de colisões: encadeamento separado (cada balde é uma lista de pares `[chave, lista de objetos]`).
- Tamanho: começa com 8 baldes e dobra quando o fator de carga passa de 0,75 (re-hash de todas as chaves).

### 3.2 Índice de usuários por id

Foi utilizada uma lista simples com os ids devido ao fato deles serem sequencias, permitindo assim uma busca em tempo constante e facilitando a implementação.

### 3.3 Objetos Usuario e Post

Inicialmente estava fazendo sem a utilização de objtos, porem estava enfrentando dificulades no tratamento de dados. A criação desse objetos facilitou o acesso aos seus atributos além de melhorar a organização do código.

### 3.4 Representação do grafo

- Lista de adjacência sobre a TabelaHash própria; vértices = ids dos usuários (texto).
- Dois grafos: dirigido (SUGERIR) e não dirigido (COMUNIDADES).

### 3.5 SUGERIR

As sugestões seguem a ideia de "amigos de amigos": os candidatos são as pessoas seguidas por quem o usuário segue, ou seja, quem está a distância 2 no grafo dirigido.

- **Contagem dos candidatos:** para cada pessoa que o usuário segue, o algoritmo percorre a lista de quem ela segue. Cada candidato encontrado é registrado numa tabela hash auxiliar (a própria `TabelaHash`), com o id como chave e um contador como valor. Na primeira vez, o contador começa em 1; nas seguintes, ele é incrementado. Ao final, o contador de cada candidato é exatamente o número de conexões em comum: quantas pessoas que o usuário segue também seguem aquele candidato. A hash foi usada porque permite localizar o contador de um candidato em O(1) em média, sem percorrer uma lista a cada ocorrência.
- **Exclusões:** antes de contar, cada candidato é comparado com o próprio usuário e com a lista de pessoas que ele já segue. Se for um dos dois, é ignorado, como pede o enunciado.
- **Seleção dos k melhores:** os candidatos são inseridos na heap de máximo como tuplas (conexões em comum, id), com a contagem na primeira posição, que é a usada na comparação. Em seguida, o topo da heap é removido até obter k sugestões ou até a heap esvaziar. Assim, as sugestões saem em ordem decrescente de conexões em comum, e um k maior que o número de candidatos não causa erro: são devolvidos apenas os candidatos existentes.
- **Empates:** o enunciado não define um critério de desempate. Quando dois candidatos têm a mesma quantidade de conexões em comum, a ordem entre eles depende da ordem em que foram inseridos na heap.

### 3.6 BFS e comunidades

- Fila implementada com lista + índice de frente.
- Lista de visitados compartilhada entre as BFS.
- Percorri os usuários ao invés dps grafos para que fosse possível contabilizar usuários isolados.

### 3.7 Heap: máximo ou mínimo?

Fiz a implementação de uma MaxHeap devido ao fato das funções no geral pedirem os resultados maiores (top seguidos, top curtidos) dessa forma o topo é sempre o maior elemento facilitando na remoção para a obtenção de resultados.

### 3.8 AVL em vez de lista ordenada

A utilização de uma AVL facilita a busca por intervalos devido a estrtura padrão de uma árvore binária. Por dividir os números entre maiores e menores ela possibilita uma busca otimizada sem a necessidade de percorre a estrutura inteira. Além disso a inserção de um elemento em uma lista ordenada tem custo O(n) enquanto na AVL O(log n), contribuindo para a otimização do sistema.

### 3.9 Algoritmo de ordenação

Utilizei o Merge Sort por ser um algoritmo que já tenho mais familiaridade além disso ele é mais constante que o Quick Sort por exemplo tendo em vista que possui uma copmplexidade O(n log n) em todos os casos enquanto o Quick Sort por exemplo pode chegar a O(n²).

---

## 4. Complexidade

- **n**: número de elementos guardados na estrutura (chaves na tabela hash, elementos na heap ou itens a ordenar no Merge Sort). Neste trabalho, chega a 2.000 usuários ou 20.000 posts.
- **m**: número de caracteres da chave usada na função de hash (os `@usuario` têm, em geral, menos de 25).
- **V**: número de vértices do grafo (2.000 usuários).
- **E**: número de arestas do grafo (15.000 conexões).
- **d**: número de nós da AVL, ou seja, de datas distintas (669).
- **q**: número de posts devolvidos por uma busca por intervalo.
- **k**: parâmetro do comando (quantidade de resultados pedida).
- **g**: quantas pessoas o usuário segue.
- **S**: soma de quantas pessoas cada um desses segue.
- **c**: número de candidatos (SUGERIR) ou de comunidades (COMUNIDADES).
- **p**: número de posts (20.000).

| Comando | Complexidade | Justificativa |
|---|---|---|
| Carregamento (uma vez, ao iniciar) | O(V + E + p log d) | Índice e hash de usuários em O(V); cada conexão é inserida nos dois grafos e contada em O(1) em média, totalizando O(E); cada um dos p posts é inserido na AVL em O(log d). |
| BUSCAR | O(1) em média | Uma busca na tabela hash pelo `@usuario`. As contagens já estão guardadas no objeto Usuario. |
| SUGERIR | O(S·g + c log c) | Percorre quem cada seguido segue (S candidatos no total), testando cada um contra a lista de seguidos (O(g)) e contando-o na hash auxiliar (O(1) em média). Depois, os c candidatos entram na heap e os k primeiros são removidos, com k ≤ c. |
| COMUNIDADES | O(V + E + c log c) | A BFS visita cada vértice uma vez e cada aresta uma vez de cada lado. Os c tamanhos são ordenados com a heap. |
| POSTS_ENTRE | O(log d + q) | A busca na AVL desce até as pontas do intervalo e visita apenas os nós dentro dele. |
| TOP_SEGUIDOS | O(V log V) | Os V usuários são inseridos na heap e os k primeiros são removidos, com k ≤ V. |
| TOP_CURTIDOS | O(p log p) | Os p posts são inseridos na heap e os k primeiros são removidos, com k ≤ p. |
| RANKING | O(V log V) | Merge Sort sobre os V usuários; o engajamento de cada um é calculado em O(1). |

---

## 5. Testes feitos manualmente

Todos os testes foram executados pela API (`python py/main.py ...`). Os casos de borda pedidos no enunciado estão marcados com "(borda)". Os códigos de saída foram conferidos com `echo $LASTEXITCODE` (PowerShell).

### 5.1 BUSCAR

| Entrada | Saída obtida |
|---|---|
| `buscar @ana_moreira` | Ana Moreira, cadastro 2020-06-14, segue 10, seguidores 5, posts 8. Código de saída 0. |
| (borda) `buscar @naoexiste` | `Erro: usuário '@naoexiste' não encontrado.` Código de saída 1. |

```
$ python py/main.py buscar @ana_moreira
@ana_moreira (Ana Moreira)
Cadastro:   2020-06-14
Segue:      10
Seguidores: 5
Posts:      8
```

### 5.2 SUGERIR

| Entrada | Saída obtida |
|---|---|
| `sugerir @ana_moreira 5` | 5 sugestões, de 5 a 2 conexões em comum (ver abaixo). |
| (borda) `sugerir @ana_moreira 1000` (k maior que o número de candidatos) | Devolve apenas os 69 candidatos existentes, sem erro. |
| (borda) `sugerir @mariana_gomes 5` (usuária isolada: segue 0, seguidores 0) | `Nenhuma sugestão para @mariana_gomes.` Código de saída 0. |
| (borda) `sugerir @naoexiste 5` | `Erro: usuário '@naoexiste' não encontrado.` Código de saída 1. |

```
$ python py/main.py sugerir @ana_moreira 5
Sugestões para @ana_moreira (5):
  1. @pedro_costa2             5 conexões em comum
  2. @bruno_monteiro           3 conexões em comum
  3. @carla_rodrigues4         2 conexões em comum
  4. @rafael_freitas           2 conexões em comum
  5. @felipe_ramos5            2 conexões em comum
```

Observação: o enunciado não define desempate entre candidatos com a mesma contagem; nesses casos, a ordem depende da ordem de inserção na heap.

### 5.3 COMUNIDADES

| Verificação | Resultado |
|---|---|
| Quantidade de comunidades | 18 (sem contar os usuários isolados) |
| Tamanhos (maior para menor) | 930, 620, 310, 8, 8, 8, 7, 6, 6, 6, 5, 5, 4, 4, 4, 4, 4, 3 |
| Usuários isolados | 58 |
| Soma dos tamanhos + isolados = 2.000 | 1.942 + 58 = 2.000 (todos os usuários foram contados exatamente uma vez) |

### 5.4 POSTS_ENTRE

| Entrada | Saída obtida |
|---|---|
| `posts-entre 2025-03-01 2025-03-31` | 922 posts, em ordem cronológica, começando em 2025-03-01. |
| Um dia só (`posts-entre 2025-03-01 2025-03-01`) | 30 posts (confirma que as duas datas do intervalo são incluídas). |
| (borda) intervalo sem posts (`posts-entre 2020-01-01 2020-12-31`) | `Posts encontrados: 0`. Código de saída 0. |
| (borda) datas invertidas (`posts-entre 2025-03-31 2025-03-01`) | `Erro: a data inicial é maior que a data final.` Código de saída 1. |
| (borda) data mal formatada (`posts-entre 2025-3-1 2025-03-31`) | `Erro: data mal formatada '2025-3-1'. Use o formato AAAA-MM-DD.` Código de saída 1. |
| Altura da árvore (balanceamento) | 11 para 669 datas distintas (log2 669 ≈ 9,4). Sem as rotações, inserindo datas em ordem, a árvore poderia chegar a altura 669. |
| Intervalo com todas as datas (2025-01-01 a 2026-12-31) | 20.000 posts, todos em ordem cronológica (nenhum post perdido). |

### 5.5 TOP_SEGUIDOS e TOP_CURTIDOS

| Entrada | Saída obtida |
|---|---|
| `top-seguidos 5` | @nicolas_mendes (110), @renata_pinto (109), @mariana_costa (109), @larissa_moreira (108), @isabela_freitas3 (108). |
| (borda) `top-seguidos 5000` (k maior que o total) | Devolve os 2.000 usuários, sem erro; o último é @gustavo_rocha2, com 0 seguidores. |
| `top-curtidos 5` | Ver abaixo. |
| (borda) `top-curtidos 50000` (k maior que o total) | Devolve os 20.000 posts, sem erro. |

```
$ python py/main.py top-curtidos 5
   1.  2988 curtidas  2025-06-16  @zeca_pinto               De jogo de fim viagem livro café bom árvore cansado estruturas
   2.  1274 curtidas  2025-01-17  @ursula_martins           Sol café finalmente ontem sabe algoritmo ruim
   3.   789 curtidas  2026-06-03  @renata_souza2            Dados viagem algoritmo academia
   4.   747 curtidas  2025-10-04  @mateus_vieira            Fim treino código recomendo muito
   5.   704 curtidas  2026-05-13  @henrique_teixeira3       Hoje algoritmo bug estudei academia heap sol ruim
```

### 5.6 RANKING

| Verificação | Resultado |
|---|---|
| 20 primeiros | Ver abaixo. O primeiro é @zeca_pinto, com engajamento 3012 (7 seguidores × 2 + 2998 curtidas). |
| Desempate alfabético (mesmo engajamento) | @mariana_teixeira e @renata_pinto têm engajamento 458 e aparecem nessa ordem (posições 12 e 13), pois "m" vem antes de "r". O mesmo ocorre com @gabriela_nascimento e @pedro_costa2 (424, posições 16 e 17). |
| Posição de um usuário informado | @ana_moreira está na posição 1138 de 2000, com engajamento 26. |

```
$ python py/main.py ranking --limite 20 --usuario @ana_moreira
   1. @zeca_pinto               engajamento 3012
   2. @ursula_martins           engajamento 1301
   3. @renata_souza2            engajamento 939
   4. @mateus_vieira            engajamento 771
   5. @henrique_teixeira3       engajamento 732
   6. @andre_ferreira           engajamento 670
   7. @joao_rocha               engajamento 653
   8. @patricia_barbosa         engajamento 537
   9. @rafael_rocha             engajamento 531
  10. @eduarda_costa            engajamento 524
  11. @henrique_araujo3         engajamento 475
  12. @mariana_teixeira         engajamento 458
  13. @renata_pinto             engajamento 458
  14. @rafael_araujo2           engajamento 454
  15. @renata_gomes             engajamento 441
  16. @gabriela_nascimento      engajamento 424
  17. @pedro_costa2             engajamento 424
  18. @beatriz_mendes2          engajamento 411
  19. @isabela_freitas3         engajamento 396
  20. @zeca_cardoso4            engajamento 394

@ana_moreira está na posição 1138 de 2000 (engajamento 26).
```

---

## 6. API de linha de comando (bônus)

A API fica em `api.py` e é chamada pelo `main.py`. Ela apenas lê os argumentos, chama os métodos da `RedeSocial` e formata a saída (ver seção 2.4).

### 6.1 Comandos

| Comando | Parâmetros | Exemplo |
|---|---|---|
| `buscar` | `<@usuario>` | `python py/main.py buscar @ana_moreira` |
| `sugerir` | `<@usuario> <k>` | `python py/main.py sugerir @ana_moreira 5` |
| `comunidades` | nenhum | `python py/main.py comunidades` |
| `posts-entre` | `<data1> <data2>` (AAAA-MM-DD) | `python py/main.py posts-entre 2025-03-01 2025-03-31` |
| `top-seguidos` | `<k>` | `python py/main.py top-seguidos 10` |
| `top-curtidos` | `<k>` | `python py/main.py top-curtidos 10` |
| `ranking` | `[--limite N]` (padrão 20), `[--usuario @usuario]` | `python py/main.py ranking --limite 20` |
| `ajuda` | nenhum | `python py/main.py ajuda` |

### 6.2 Opção `--json`

Pode ser usada com qualquer comando e troca a saída legível por JSON válido. Como `dict` é proibido, o JSON é montado como texto pelas funções `objeto_json` e `lista_json`, usando `json.dumps` apenas para escrever cada valor.

```
> python py/main.py top-seguidos 3 --json
[{"usuario": "@nicolas_mendes", "seguidores": 110}, {"usuario": "@renata_pinto", "seguidores": 109}, {"usuario": "@mariana_costa", "seguidores": 109}]
```

### 6.3 Tratamento de erros

Em caso de erro, o programa mostra uma mensagem e termina com código de saída 1; em caso de sucesso, com 0. Um comando inválido também mostra a lista de comandos.

| Situação | Exemplo | Mensagem |
|---|---|---|
| Parâmetro faltando | `buscar` | `Erro: uso: buscar <@usuario>` |
| k não numérico | `sugerir @ana_moreira abc` | `Erro: o parâmetro k deve ser um número inteiro maior que zero (recebido: 'abc').` |
| Data mal formatada | `posts-entre 2025-3-1 2025-03-31` | `Erro: data mal formatada '2025-3-1'. Use o formato AAAA-MM-DD.` |
| Datas invertidas | `posts-entre 2025-03-31 2025-03-01` | `Erro: a data inicial é maior que a data final.` |
| Usuário inexistente | `buscar @naoexiste` | `Erro: usuário '@naoexiste' não encontrado.` |
| Comando inválido | `xpto` | `Erro: comando desconhecido 'xpto'.` + lista de comandos |

### 6.4 Exemplos de execução

```
> python py/main.py buscar @ana_moreira
@ana_moreira (Ana Moreira)
Cadastro:   2020-06-14
Segue:      10
Seguidores: 5
Posts:      8

> echo %errorlevel%
0
```

```
> python py/main.py sugerir @ana_moreira abc
Erro: o parâmetro k deve ser um número inteiro maior que zero (recebido: 'abc').

> echo %errorlevel%
1
```