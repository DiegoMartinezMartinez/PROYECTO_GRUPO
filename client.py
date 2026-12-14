#from restaurante

#elegir que rol eres
restaurante = restaurante("Crustacio Crujuente") 
activo = True

while activo:
    print("Bienvenido al restaurante")
    print("¿Cual es tu rol?")
    print("1. Cliente")
    print("2. Camarero")
    print("3. Manager")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        #Cliente y que funciones puede hacer
        print("Has seleccionado ser un cliente.")
        print("¿Qué deseas hacer?")
        print("1. Ver la carta")
        #salir si no te gusta la carta o pedir y pagar
        print("2. Preguntar alguna duda")
        #crear un bot que resuelva preguntas frecuentes
        print("3. Ir al baño")
        print("4. Salir")

        opcion_cliente = input("Seleccione una opción: ")

        if opcion_cliente == "1":
            #hacerlo mas tarde cuando este definida la carta
            restaurante.mostrar_carta() 
        elif opcion_cliente == "2":
            #hacerlo mas tarde cuando este definida la carta
            print("¿Cuál es tu duda?")
        elif opcion_cliente == "3":
            print("El baño está al fondo a la derecha.")
            print("¿Tienes el código?")
            print("1. Sí")
            print("2. No")
            opcion_cliente_baño = input("Seleccione una opción: ")
            if opcion_cliente_baño == "1":
                print("Acceso concedido, no te olvides de dejarlo limpio.")
            elif opcion_cliente_baño == "2":
                print("ERROR, Acceso denegado.")
        elif opcion_cliente == "4":
            continue
        else:
            print("No te entiendo.")



    elif opcion == "2":
        #Camarero y que funciones puede hacer
        print("Has seleccionado ser un camarero.")
        print("¿Qué deseas hacer?")
        print("1. Registrarse como camarero")
        print("2. Iniciar sesión") #poner iniciar sesión con pin, ver cuenta, ver pedidos, ver mesas disponibles, ver las cuentas del restaurante, cerrar sesión
        print("3. Salir")

        opcion_camarero = input("Seleccione una opción: ")
        if opcion_camarero == "1":
            nombre = input("Ingrese el nombre del camarero: ")
            apellido = input("Ingrese el apellido del camarero: ")
            pinvalido = False
            while not(pinvalido):
                pin1 = input("Ingrese el PIN del camarero: ")
                pin2 = input("Ingrese el PIN de nuevo para confirmarlo: ")
                if pin1 == pin2:
                    pinvalido = True
                    pin = pin1
                else:
                    print("El PIN no coinciden. Intente de nuevo.")
            camarero = camarero(nombre, apellido, pin, restaurante)  
            print(f"Camarero creado: {camarero}")
        elif opcion_camarero == "2":
            nombre = input("Nombre del camarero: ")
            apellido = input("Apellido del camarero: ")
            camarero = restaurante.find_waiter (nombre, apellido)




""""
PRUEBAS 
        elif opcion_camarero == "2":
            nombre = input("Ingrese el nombre del camarero: ")
            apellido = input("Ingrese el apellido del camarero: ")
            camarero = restaurant.find_waiter(nombre, apellido)
            if not camarero:
                print("Camarero no encontrado.")
            elif not verificar_pin(camarero):
                print("PIN incorrecto.")
            else:
                print(f"Bienvenido, {camarero.nombre} {camarero.apellido}.")
                # Aquí puedes agregar las funciones que puede hacer el camarero después de iniciar sesión

    elif opcion == "2":
        nombre = input("Nombre del camarero: ")
        apellido = input("Apellido del camarero: ")
        camarero = restaurant.find_waiter(nombre, apellido)

        if not camarero:
            print("Camarero no encontrado.")
        elif not verificar_pin(camarero):
            print("PIN incorrecto.")
        else:
            print("Tipo de cuenta: 1. Corriente | 2. Ahorros | 3. Crédito")
            tipo = input("Seleccione el tipo de cuenta: ")
            contador_cuentas += 1
            numero_cuenta = str(contador_cuentas)
            if tipo == "1":
                cuenta = BankAccount(numero_cuenta, cliente)
            elif tipo == "2":
                tasa = float(input("Tasa de interés (ej. 0.02 para 2%): "))
                cuenta = SavingsAccount(numero_cuenta, cliente, interest_rate=tasa)
            elif tipo == "3":
                limite = float(input("Límite de crédito (ej. 1000): "))
                tasa = float(input("Tasa de interés (ej. 0.15 para 15%): "))
                cuenta = CreditAccount(numero_cuenta, cliente, credit_limit=limite, interest_rate=tasa)
            else:
                print("Tipo de cuenta no válido.")
                contador_cuentas -= 1
                continue

            print(f"Cuenta creada con éxito -> {cuenta}")



        #Camarero y que funciones puede hacer
        print("Has seleccionado ser un camarero.")
        print("¿Qué deseas hacer?")
        print("1. ")
        print("1. Tomar pedidos")
        print("2. Ver la lista de mesas")
        print("3. Ver la lista de pedidos")
        print("4. Salir")

        opcion_camarero = input("Seleccione una opción: ")

    elif opcion == "3":
        #Manager y que funciones puede hacer
        print("Has seleccionado ser un manager.")
        print("¿Qué deseas hacer?")
        print("1. Ver la lista de empleados")
        print("2. Ver la lista de pedidos")
        print("3. Ver la lista de mesas")
        print("4. Salir")

        opcion_manager = input("Seleccione una opción: ")




"""