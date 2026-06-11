def sumar(valor1,valor2):
    resultado = valor1 + valor2
    return resultado
v1 = int(input("Ingrese valor: "))
v2 = int(input("Ingrese valor: "))

def resta(valor1,valor2):
    resultado = valor1 - valor2
    return resultado

print(f"El resultado de la suma es {sumar(v1,v2)}")
print(f"El resultado de la resta es {resta(v1,v2)}")