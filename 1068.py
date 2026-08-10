while True: 
    try: 
        #Dessa forma o input aceita qualquer tipo de dados
        expressao = input()
         
        pilha = []
        correta = True

        for caractere in expressao: 
            if caractere == '(':
                pilha.append(caractere)

            elif caractere == ')':
                if len(pilha) == 0:
                    correta = False
                    break
            


