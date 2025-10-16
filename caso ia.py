def Banco_en_linea():
    print("\n---Banco en Linea---")
    print("1. Depositar")
    print("2. Retirar efectivo")
    print("3. Transferir")
    print("4. Consultar Saldo")
    print("5. Salir")

Micuenta = 1000  # saldo inicial

while True:
    Banco_en_linea()
    opcion = input("Elige una opcion (1-5): ")

    if opcion == "1":
        depositar = input("Elige la cantidad de deposito: ")
        if depositar.isdigit():  # verifica que sea un número positivo
            deposito_num = int(depositar)
            if deposito_num >= 50:
                Micuenta += deposito_num
                print(f"Depósito exitoso. Nuevo saldo: {Micuenta}")
            else:
                print("La cantidad para hacer un depósito debe ser mayor de 50")
        else:
            print("Por favor ingresa un número válido.")
    
    elif opcion == "5":
        print("Gracias por usar Banco en Línea. ¡Hasta luego!")
        break

    else:
        print("Opción no válida, intenta de nuevo.")