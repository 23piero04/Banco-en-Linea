def Banco_en_linea():
    print("\n---Banco en Linea---")
    print("1. Depositar")
    print("2. Retirar efectivo")
    print("3. Transferir")
    print("4. Consultar Saldo")
    print("5. Salir")
while True:
    Banco_en_linea()
    Micuenta=str(input)
    Micuenta=1000
    
    opcion=(input("Elige una opcion (1-5):"))
#Opcion1 Mejorarlo que cuando ponga un caracter le diga que debe poner un numero
    if opcion=="1":
        depositar=(input("Elige la cantidad de deposito:"))
        if depositar>=50:
            print("Deposito exitoso")
        else:
            print("La cantidad para hacer un deposito debe ser mayor de 50")

#Opcion 2
    elif opcion=="2":
        Retirar=str and int(input("Ingrese la cantidad que desea retirar:"))
        if Retirar<=Micuenta:
            print("Retiro de efectivo exitoso")
        else:
            print("Saldo insuficiente")

#Opcion3
    elif opcion=="3":
        Transferir=str and int(input("Ingrese la cantidad que desea tranfesrir:"))
        if Transferir>=0:
            print("Su tranferencia ha sido exitosa")
        else:
            print("No se puede mandar esa cantidad")

#opcion4
    elif opcion=="4":
        Consultar=str and int(input("Ingrese su cuenta bancaria:"))
        print(f"Su saldo es de:{Micuenta}PEN ")
#opcion5
    elif opcion=="5":
        print("¡Hasta luego¡")
        break
    else:
        print("Opcion no valida. intenta otra vez.")

    

