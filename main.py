print("=== Calculadora ===")

num1 = int(input("digite o primeiro numero: "))
num2 = int(input("digite o segundo numero: "))

operacao = input("escolha a operação (+,-,*,/): ")

if operacao == "+":
    print(f"Resultado: {num1 + num2}")
    
elif operacao == "-":
    print(f"Resultado: {num1 - num2}")
    
elif operacao == "*":
    print(f"Resultado: {num1 * num2}")
    
elif operacao == "/":
    print(f"Resultado: {num1 / num2}")

else:
      print("operação invalida")
