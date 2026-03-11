import random

# -----------------------------
# LISTAS PRINCIPALES
# -----------------------------
usuarios_registrados = []
usuarios_servicio = []
lecturas = []

# -----------------------------
# REGISTRO
# -----------------------------
def registrar_usuario():

    print("\n--- REGISTRO ---")

    correo = input("Correo: ")
    password = input("Password: ")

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
        password = input("Password: ")

        for usuario in usuarios_registrados:

            if usuario["correo"] == correo and usuario["password"] == password:

                print("Login exitoso")
                return True

        intentos -= 1
        print("Credenciales incorrectas. Intentos restantes:", intentos)

    print("Cuenta bloqueada temporalmente")
    return False


# -----------------------------
# GENERAR 500 LECTURAS
# -----------------------------
def generar_lecturas():

    for i in range(500):

        numero = random.randint(50,500)
        lecturas.append(numero)

    print("500 lecturas generadas")


# -----------------------------
# CREAR 10 USUARIOS DEL SERVICIO
# -----------------------------
def crear_usuarios_servicio():

    estados = ["ACTIVO","SUSPENDIDO"]

    for i in range(1,11):

        consumos = []

        for j in range(30):
            consumos.append(random.randint(80,300))

        usuario = {
            "id": i,
            "nombre": "Usuario"+str(i),
            "documento": random.randint(10000000,99999999),
            "estrato": random.randint(1,6),
            "consumoEnergetico": consumos,
            "estado": random.choice(estados)
        }

        usuarios_servicio.append(usuario)

    print("10 usuarios del servicio creados")


# -----------------------------
# MOSTRAR USUARIOS
# -----------------------------
def mostrar_usuarios():

    print("\nID | NOMBRE | DOCUMENTO | ESTRATO | ESTADO")
    print("------------------------------------------------")

    for u in usuarios_servicio:
        print(u["id"],"|",u["nombre"],"|",u["documento"],"|",u["estrato"],"|",u["estado"])


# -----------------------------
# ORDENAR USUARIOS POR CONSUMO
# -----------------------------
def ordenar_usuarios():

    usuarios_servicio.sort(key=lambda x: sum(x["consumoEnergetico"]))

    print("\n===== USUARIOS ORDENADOS POR CONSUMO =====")

    for usuario in usuarios_servicio:

        total = sum(usuario["consumoEnergetico"])

        print("ID:",usuario["id"])
        print("Nombre:",usuario["nombre"])
        print("Estrato:",usuario["estrato"])
        print("Estado:",usuario["estado"])
        print("Consumo total:",total,"KWH")
        print("---------------------------")


# -----------------------------
# AGREGAR USUARIO (append)
# -----------------------------
def agregar_usuario():

    nombre = input("Nombre: ")
    documento = input("Documento: ")
    estrato = int(input("Estrato (1-6): "))

    consumos = []

    for i in range(30):
        consumos.append(random.randint(80,300))

    usuario = {
        "id": len(usuarios_servicio)+1,
        "nombre": nombre,
        "documento": documento,
        "estrato": estrato,
        "consumoEnergetico": consumos,
        "estado": "ACTIVO"
    }

    usuarios_servicio.append(usuario)

    print("Usuario agregado correctamente")


# -----------------------------
# INSERTAR USUARIO (insert)
# -----------------------------
def insertar_usuario():

    nuevo = {
        "id": 999,
        "nombre": "NuevoUsuario",
        "documento": 12345678,
        "estrato": 3,
        "consumoEnergetico": [100]*30,
        "estado": "ACTIVO"
    }

    usuarios_servicio.insert(0,nuevo)

    print("Usuario insertado al inicio")


# -----------------------------
# ELIMINAR USUARIO (remove)
# -----------------------------
def eliminar_usuario():

    nombre = input("Nombre del usuario a eliminar: ")

    for u in usuarios_servicio:

        if u["nombre"] == nombre:

            usuarios_servicio.remove(u)
            print("Usuario eliminado")
            return

    print("Usuario no encontrado")


# -----------------------------
# ELIMINAR ÚLTIMO USUARIO (pop)
# -----------------------------
def eliminar_ultimo():

    if usuarios_servicio:

        usuarios_servicio.pop()
        print("Último usuario eliminado")

    else:
        print("No hay usuarios")


# -----------------------------
# MENU DEL SISTEMA
# -----------------------------
def menu_sistema():

    while True:

        print("\n--- MENU ---")
        print("1 Mostrar usuarios")
        print("2 Ordenar usuarios por consumo")
        print("3 Agregar usuario")
        print("4 Insertar usuario")
        print("5 Eliminar usuario")
        print("6 Eliminar último usuario")
        print("7 Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            mostrar_usuarios()

        elif opcion == "2":
            ordenar_usuarios()

        elif opcion == "3":
            agregar_usuario()

        elif opcion == "4":
            insertar_usuario()

        elif opcion == "5":
            eliminar_usuario()

        elif opcion == "6":
            eliminar_ultimo()

        elif opcion == "7":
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
# EJECUTAR PROGRAMA
# -----------------------------
menu_principal()