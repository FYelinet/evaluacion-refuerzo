def menu():
    print("===== MENÚ DE EJERCICIOS =====")
    print("1. Producción de leche")
    print("2. Sueldo semanal")
    print("3. Conversión de metros a pulgadas")
    print("4. Cálculo de edad")
    print("5. Descuento e IVA")
    print("6. Ahorro anual")
    print("0. Salir")


while True:
    menu()

    opcion = int(input("Seleccione una opción: "))

    match opcion:

        case 1:
            # Ejercicio 1: Producción de leche
            pass

        case 2:
            # Ejercicio 2: Sueldo semanal
            horastrabajadas=float(input("ingrese sus horas trabajadas de la semana:"))
            pagoporhora=float(input("introduce tu pago por hora:"))
            suedosemanal=horastrabajadas*pagoporhora
            print("El sueldo semanal del trabajador es: ", suedosemanal)
            pass

        case 3:
            # Ejercicio 3: Conversión de metros a pulgadas
            num1 = float(input("Ingrese la cantidad a convertir: "))
            metros = 0.0254

            resultado = num1 / metros

            print(f"{resultado:.2f} pulgadas")
            pass

        case 4:
            # Ejercicio 4: Cálculo de edad
            pass

        case 5:
            # Ejercicio 5: Descuento e IVA
            a =float(input("ingrese la cantidad del producto: "))
            producto= (a / 0.20)*0.15
            print("este es tu total a pagar: ", producto )
            pass

        case 6:
            # Ejercicio 6: Ahorro anual
            pass

        case 0:
            print("Programa finalizado.")
            break

        case _:
            print("Opción no válida.")