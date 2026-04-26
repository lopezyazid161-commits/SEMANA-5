def ejemplo01():
    num = int(input("Numero enteros: "))

    if num > 0:
        print("Numero positivo")
    else:
        if num < 0:
            print("Negativo")
        else:
            print("Cero")

def ejemplo02():
    base_num = int(input("Numero base: "))
    limite = int(input("Hasta (limite del multiplicador): "))

    for i in range(1, limite +1):
        print(f"{base_num} x {i} = {base_num * i}")

def ejemplo03():
    for i in range(1,11):
        resultado = pow(i,2)
        print(f"{i}^2={resultado}")

def ejemplo04():
    n = int(input("Ingrese un numero positivo: "))

    for i in range(n-1,-1,-1):
        print(i)

if __name__ == "__main__":
    ejemplo01
    ejemplo02
    ejemplo03
    ejemplo04()