N = int(input())

for _ in range(N):
    texto = input()
    resultado = []
    i = 0 


    while i < len(texto):
        #Referente aos zeros

        if texto[i] == "0":
            inicio = i

            while i < len(texto) and texto[i] == "0":
                i += 1
            quantidade = i - inicio

            if quantidade >= 3:
                while quantidade > 255:
                    resultado.append('#')
                    resultado.append(chr(255))

                    quantidade -= 255
                    resultado.append('#')
                    resultado.append(chr(quantidade))
                else:
                    resultado.append('0' * quantidade)
#Referente aos espaços
        if texto[i] == " ":
            inicio = i

            while i < len(texto) and texto[i] == " ":
                i += 1
            quantidade = i - inicio

            if quantidade >= 3:
                while quantidade > 255:
                    resultado.append('$')
                    resultado.append(chr(255))

                    quantidade -= 255
                    resultado.append('$')
                    resultado.append(chr(quantidade))
                else:
                    resultado.append('0' * quantidade)
            else:
                resultado.append(texto[i])

    print(''.join(resultado))