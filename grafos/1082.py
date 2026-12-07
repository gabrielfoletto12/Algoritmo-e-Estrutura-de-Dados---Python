def estruturagrafos(grafo,inicio,visitados):
    while pilha:
        atual = pilha.pop()
            if atual not in visitados:
                visitados.add(atual)
                componente.append(atual)

                for vizinho in grafo[atual]:
                    if vizinho not in visitados:
                        pilha.append(vizinho)

    return sorted(componente)

casos = int(input())
for caso in range(1, casos + 1):
    V, E = map(int, input().split())
    grafo = {}
    for i in range(V):
        letra = chr(ord('a') + 1)
        grafo[letra] = []

    for _ in range(E):
        A, B = input()
        grafo[A].append(B)
        grafo[B].append(A)

    visitados = set()
    componentes = []
    for vertice in sorted(grafo):
        if vertice not in visitados:
            componente = estruturagrafos(grafo,vertice,visitados)
            componentes.append(componente)

    print(f"Case #{caso}: ")

    for componente in componentes:
        print(",".join(componente) + ",")

    print(f"({len(componentes)} connected components")
    print()
        