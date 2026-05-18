def simulador_paso_a_paso(cadena):
    pila = []
    # Diccionario corregido: llave es cierre, valor es apertura
    pares = {')': '(', ']': '[', '}': '{'}
    
    print("Iniciando evaluación de: " + cadena)
    print("Presiona enter para avanzar al siguiente carácter")

    for i, caracter in enumerate(cadena):
        input("Próximo carácter: " + caracter + " presiona enter")
        
        # 1. Si es de apertura: se mete en la pila
        if caracter in pares.values():
            pila.append(caracter)
            print("ACCION: " + caracter + " es apertura. Se agrega a la pila.")
            
        # 2. Si es de cierre
        elif caracter in pares.keys():
            # Caso: Pila vacía
            if not pila:
                print("ERROR: Se intentó cerrar con " + caracter + " pero la PILA ESTÁ VACÍA.")
                return
            
            # Caso: Coincide con la cima
            if pila[-1] == pares[caracter]:
                cima = pila.pop()
                print("ACCION: " + caracter + " coincide con la cima " + cima + ". Se extrae.")
            else:
                # Caso: No coincide
                print("ERROR: " + caracter + " NO coincide con la cima " + pila[-1] + ".")
                return
        
        # Mostrar estado actual de la pila (convertimos la lista a string para concatenar)
        print("ESTADO DE LA PILA: " + str(pila))


    
    if not pila:
        print("¡ÉXITO! La pila quedó vacía. La expresión está equilibrada.")
    else:
        print("ERROR: La pila NO quedó vacía. Símbolos pendientes: " + str(pila))


simulador_paso_a_paso("{}[()]")