capacidad = 10

pila1 = [0] * capacidad
pila2 = [""] * capacidad

tope1 = -1
tope2 = -1

def datos_pila1(pila, tope):
    valores = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    for i in range(capacidad):
        tope += 1
        pila[tope] = valores[i]

    return tope

def datos_pila2(pila, tope):
    print("Teclea nombres de animales (Termina con -1)")
    x = ""
    CLAVE = "-1"

    while x != CLAVE:
        entrada = input()
        x = entrada

        if x != CLAVE:
            if tope < capacidad - 1:
                tope += 1
                pila[tope] = x
            else:
                print("Excepcion: pila llena")
                break

    return tope

def impresion(pila, tope, nombre):
    if tope >= 0:
        print(f"\nElementos de {nombre}:")
        while tope >= 0:
            x = pila[tope]
            tope -= 1
            print(x)
    else:
        print("Pila vacia")

def eliminar(pila, tope, nombre):
    print(f"\nEliminando elementos de {nombre}:")
    while tope >= 0:
        x = pila[tope]
        print("Se elimina -> Posicion:", tope, "Valor:", x)
        tope -= 1
    return tope

def main():
    t1 = datos_pila1(pila1, tope1)
    t2 = datos_pila2(pila2, tope2)

    impresion(pila1, t1, "Pila 1")
    impresion(pila2, t2, "Pila 2")

    t1 = eliminar(pila1, t1, "Pila 1")
    t2 = eliminar(pila2, t2, "Pila 2")

if __name__ == "__main__":
    main()
