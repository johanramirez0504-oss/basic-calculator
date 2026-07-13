while True:
    print("******************")
    print("*Menú de opciones*")
    print("******************")
    print("""1.Suma
2.Resta
3.Multiplicación
4.División
5.División Entera
6.Potencia
7.Módulo o resto""")
    try:
        x=int(input("\nIntroduce el número de la opción deseada: "))
        if x==1:
            print("\nOpción deseada: Suma.\n")
            x=float(input("Introduzca un número: "))
            x+=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
        elif x==2:
            print("\nOpción deseada: Resta.\n")
            x=float(input("Introduzca un número: "))
            x-=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
        elif x==3:
            print("\nOpción deseada: Multiplicación.\n")
            x=float(input("Introduzca un número: "))
            x*=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
        elif x==4:
            print("\nOpción deseada: División.\n")
            x=float(input("Introduzca un número: "))
            x/=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
        elif x==5:
            print("\nOpción deseada: División Entera.\n")
            x=float(input("Introduzca un número: "))
            x//=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
        elif x==6:
            print("\nOpción deseada: Potencia.\n")
            x=float(input("Introduzca un número: "))
            x**=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
        elif x==7:
            print("\nOpción deseada: Módulo o Resto.\n")
            x=float(input("Introduzca un número: "))
            x%=float(input("Introduzca otro número: "))
            print("El resultado es ",x)
    except ValueError:
        print("Opción inválida.")
    back= True
    while True:
        x=input("¿Desea volver a iniciar? Sí/No: ").capitalize().strip()
        if x=="Sí" or x=="Si":
            print("Reiniciando...")
            break
        elif x=="No":
            print("Apagando programa...")
            back= False
            break
        else:
            print("Elija lo que se le pide.")
            continue
        
    if back==False:
        break
