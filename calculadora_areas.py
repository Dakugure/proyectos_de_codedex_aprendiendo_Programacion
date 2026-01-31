#calculadora de áreas en pyton

print("==================")
print("Area Calculator 📐")
print("==================")

print("1) Triangulo")
print("2) Rectangulo")
print("3) Cuadrado")
print("4) Circulo")
print("5) Salir")

#solicitar la figura deseada
figura = str(input("Indique a cual figura desea calcular el área: "))

#ahora voy a solicitar las medidas segun la figura y realizar la logica de cada figura para dar el resultado

if figura == "1":
    print("Indique la altura y base: ")
    #solicitamos las medidas
    altura = float(input("Área: "))
    base = float(input("Base: "))
    #asignamos 
    triangulo = (altura * base) / 2
    print("El área de su triangulo es: ", triangulo)
elif figura == "2":
    print("Indique la Longitud y el Ancho: ")
    longitud = float(input("Longitud: "))
    ancho = float(input("Ancho: "))
    rectangulo = longitud * ancho
    print("El área de su rectangulo es: ", rectangulo)
elif figura == "3":
    print("Indique el lado: ")
    lado = float(input("Lado: "))
    cuadrado = lado ** 2
    print("El área de su cuadrado es: ", cuadrado)
elif figura == "4":
    print("Indique el radio: ")
    pi = 3.14
    radio = float(input("Radio: "))
    circulo = (pi * radio) ** 2
    print("El área de su circulo es: ", circulo)
else:
    print("Cerrando programa...")
    print("Cerrado")
