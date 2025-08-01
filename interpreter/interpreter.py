# retornar cálculo do user de inteiro para float com 1 cada decimal
# método split de str substitui os dados inteiros para string:
# x, y, z = expression.split(" ")

# exemplo: x y z = inteiro | operação | inteiro

def main():

    calculinho = input("Expression: ")

    x, y, z = calculinho.split()

    x = int(x)
    z = int(z)

    if y == "+":
        resultadinho = x + z
    elif y == "-":
        resultadinho = x - z
    elif y == "*":
        resultadinho = x * z
    elif y == "/":
        resultadinho = x / z

    print(f"{resultadinho:.1f}")

main()
