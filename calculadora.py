#calculadora.py

def sumar(a: float, b: float) -> float:
    return a + b
    
def restar(a: float, b: float) -> float:
    return a - b

def multiplicar(a: float, b: float) -> float:
    return a * b

if __name__ == "__main__":
    print("-- Calculadora v1.0 --")
    num1 = float(input("Primer numero: "))
    num2 = float(input("Segundo numero: "))
    result_suma = sumar(num1, num2)
    result_resta = restar(num1, num2)
    result_multi = multiplicar(num1, num2)
    print(f"Suma: {result_suma}")
    print(f"Restar: {result_resta}")
    print(f"Multiplicacion: {result_multi}")