while True:
    while True:
        try:
            numero = float(input("Digite um número: "))
            break
        except ValueError:
            print("Digite um número válido!")

    while True:
        try:
            segundo_numero = float(input("Digite o segundo número: "))
            break
        except ValueError:
            print("Digite um número válido!")

    operacoes = ["soma", "subtração", "multiplicação", "divisão"]

    menu = [f"{i} - {operacao}" for i, operacao in enumerate(operacoes, start=1)]

    for opcao in menu:
        print(opcao)

    escolha = input("Escolha uma operação: ")

    soma = lambda x, y: x + y
    subtracao = lambda x, y: x - y
    multiplicacao = lambda x, y: x * y
    divisao = lambda x, y: x / y

    if escolha == "1":
        resultado = soma(numero, segundo_numero)
        print(f"O resultado da soma é: {resultado}")

    elif escolha == "2":
        resultado = subtracao(numero, segundo_numero)
        print(f"O resultado da subtração é: {resultado}")

    elif escolha == "3":
        resultado = multiplicacao(numero, segundo_numero)
        print(f"O resultado da multiplicação é: {resultado}")

    elif escolha == "4":
        while segundo_numero == 0:
            try:
                segundo_numero = float(input("Digite um segundo número diferente de zero: "))
            except ValueError:
                print("Digite um número válido!")

        resultado = divisao(numero, segundo_numero)
        print(f"O resultado da divisão é: {resultado}")

    else:
        print("Opção inválida!")

    continuar = input("Deseja realizar outra operação? (s/n): ").lower()

    if continuar != "s":
        print("Calculadora encerrada. Até mais!")
        break