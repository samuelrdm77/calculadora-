num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
operacao = input("Digite a operação (+, -, *, /): ")

match operacao:
    case "+":
        resultado = num1 + num2

    case "-":
        resultado = num1 - num2

    case "*":
        resultado = num1 * num2

    case "/":
        resultado = num1 / num2

    case _:
        print("Operação inválida!")
        exit()

print(f"O resultado da operação é: {resultado}")