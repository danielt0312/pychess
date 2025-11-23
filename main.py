import os
import time

xCoords = ["A", "B", "C", "D", "E", "F", "G", "H"]
yCoords = [str(i + 1) for i in range(8)]

piezasBlancas = ["♜", "♞", "♝", "♛", "♚", "♟"]
piezasNegras = ["♖", "♘", "♗", "♕", "♔", "♙"]

bullet = "∙"
rondas = 1
winner = ""

tablero = [[bullet for i in range(8)] for j in range(8)]

# Definimos las piezas negras y blancas en el tablero
tablero[0][0] = piezasNegras[0]
tablero[0][1] = piezasNegras[1]
tablero[0][2] = piezasNegras[2]
tablero[0][3] = piezasNegras[3]
tablero[0][4] = piezasNegras[4]
tablero[0][5] = piezasNegras[2]
tablero[0][6] = piezasNegras[1]
tablero[0][7] = piezasNegras[0]
for i in range(8):
    tablero[1][i] = piezasNegras[5]

tablero[7][0] = piezasBlancas[0]
tablero[7][1] = piezasBlancas[1]
tablero[7][2] = piezasBlancas[2]
tablero[7][3] = piezasBlancas[3]
tablero[7][4] = piezasBlancas[4]
tablero[7][5] = piezasBlancas[2]
tablero[7][6] = piezasBlancas[1]
tablero[7][7] = piezasBlancas[0]
for i in range(8):
    tablero[6][i] = piezasBlancas[5]

tablero[1][2] = piezasBlancas[1]

# Función que imprime un error 
def error(text):
    os.system("cls")
    print(text)
    # Tres segundos para que el usuario lea la advertencia antes de que se limpie la pantalla
    for i in range(3):
        print(".", end="")
        time.sleep(1)

# Función que valida las coordenadas
def validar(a, b):
    if a not in xCoords and a not in yCoords:
        error("Debes ingresar una coordenada " + b + " correcta")
        return True
    else:
        return False

