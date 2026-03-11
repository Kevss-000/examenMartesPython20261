import random

# -----------------------------
# LISTAS PRINCIPALES
# -----------------------------

usuarios_registrados = []
usuarios_servicio = []
lecturas = []

# -----------------------------
# REGISTRO DE USUARIO
# -----------------------------
def registrar_usuario():

    print("\n--- REGISTRO ---")

    correo = input("Ingrese correo: ")
    password = input("Ingrese contraseña: ")

    usuario = {
        "correo": correo,
        "password": password
    }

    usuarios_registrados.append(usuario)

    print("Usuario registrado correctamente")


# -----------------------------
# LOGIN
# -----------------------------
def login_usuario():

    intentos = 3

    while intentos > 0:

        print("\n--- LOGIN ---")

        correo = input("Correo: ")
        password = input("Contraseña: ")

        for usuario in usuarios_registrados:

            if usuario["correo"] == correo and usuario["password"] == password:

                print("Login exitoso")
                return True

        intentos -= 1
        print("Credenciales incorrectas. Intentos restantes:", intentos)

    print("Cuenta bloqueada temporalmente")
    return False


# -----------------------------
# GENERAR 500 REGISTROS
# -----------------------------
def generar_lecturas():

    for i in range(500):

        numero = random.randint(50,500)
        lecturas.append(numero)

    print("500 lecturas generadas")


# -----------------------------
# CREAR 10 USUARIOS SERVICIO
# -----------------------------
def crear_usuarios_servicio():

    for i in range(1,11):

        consumos = []

        for j in range(30):
            consumos.append(random.randint(50,500))

        usuario = {
            "id": i,
            "nombre": "Usuario"+str(i),
            "documento": 1000+i,
            "estrato": random.randint(1,6),
            "consumoEnergetico": consumos,
            "estado": "ACTIVO"
        }

        usuarios_servicio.append(usuario)

    print("10 usuarios del servicio creados")


# -----------------------------
# ORDENAR USUARIOS POR CONSUMO
# -----------------------------
def ordenar_usuarios():

    usuarios_servicio.sort(key=lambda x: sum(x["consumoEnergetico"]))

    print("\nUsuarios ordenados por consumo:")

    for u in usuarios_servicio:

        total = sum(u["consumoEnergetico"])

        print(u["nombre"], "- Consumo:", total, "KWH")


# -----------------------------
# GESTIONAR LISTA (METODOS)
# -----------------------------
def gestionar_usuarios():

    print("\n--- GESTIONAR USUARIOS ---")

    print("1 Insertar usuario")
    print("2 Eliminar primer usuario")
    print("3 Eliminar último usuario")
    print("4 Mostrar usuarios")

    opcion = input("Seleccione: ")

    if opcion == "1":

        nuevo = {
            "id": 99,
            "nombre": "NuevoUsuario",
            "documento": 9999,
            "estrato": 3,
            "consumoEnergetico": [100]*30,
            "estado": "ACTIVO"
        }

        usuarios_servicio.insert(0,nuevo)

        print("Usuario insertado")

    elif opcion == "2":

        if usuarios_servicio:
            usuarios_servicio.remove(usuarios_servicio[0])
            print("Usuario eliminado")

    elif opcion == "3":

        if usuarios_servicio:
            usuarios_servicio.pop()
            print("Último usuario eliminado")

    elif opcion == "4":

        for u in usuarios_servicio:
            print(u["nombre"], "-", u["estado"])


# -----------------------------
# MENU DEL SISTEMA
# -----------------------------
def menu_sistema():

    while True:

        print("\n--- MENU ---")
        print("1 Gestionar usuarios del servicio")
        print("2 Ordenar usuarios por consumo")
        print("3 Salir")

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            gestionar_usuarios()

        elif opcion == "2":
            ordenar_usuarios()

        elif opcion == "3":
            print("Saliendo del sistema")
            break

        else:
            print("Opción inválida")


# -----------------------------
# MENU PRINCIPAL
# -----------------------------
def menu_principal():

    while True:

        print("\n--- SISTEMA ---")
        print("1 Registrar usuario")
        print("2 Login")
        print("3 Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registrar_usuario()

        elif opcion == "2":

            acceso = login_usuario()

            if acceso:

                generar_lecturas()
                crear_usuarios_servicio()
                menu_sistema()

        elif opcion == "3":

            print("Programa finalizado")
            break

        else:
            print("Opción inválida")


# -----------------------------
# EJECUCION DEL PROGRAMA
# -----------------------------
menu_principal()