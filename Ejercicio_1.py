"""
solicitar un numero al usuario, validar el numero ingresado sea par.
para el menu, las opciones A mostrar son:
2. division(validar el 0 como segundo numero)
4. celcius a kelvin(conversion)
6. celcius a fahrenheit
8. obtener IMC(pedir peso(kg) y altura(cm))
10. Saludo final, que tenga buen dia
"""
opc = int(input("Ingrese un numero par que este en la lista: 2. division, 4. celcius a kelvin, 6. celcius a fahrenheit, 8. obtener IMC, 10. Saludo final: "))
match opc:
    case 2:
        num1 = float(input("Ingrese el primer numero para la division: "))
        num2 = float(input("Ingrese el segundo numero para la division (no puede ser 0): "))
        if num2 == 0:
            print("Error: El segundo numero no puede ser 0.")
        else:
            resultado = num1 / num2
            print(f"El resultado de la division es: {resultado:.2f}")
    case 4:
        celsius = float(input("Ingrese la temperatura en Celsius: "))
        kelvin = celsius + 273.15
        print(f"La temperatura en Kelvin es: {kelvin:.2f}")
    case 6:
        celsius = float(input("Ingrese la temperatura en Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"La temperatura en Fahrenheit es: {fahrenheit:.2f}")
    case 8:
        peso = float(input("Ingrese su peso en kg: "))
        altura_cm = float(input("Ingrese su altura en cm: "))
        altura_m = altura_cm / 100
        imc = peso / (altura_m ** 2)
        print(f"Su IMC es: {imc:.1f}")
    case 10:
        print("Que tengas un buen dia")
    case _:
        print("Numero no valido, fuera de lista broski")