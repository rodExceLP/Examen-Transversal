
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    }
        

def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
        except ValueError:
            print("ingrese una opcion valida (1 a 6): ")

def val_texto(texto):
    return texto.strip != ""

def val_clasificacion(clasificacion):
    return clasificacion in ("E", "T", "M")

def val_multi(multi):
    if multi in ("s", "n") == "s":
        return True
    return False

def val_mayor_0(valor):
    if valor == 0:
        return True
    return False

def val_mayor_igual_0(valor):
    if valor >= 0:
        return True
    return False

def buscar_codigo(codigo, juegos):
    codigo = codigo.upper()
    for clave in juegos:
        if clave.upper() == codigo:
            return True
    return False

def stock_plataforma(plataforma, juegos, inventario):
    total = 0
    plataforma = plataforma.upper()
    for clave in juegos:
        if juegos[clave][1] == plataforma:
            total += inventario[clave][1]
            return total
    return print("no se ha encontrado ese juegos en esa plataforma")

def busqueda_juegos(p_min, p_max, inventario, juegos):
    lista = []       




def eliminar_juego(codigo, juegos, inventario):
    buscar_codigo(codigo, juegos)
    if buscar_codigo(codigo, juegos) == True:
        del juegos[codigo]
        del inventario[codigo]
        return True
    return False

def actualizar_precio(codigo,nuevo_precio, inventario):
    
    buscar_codigo(codigo, inventario)
    codigo = codigo.upper()
    if buscar_codigo(codigo, inventario) == True:
        inventario[codigo][0]
        return True
    return False

menu()

while True:
        try:
            opcion = leer_opcion()
            match opcion:
                case 1:
                    plataforma = input("Ingrese plataforma de juego: ").upper()
                    print(stock_plataforma(plataforma, juegos, inventario))
                case 2:
                    pass
                case 3:
                    pass
                case 4:
                    pass
                case 5:
                    codigo = input("ingrese codigo de juego: ")
                    eliminar_juego(codigo, juegos, inventario)
                    if True:
                        print("juego eliminado")
                    else:
                        print("El codigo no existe")
                case 6:
                    print("Programa finalizado.")
                    break
        except ValueError:
            print("ingrese un valor entero")
