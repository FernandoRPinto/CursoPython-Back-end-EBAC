frete = float(input("Digite o valor do frete: "))

def calcular_frete(valor_frete):
    if valor_frete >= 100:
       desconto = valor_frete * 0.10
       valor_final = valor_frete - desconto
       return (valor_final)
    else:
        return ("Frete Pago sem desconto")

resultado = calcular_frete(frete)
print(f"situação do frete: {resultado}")