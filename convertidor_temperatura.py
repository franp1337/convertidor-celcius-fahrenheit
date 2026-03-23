print('\t*** Conversor temperatura ***')

def menu():
    print("""\n\t1. Convertir de celsius a fahrenheit
\t2. Convertir de fahrenheit a celsius
\t3. Salir""")
def convertir_a_celcius(temperatura):
    return (temperatura - 32) * 5/9
def convertir_a_fahrenheit(temperatura):
    return (temperatura * 9/5) + 32

def solicitar_temperaturas():
    temperatura = float(input("Proporciona la temperatura que desea convertir: "))
    return temperatura

def main():
    salir = False
    while not salir:
        menu()
        try:
            opcion = int(input("Elige la operacion que deseas realizar: "))
        except ValueError:
            print("Elige una opcion valida")
            continue
        if 3 > opcion >= 1:
            temperatura = solicitar_temperaturas()
            if opcion == 1:
                fahrenheit = convertir_a_fahrenheit(temperatura)
                print(f"La temperatura fue convertida a fahrenheit y es el equivalente a : {fahrenheit} grados fahrenheit")
            elif opcion == 2:
                celsius = convertir_a_celcius(temperatura)
                print(f"La temperatura fue convertida a celsius y es el equivalente a : {celsius} grados celsius")
        elif opcion == 3:
            print("Saliendo de la calculadora de temperatura...")
            salir = True
        else:
            print("Introduce una opcion valida")

if __name__ == '__main__':
    main()