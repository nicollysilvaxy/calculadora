calculadora = []
    
while True:
    print("\n------CALCULADORA------")
    print("1- soma          ➕")
    print("2- divisão       ➗")
    print("3- multiplicação ✖️ ")
    print("4- subtração     ➖")
    print("0- sair          🚪")
    

    escolha = input("Escolha a operação: ")

    if escolha == "0":
        print("Saindo da calculadora...")
        break

    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))

    if escolha == "1":
        resultado = n1 + n2
        print(f"{n1} + {n2} = {resultado}")
    elif escolha == "2":
        resultado = n1 / n2
        print(f"{n1} / {n2} = {resultado}")
    elif escolha == "3":
        resultado = n1 * n2
        print(f"{n1} x {n2} = {resultado}")
    elif escolha == "4":
        if n2 != 0:
            resultado = n1 - n2
            print(f"{n1} - {n2} = {resultado}")
        else:
            print("Erro: divisão por zero não é permitida!")
    else:
        print("Opção inválida, tente novamente!")
    
    
    
