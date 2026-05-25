#calculadora.py

def sumar(a: float, b: float) -> float:
    return a + b
    
def restar(a: float, b: float) -> float:
    return a - b

def dividir(a: float, b: float) -> float:
    return a / b

def multiplicacion(a: float, b: float) -> float:
    return a - b

if __name__ == "__main__":
    print("Bienvendio")
    print(" ")
    print("Inserte numeros")
    print("Solo numeros no texto")
    num1 = float(input("Primer numero: "))
    num2 = float(input("Segundo numero: "))
    result_suma = sumar(num1, num2)
    result_resta = restar(num1, num2)
    result_dividir = dividir(num1, num2)
    result_multi = multiplicacion(num1, num2)
    
    print(f"Suma: {result_suma}")
    print(f"Restar: {result_resta}")
    print(f"Multiplicacion: {result_multi}")
    print(f"Dividir: {result_dividir}")