# Ejecución en tiempo real de ajedrez
while True:
    os.system("cls")
    n = 9
    # Impresión del tablero con las posiciones actuales
    for i in range(8):
        n -= 1
        print(n, end=" ")
        for j in range(8):
            print(tablero[i][j], end="  ")
        print()
    print("  A  B  C  D  E  F  G  H")
    
    if(rondas % 2 != 0):
        print("Juegan Blancas")
    else:
        print("Juegan Negras")

    x = input("Ingresa la coordenada X de la pieza (A-H): ")
    x = x.upper()

    # Valida que 'x' sea una palabra de A a H
    if validar(x, "X"):
        continue
    # Conversión de la letra ingresada a número 
    for i in range(8):
        if(x == xCoords[i]):
            x = i
            i = 0
            break

    y = input("Ingresa la coordenada de Y de la pieza (1-8): ")

    # Valida que 'y' sea un número del 1 al 8
    if validar(y, "Y"):
        continue
    # Convertimos el número ingresado a su equivalente en la matriz
    for i in range(8):
        if(int(y) + i == 8):
            y = i
            i = 0
            break
    
    # Valida que las coordenadas concuerden con que pieza juega (el turno)
    # Turno de las Blancas
    if(rondas % 2 != 0):
        # Validación de que se ingresen las coordenadas que se requieren conforme al turno 
        if(tablero[y][x] not in piezasBlancas):
            error("Debes de ingresar las coordenadas de la pieza que toca en este turno (Juegan Blancas)")
            continue
        elif(tablero[y][x] == bullet):
            error("No hay ninguna pieza jugable en esas coordenadas")
            continue
        else:
            # Validación para las torres
            if(tablero[y][x] == piezasBlancas[0]):
                xx = input("Ingresa a qué coordenada X se moverá la torre (A-H): ")
                xx = xx.upper()

                # Valida que 'x' sea una palabra de A a H
                if validar(xx, "X"):
                    continue
                # Conversión de la letra ingresada a número
                for i in range(8):
                    if(xx == xCoords[i]):
                        xx = i
                        i = 0
                        break

                yy = input("Ingresa a qué coordenada Y se moverá la torre (1-8): ")

                # Valida que 'y' sea un número del 1 al 8
                if validar(yy, "Y"):
                    continue
                # Convertimos el número ingresado a su equivalente en la matriz
                for i in range(8):
                    if(int(yy) + i == 8):
                        yy = i
                        i = 0
                        break
                
                # Validamos que las coordenadas a las que se moverá son diferentes a las originales
                if(x == xx and y == yy):
                    error("La pieza no puede moverse hacia donde ya estaba")
                    continue

                # Para dirigirse hacia arriba o hacia abajo del tablero (Y) 
                if(x == xx):
                    nBlancas = 0
                    nNegras = 0
                    noJuega = 0
                                       
                    if(y < yy):                        
                        for i in range(y + 1, yy + 1):
                            if(tablero[i][x] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[i][x] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[i][x] == bullet):
                                noJuega += 1

                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La torre no puede ir en esa dirección")
                            continue  
                    elif(y > yy):                        
                        for i in range(y - 1, yy - 1, -1):
                            if(tablero[i][x] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[i][x] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[i][x] == bullet):
                                noJuega += 1
                        
                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La torre no puede ir en esa dirección")
                            continue 
                
                # Para dirigirse hacia la izquierda o hacia la derecha del tablero (X)
                elif(y == yy):
                    nBlancas = 0
                    nNegras = 0
                    noJuega = 0
                                       
                    if(x < xx):                        
                        for i in range(x + 1, xx + 1):
                            if(tablero[y][i] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[y][i] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[y][i] == bullet):
                                noJuega += 1

                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La torre no puede ir en esa dirección")
                            continue  
                    elif(x > xx):                        
                        for i in range(x - 1, xx - 1, -1):
                            if(tablero[y][i] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[y][i] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[y][i] == bullet):
                                noJuega += 1
                        
                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La torre no puede ir en esa dirección")
                            continue
                
                else:
                    error("La torre no puede ir en esa dirección")
                    continue
                        
            # Validación para el caballo
            elif(tablero[y][x] == piezasBlancas[1]):
                xx = input("Ingresa a qué coordenada X se moverá el caballo (A-H): ")
                xx = xx.upper()

                # Valida que 'x' sea una palabra de A a H
                if validar(xx, "X"):
                    continue
                # Conversión de la letra ingresada a número
                for i in range(8):
                    if(xx == xCoords[i]):
                        xx = i
                        i = 0
                        break

                yy = input("Ingresa a qué coordenada Y se moverá el caballo (1-8): ")

                # Valida que 'y' sea un número del 1 al 8
                if validar(yy, "Y"):
                    continue
                # Convertimos el número ingresado a su equivalente en la matriz
                for i in range(8):
                    if(int(yy) + i == 8):
                        yy = i
                        i = 0
                        break
                                
                if((abs(xx - x) == 2 and abs(yy - y) == 1 or abs(yy - y) == 2 and abs(xx - x) == 1) and tablero[yy][xx] not in piezasBlancas):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], bullet
                else:
                    error("El caballo no puede ir en esa dirección")
                    continue

            # Validación para el alfil
            elif(tablero[y][x] == piezasBlancas[2]):
                xx = input("Ingresa a qué coordenada X se moverá el alfil (A-H): ")
                xx = xx.upper()

                # Valida que 'x' sea una palabra de A a H
                if validar(xx, "X"):
                    continue
                # Conversión de la letra ingresada a número
                for i in range(8):
                    if(xx == xCoords[i]):
                        xx = i
                        i = 0
                        break

                yy = input("Ingresa a qué coordenada Y se moverá el alfil (1-8): ")

                # Valida que 'y' sea un número del 1 al 8
                if validar(yy, "Y"):
                    continue
                # Convertimos el número ingresado a su equivalente en la matriz
                for i in range(8):
                    if(int(yy) + i == 8):
                        yy = i
                        i = 0
                        break
                
                # Validamos que las coordenadas a las que se moverá son diferentes a las originales
                if(x == xx and y == yy):
                    error("La pieza no puede moverse hacia donde ya estaba")
                    continue
                                
                a = yy
                b = xx
                noJuega = 0
                nBlancas = 0
                nNegras = 0

                # Validaciones de que el alfil va en dirección correcta
                if(xx > x and yy < y):
                    if(xx - x != y - yy):
                        error("El alfil no puede ir en esa dirección")
                        continue

                    while a != y and b != x:
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a += 1
                        b -= 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1
                        
                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("El alfil no puede ir en esa dirección")
                        continue
                elif(xx > x and yy > y):
                    if(xx - x != yy - y):
                        error("El alfil no puede ir en esa dirección")
                        continue

                    while a != y and b != x:
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a -= 1
                        b -= 1
                            

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1

                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("El alfil no puede ir en esa dirección")
                        continue
                elif(xx < x and yy > y):
                    if(x - xx != yy - y):
                        error("El alfil no puede ir en esa dirección")
                        continue

                    while a != y and b != x:                        
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a -= 1
                        b += 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1

                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("El alfil no puede ir en esa dirección")
                        continue
                elif(xx < x and yy < y):
                    if(x - xx != y - yy):
                        error("El alfil no puede ir en esa dirección")
                        continue

                    while a != y and b != x:                        
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a += 1
                        b += 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1

                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("El alfil no puede ir en esa dirección")
                        continue
                elif(xx > x and yy < y):
                    if(xx - x != y - yy):
                        error("El alfil no puede ir en esa dirección")
                        continue
                    
                    while a != yy and b != xx:
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a -= 1
                        b += 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1
                    
                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("El alfil no puede ir en esa dirección")
                        continue
                else:
                    error("El alfil no puede ir en esa dirección")
                    continue
            
            # Validación para la reina
            elif(tablero[y][x] == piezasBlancas[3]):
                xx = input("Ingresa a qué coordenada X se moverá la reina (A-H): ")
                xx = xx.upper()

                # Valida que 'x' sea una palabra de A a H
                if validar(xx, "X"):
                    continue
                # Conversión de la letra ingresada a número
                for i in range(8):
                    if(xx == xCoords[i]):
                        xx = i
                        i = 0
                        break

                yy = input("Ingresa a qué coordenada Y se moverá la reina (1-8): ")

                # Valida que 'y' sea un número del 1 al 8
                if validar(yy, "Y"):
                    continue
                # Convertimos el número ingresado a su equivalente en la matriz
                for i in range(8):
                    if(int(yy) + i == 8):
                        yy = i
                        i = 0
                        break
                
                # Validamos que las coordenadas a las que se moverá son diferentes a las originales
                if(x == xx and y == yy):
                    error("La pieza no puede moverse hacia donde ya estaba")
                    continue
                
                nBlancas = 0
                nNegras = 0
                noJuega = 0
                a = yy
                b = xx
                
                # Para dirigirse hacia arriba o abajo del tablero (Y)
                if(x == xx):             
                    if(y < yy):                        
                        for i in range(y + 1, yy + 1):
                            if(tablero[i][x] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[i][x] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[i][x] == bullet):
                                noJuega += 1

                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La reina no puede ir en esa dirección")
                            continue  
                    elif(y > yy):                        
                        for i in range(y - 1, yy - 1, -1):
                            if(tablero[i][x] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[i][x] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[i][x] == bullet):
                                noJuega += 1
                        
                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La reina no puede ir en esa dirección")
                            continue 
                
                # Para dirigirse hacia la izquierda o hacia la derecha del tablero (X)
                elif(y == yy):                                       
                    if(x < xx):                        
                        for i in range(x + 1, xx + 1):
                            if(tablero[y][i] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[y][i] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[y][i] == bullet):
                                noJuega += 1

                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La reina no puede ir en esa dirección")
                            continue  
                    elif(x > xx):                        
                        for i in range(x - 1, xx - 1, -1):
                            if(tablero[y][i] in piezasBlancas):
                                nBlancas += 1
                            if(tablero[y][i] in piezasNegras):
                                nNegras += 1
                            if(nNegras == 1 and tablero[y][i] == bullet):
                                noJuega += 1
                        
                        i = 0
                        if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                            tablero[y][x] = bullet
                        else:
                            error("La reina no puede ir en esa dirección")
                            continue
                elif(xx > x and yy < y):
                    if(xx - x != y - yy):
                        error("La reina no puede ir en esa dirección")
                        continue

                    while a != y and b != x:
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a += 1
                        b -= 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1
                        
                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue
                elif(xx > x and yy > y):
                    if(xx - x != yy - y):
                        error("La reina no puede ir en esa dirección")
                        continue

                    while a != y and b != x:
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a -= 1
                        b -= 1
                            

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1

                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue
                elif(xx < x and yy > y):
                    if(x - xx != yy - y):
                        error("La reina no puede ir en esa dirección")
                        continue

                    while a != y and b != x:                        
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a -= 1
                        b += 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1

                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue
                elif(xx < x and yy < y):
                    if(x - xx != y - yy):
                        error("La reina no puede ir en esa dirección")
                        continue

                    while a != y and b != x:                        
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a += 1
                        b += 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1

                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue
                elif(xx > x and yy < y):
                    if(xx - x != y - yy):
                        error("La reina no puede ir en esa dirección")
                        continue
                    
                    while a != yy and b != xx:
                        if(tablero[a][b] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[a][b] in piezasNegras):
                            nNegras += 1
                        a -= 1
                        b += 1

                    if(nNegras > 1 and nBlancas != 0):
                        noJuega += 1
                    
                    if(nBlancas == 0 and nNegras <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue
                else:
                    error("La reina no puede ir en esa dirección")
                    continue

            # Validación para el rey
            elif(tablero[y][x] == piezasBlancas[4]):
                xx = input("Ingresa a qué coordenada X se moverá el rey (A-H): ")
                xx = xx.upper()

                # Valida que 'x' sea una palabra de A a H
                if validar(xx, "X"):
                    continue
                # Conversión de la letra ingresada a número
                for i in range(8):
                    if(xx == xCoords[i]):
                        xx = i
                        i = 0
                        break

                yy = input("Ingresa a qué coordenada Y se moverá el rey (1-8): ")

                # Valida que 'y' sea un número del 1 al 8
                if validar(yy, "Y"):
                    continue
                # Convertimos el número ingresado a su equivalente en la matriz
                for i in range(8):
                    if(int(yy) + i == 8):
                        yy = i
                        i = 0
                        break
                
                # Validamos que las coordenadas a las que se moverá son diferentes a las originales
                if(x == xx and y == yy):
                    error("La pieza no puede moverse hacia donde ya estaba")
                    continue

                if((abs(xx - x) == 1 and abs(yy - y) == 0 or abs(yy - y) == 1 and abs(xx - x) == 0) and tablero[yy][xx] not in piezasBlancas):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], bullet
                else:
                    error("El rey no puede ir en esa dirección")
                    continue

            # Validación para el peón 
            elif(tablero[y][x] == piezasBlancas[5]):
                xx = input("Ingresa a qué coordenada X se moverá el peón (A-H): ")
                xx = xx.upper()

                # Valida que 'x' sea una palabra de A a H
                if validar(xx, "X"):
                    continue
                # Conversión de la letra ingresada a número
                for i in range(8):
                    if(xx == xCoords[i]):
                        xx = i
                        i = 0
                        break

                yy = input("Ingresa a qué coordenada Y se moverá la torre (1-8): ")

                # Valida que 'y' sea un número del 1 al 8
                if validar(yy, "Y"):
                    continue
                # Convertimos el número ingresado a su equivalente en la matriz
                for i in range(8):
                    if(int(yy) + i == 8):
                        yy = i
                        i = 0
                        break
                
                # Validamos que las coordenadas a las que se moverá son diferentes a las originales
                if(x == xx and y == yy):
                    error("La pieza no puede moverse hacia donde ya estaba")
                    continue
                
                # Validamos que el peón se mueva conforme a donde deba
                if(yy > y):
                    error("El peón no puede ir hacia esa dirección")
                    continue
                if(xx == x):
                    if(y != 6 and y - yy > 1):
                        error("El peón no puede ir hacia esa dirección")
                        continue
                    if(y - yy == 1):
                        if(tablero[yy][xx] == bullet):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        else:
                            error("El peón no puede ir hacia esa dirección")
                            continue
                    else:
                        if(tablero[y - 1][x] == bullet == tablero[yy][x] and y - yy == 2):
                            tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        else:                            
                            error("El peón no puede ir hacia esa dirección")
                            continue
                elif(xx != x):
                    if(((xx + 1 == x and yy + 1 == y) or (xx - 1 == x and yy + 1 == y)) and tablero[yy][xx] in piezasNegras):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], bullet
                    else:
                        error("El peón no puede ir hacia esa dirección")
                        continue

    # Fin del turno de las Blancas

    # Turno de las Negras     
    else:
        # Validación de que se ingresen las coordenadas que se requieren conforme al turno 
        if(tablero[y][x] not in piezasNegras):
            error("Debes de ingresar las coordenadas de la pieza que toca en este turno (Juegan Negras)")
            continue
        elif(tablero[y][x] == bullet):
            error("No hay ninguna pieza jugable en esas coordenadas")
            continue
        
        # Validación para las torres
        if(tablero[y][x] == piezasNegras[0]):
            xx = input("Ingresa a qué coordenada X se moverá la torre (A-H): ")
            xx = xx.upper()

            # Valida que 'x' sea una palabra de A a H
            if validar(xx, "X"):
                continue
            # Conversión de la letra ingresada a número
            for i in range(8):
                if(xx == xCoords[i]):
                    xx = i
                    i = 0
                    break

            yy = input("Ingresa a qué coordenada Y se moverá la torre (1-8): ")

            # Valida que 'y' sea un número del 1 al 8
            if validar(yy, "Y"):
                continue
            # Convertimos el número ingresado a su equivalente en la matriz
            for i in range(8):
                if(int(yy) + i == 8):
                    yy = i
                    i = 0
                    break

            # Validamos que las coordenadas a las que se moverá son diferentes a las originales
            if(x == xx and y == yy):
                error("La pieza no puede moverse hacia donde ya estaba")
                continue
            
            # Para dirigirse hacia arriba o hacia abajo del tablero (Y) 
            if(x == xx):
                nBlancas = 0
                nNegras = 0
                noJuega = 0
                                    
                if(y < yy):                        
                    for i in range(y + 1, yy + 1):
                        if(tablero[i][x] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[i][x] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[i][x] == bullet):
                            noJuega += 1

                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La torre no puede ir en esa dirección")
                        continue  
                elif(y > yy):                        
                    for i in range(y - 1, yy - 1, -1):
                        if(tablero[i][x] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[i][x] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[i][x] == bullet):
                            noJuega += 1
                    
                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La torre no puede ir en esa dirección")
                        continue 
            
            # Para dirigirse hacia la izquierda o hacia la derecha del tablero (X)
            elif(y == yy):
                nBlancas = 0
                nNegras = 0
                noJuega = 0
                                    
                if(x < xx):                        
                    for i in range(x + 1, xx + 1):
                        if(tablero[y][i] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[y][i] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[y][i] == bullet):
                            noJuega += 1

                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La torre no puede ir en esa dirección")
                        continue  
                elif(x > xx):                        
                    for i in range(x - 1, xx - 1, -1):
                        if(tablero[y][i] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[y][i] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[y][i] == bullet):
                            noJuega += 1
                    
                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La torre no puede ir en esa dirección")
                        continue
            
            else:
                error("La torre no puede ir en esa dirección")
                continue
        
        # Validación para el caballo
        elif(tablero[y][x] == piezasNegras[1]):
            xx = input("Ingresa a qué coordenada X se moverá el caballo (A-H): ")
            xx = xx.upper()

            # Valida que 'x' sea una palabra de A a H
            if validar(xx, "X"):
                continue
            # Conversión de la letra ingresada a número
            for i in range(8):
                if(xx == xCoords[i]):
                    xx = i
                    i = 0
                    break

            yy = input("Ingresa a qué coordenada Y se moverá el caballo (1-8): ")

            # Valida que 'y' sea un número del 1 al 8
            if validar(yy, "Y"):
                continue
            # Convertimos el número ingresado a su equivalente en la matriz
            for i in range(8):
                if(int(yy) + i == 8):
                    yy = i
                    i = 0
                    break
                            
            if((abs(xx - x) == 2 and abs(yy - y) == 1 or abs(yy - y) == 2 and abs(xx - x) == 1) and tablero[yy][xx] not in piezasNegras):
                tablero[yy][xx], tablero[y][x] = tablero[y][x], bullet
            else:
                error("El caballo no puede ir en esa dirección")
                continue

        # Validación para el alfil
        elif(tablero[y][x] == piezasNegras[2]):
            xx = input("Ingresa a qué coordenada X se moverá el alfil (A-H): ")
            xx = xx.upper()

            # Valida que 'x' sea una palabra de A a H
            if validar(xx, "X"):
                continue
            # Conversión de la letra ingresada a número
            for i in range(8):
                if(xx == xCoords[i]):
                    xx = i
                    i = 0
                    break

            yy = input("Ingresa a qué coordenada Y se moverá el alfil (1-8): ")

            # Valida que 'y' sea un número del 1 al 8
            if validar(yy, "Y"):
                continue
            # Convertimos el número ingresado a su equivalente en la matriz
            for i in range(8):
                if(int(yy) + i == 8):
                    yy = i
                    i = 0
                    break
            
            # Validamos que las coordenadas a las que se moverá son diferentes a las originales
            if(x == xx and y == yy):
                error("La pieza no puede moverse hacia donde ya estaba")
                continue
                            
            a = yy
            b = xx
            noJuega = 0
            nBlancas = 0
            nNegras = 0

            # Validaciones de que el alfil va en dirección correcta
            if(xx > x and yy < y):
                if(xx - x != y - yy):
                    error("El alfil no puede ir en esa dirección")
                    continue

                while a != y and b != x:                        
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a += 1
                    b -= 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1
                    
                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("El alfil no puede ir en esa dirección")
                    continue
            elif(xx > x and yy > y):
                if(xx - x != yy - y):
                    error("El alfil no puede ir en esa dirección")
                    continue

                while a != y and b != x:
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a -= 1
                    b -= 1
                        
                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1

                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("El alfil no puede ir en esa dirección")
                    continue
            elif(xx < x and yy > y):
                if(x - xx != yy - y):
                    error("El alfil no puede ir en esa dirección")
                    continue

                while a != y and b != x:                        
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a -= 1
                    b += 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1

                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("El alfil no puede ir en esa dirección")
                    continue
            elif(xx < x and yy < y):
                if(x - xx != y - yy):
                    error("El alfil no puede ir en esa dirección")
                    continue

                while a != y and b != x:                        
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a += 1
                    b += 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1

                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("El alfil no puede ir en esa dirección")
                    continue
            elif(xx > x and yy < y):
                if(xx - x != y - yy):
                    error("El alfil no puede ir en esa dirección")
                    continue
                
                while a != yy and b != xx:
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a -= 1
                    b += 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1
                
                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("El alfil no puede ir en esa dirección")
                    continue
            else:
                error("El alfil no puede ir en esa dirección")
                continue
        
        # Validación para la reina
        elif(tablero[y][x] == piezasNegras[3]):
            xx = input("Ingresa a qué coordenada X se moverá la reina (A-H): ")
            xx = xx.upper()

            # Valida que 'x' sea una palabra de A a H
            if validar(xx, "X"):
                continue
            # Conversión de la letra ingresada a número
            for i in range(8):
                if(xx == xCoords[i]):
                    xx = i
                    i = 0
                    break

            yy = input("Ingresa a qué coordenada Y se moverá la reina (1-8): ")

            # Valida que 'y' sea un número del 1 al 8
            if validar(yy, "Y"):
                continue
            # Convertimos el número ingresado a su equivalente en la matriz
            for i in range(8):
                if(int(yy) + i == 8):
                    yy = i
                    i = 0
                    break
            
            # Validamos que las coordenadas a las que se moverá son diferentes a las originales
            if(x == xx and y == yy):
                error("La pieza no puede moverse hacia donde ya estaba")
                continue
            
            nBlancas = 0
            nNegras = 0
            noJuega = 0
            a = yy
            b = xx
            
            # Para dirigirse hacia arriba o hacia abajo del tablero (Y) 
            if(x == xx):
                nBlancas = 0
                nNegras = 0
                noJuega = 0
                                    
                if(y < yy):                        
                    for i in range(y + 1, yy + 1):
                        if(tablero[i][x] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[i][x] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[i][x] == bullet):
                            noJuega += 1

                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue  
                elif(y > yy):                        
                    for i in range(y - 1, yy - 1, -1):
                        if(tablero[i][x] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[i][x] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[i][x] == bullet):
                            noJuega += 1
                    
                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue 
            
            # Para dirigirse hacia la izquierda o hacia la derecha del tablero (X)
            elif(y == yy):                                    
                if(x < xx):                        
                    for i in range(x + 1, xx + 1):
                        if(tablero[y][i] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[y][i] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[y][i] == bullet):
                            noJuega += 1

                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue  
                elif(x > xx):                        
                    for i in range(x - 1, xx - 1, -1):
                        if(tablero[y][i] in piezasBlancas):
                            nBlancas += 1
                        if(tablero[y][i] in piezasNegras):
                            nNegras += 1
                        if(nBlancas == 1 and tablero[y][i] == bullet):
                            noJuega += 1
                    
                    i = 0
                    if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                        tablero[y][x] = bullet
                    else:
                        error("La reina no puede ir en esa dirección")
                        continue

            elif(xx > x and yy < y):
                if(xx - x != y - yy):
                    error("La reina no puede ir en esa dirección")
                    continue

                while a != y and b != x:                        
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a += 1
                    b -= 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1
                    
                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("La reina no puede ir en esa dirección")
                    continue
            elif(xx > x and yy > y):
                if(xx - x != yy - y):
                    error("La reina no puede ir en esa dirección")
                    continue

                while a != y and b != x:
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a -= 1
                    b -= 1
                        
                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1

                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("La reina no puede ir en esa dirección")
                    continue
            elif(xx < x and yy > y):
                if(x - xx != yy - y):
                    error("La reina no puede ir en esa dirección")
                    continue

                while a != y and b != x:                        
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a -= 1
                    b += 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1

                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("La reina no puede ir en esa dirección")
                    continue
            elif(xx < x and yy < y):
                if(x - xx != y - yy):
                    error("La reina no puede ir en esa dirección")
                    continue

                while a != y and b != x:                        
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a += 1
                    b += 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1

                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("La reina no puede ir en esa dirección")
                    continue
            elif(xx > x and yy < y):
                if(xx - x != y - yy):
                    error("La reina no puede ir en esa dirección")
                    continue
                
                while a != yy and b != xx:
                    if(tablero[a][b] in piezasBlancas):
                        nBlancas += 1
                    if(tablero[a][b] in piezasNegras):
                        nNegras += 1
                    a -= 1
                    b += 1

                if(nNegras > 1 and nBlancas != 0):
                    noJuega += 1
                
                if(nNegras == 0 and nBlancas <= 1 and noJuega == 0):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    tablero[y][x] = bullet
                else:
                    error("La reina no puede ir en esa dirección")
                    continue
            else:
                error("La reina no puede ir en esa dirección")
                continue

        # Validación para el rey
        elif(tablero[y][x] == piezasNegras[4]):
            xx = input("Ingresa a qué coordenada X se moverá el rey (A-H): ")
            xx = xx.upper()

            # Valida que 'x' sea una palabra de A a H
            if validar(xx, "X"):
                continue
            # Conversión de la letra ingresada a número
            for i in range(8):
                if(xx == xCoords[i]):
                    xx = i
                    i = 0
                    break

            yy = input("Ingresa a qué coordenada Y se moverá el rey (1-8): ")

            # Valida que 'y' sea un número del 1 al 8
            if validar(yy, "Y"):
                continue
            # Convertimos el número ingresado a su equivalente en la matriz
            for i in range(8):
                if(int(yy) + i == 8):
                    yy = i
                    i = 0
                    break
            
            # Validamos que las coordenadas a las que se moverá son diferentes a las originales
            if(x == xx and y == yy):
                error("La pieza no puede moverse hacia donde ya estaba")
                continue

            if((abs(xx - x) == 1 and abs(yy - y) == 0 or abs(yy - y) == 1 and abs(xx - x) == 0) and tablero[yy][xx] not in piezasNegras):
                tablero[yy][xx], tablero[y][x] = tablero[y][x], bullet
            else:
                error("El rey no puede ir en esa dirección")
                continue

        # Validación para el peón 
        elif(tablero[y][x] == piezasNegras[5]):
            xx = input("Ingresa a qué coordenada X se moverá el peón (A-H): ")
            xx = xx.upper()

            # Valida que 'x' sea una palabra de A a H
            if validar(xx, "X"):
                continue
            # Conversión de la letra ingresada a número
            for i in range(8):
                if(xx == xCoords[i]):
                    xx = i
                    i = 0
                    break

            yy = input("Ingresa a qué coordenada Y se moverá la torre (1-8): ")

            # Valida que 'y' sea un número del 1 al 8
            if validar(yy, "Y"):
                continue
            # Convertimos el número ingresado a su equivalente en la matriz
            for i in range(8):
                if(int(yy) + i == 8):
                    yy = i
                    i = 0
                    break
            
            # Validamos que las coordenadas a las que se moverá son diferentes a las originales
            if(x == xx and y == yy):
                error("La pieza no puede moverse hacia donde ya estaba")
                continue
            
            # Validamos que el peón se mueva conforme a donde deba
            if(yy < y):
                error("El peón no puede ir hacia esa dirección")
                continue
            if(xx == x):
                if(y != 1 and yy - y > 1):
                    error("El peón no puede ir hacia esa dirección")
                    continue
                if(yy - y == 1):
                    if(tablero[yy][xx] == bullet):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    else:
                        error("El peón no puede ir hacia esa dirección")
                        continue
                else:
                    if(tablero[y + 1][x] == bullet == tablero[yy][x] and yy - y == 2):
                        tablero[yy][xx], tablero[y][x] = tablero[y][x], tablero[yy][xx]
                    else:                            
                        error("El peón no puede ir hacia esa dirección")
                        continue
            elif(xx != x):
                if(((xx - 1 == x and yy - 1 == y) or (xx + 1 == x and yy - 1 == y)) and tablero[yy][xx] in piezasBlancas):
                    tablero[yy][xx], tablero[y][x] = tablero[y][x], bullet
                else:
                    error("El peón no puede ir hacia esa dirección")
                    continue
    
    # Fin del turno de las Negras

    # Verificación de que no se haya derrotado al rey de ambos turnos
    negra = 0
    blanca = 0
    
    for i in range(8):
        for j in range(8):
            if(tablero[i][j] == piezasBlancas[4]):
                blanca += 1
            if(tablero[i][j] == piezasNegras[4]):
                negra += 1
    
    if(blanca == 1 and negra == 0):
        winner = "las Blancas"
        break
    elif(blanca == 0 and negra == 1):
        winner = "las Negras"
        break

    rondas += 1

# Impresión de el ganador y las rondas totales jugadas
for i in range(60):
    print("-", end="")
    time.sleep(0.02)

print("\nEl ganador ha sido " + winner)
print("Total de rondas jugadas:", rondas)
print("\n\n¡¡¡Gracias por jugar!!!")
    
# Fin de la Ejecución