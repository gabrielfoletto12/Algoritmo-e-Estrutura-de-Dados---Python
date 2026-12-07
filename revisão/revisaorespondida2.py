# Lista usada como fila (FIFO)
fila = []

# Índice que indica a posição do primeiro cliente da fila
inicio = 0

# Quantidade de clientes aguardando
quantidade = 0

# Repete até o usuário digitar 0
while True:
    # Lê a linha e separa em partes (ex: "1 50" -> ["1", "50"])
    entrada = input().split()
    op = entrada[0]  # primeiro valor é o código da operação

    # Operação 0: encerra o programa
    if op == "0":
        break

    # Operação 1 X: adiciona o cliente X ao final da fila
    elif op == "1":
        fila.append(int(entrada[1]))
        quantidade += 1

    # Operação 2: atende o primeiro cliente
    elif op == "2":
        if quantidade == 0:
            # Fila vazia: não há ninguém para atender
            print("Fila vazia")
        else:
            print(fila[inicio])  # mostra quem foi atendido
            inicio += 1          # avança o início (sem usar pop(0))
            quantidade -= 1      # um cliente a menos aguardando

    # Operação 3: mostra o próximo cliente sem alterar a fila
    elif op == "3":
        if quantidade == 0:
            # Fila vazia: não há próximo cliente
            print("Próxima fila vazia")
        else:
            print(fila[inicio])

    # Operação 4: mostra quantos clientes estão aguardando
    elif op == "4":
        print(quantidade)