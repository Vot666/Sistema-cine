peliculas = {
    "Batman": {
        "precio": 18,
        "asientos": 20
    },
    "Avengers": {
        "precio": 22,
        "asientos": 15
    }
}
ingresos = 0
def comprar_entrada(precio, cantidad):
     return precio * cantidad
print("---CINE---")
while True:
    print("1. Ver peliculas")
    print("2. Comprar entrada")
    print("3. Ver ingresos")
    print("4. Salir")
    opcion = int(input("Seleccione una opcion: "))

    match opcion:
        case 1:
            for k, v in peliculas.items():
                print(f"{k} - S/{v['precio']} - {v['asientos']} asientos")

        case 2:
            pelicula = input("Ingrese la pelicula: ")
            if pelicula not in peliculas:
                print("Pelicula equivocada")
                continue
                
            entradas = int(input("¿Cuantas entradas?\n>> "))
            if entradas <= 0:
                print("Ingrese un numero valido")
                continue

            
            if entradas > peliculas[pelicula]["asientos"]:
                    print("Solo quedan", peliculas[pelicula]["asientos"], "asientos")
                    continue

        
            total = comprar_entrada(peliculas[pelicula]["precio"], entradas )
            peliculas[pelicula]["asientos"] -= entradas

            ingresos += total

            print(f"Total: S/{total}")

        case 3:
            print(f"Ingresos totales: S/{ingresos}")

        case 4:
            print("Saliendo del cine...")
            break

        case _:
            print("Opcion invalida.")