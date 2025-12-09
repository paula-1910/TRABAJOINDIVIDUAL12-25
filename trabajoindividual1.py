import networkx as nx
import matplotlib.pyplot as plt
import random


tamaño = 8
G = nx.grid_2d_graph(tamaño, tamaño)

VERDE = "verde"
FUEGO = "fuego"
QUEMADO = "quemado"
CORTAFUEGO = "cortafuego"

estados = {nodo: VERDE for nodo in G.nodes}

# ENTRADA DEL USUARIO

print("Sistema de coordenadas:")
print("Fila 0 ARRIBA | Columna 0 IZQUIERDA")

fila_fuego = int(input(f"Fila del fuego inicial (0 a {tamaño-1}): "))
col_fuego = int(input(f"Columna del fuego inicial (0 a {tamaño-1}): "))
prob_base = float(input("Probabilidad base de propagación (0 a 1): "))

print("Viento: w=arriba | s=abajo | a=izquierda | d=derecha | n=sin viento")
viento = input("Dirección del viento: ").lower()

# VALIDACIÓN

fila_fuego = max(0, min(fila_fuego, tamaño-1))
col_fuego = max(0, min(col_fuego, tamaño-1))

# CORTAFUEGOS ALEATORIOS

num_cortafuegos = int(tamaño * 1.5)
for _ in range(num_cortafuegos):
    f = random.randint(0, tamaño-1)
    c = random.randint(0, tamaño-1)
    estados[(f, c)] = CORTAFUEGO

# FUEGO INICIAL

inicio = (fila_fuego, col_fuego)
if estados[inicio] == CORTAFUEGO:
    inicio = (0, 0)

estados[inicio] = FUEGO

# FUNCIÓN VIENTO

def direccion_viento(origen, vecino):
    dr = vecino[0] - origen[0]
    dc = vecino[1] - origen[1]

    if viento == "w" and dr == -1: return True
    if viento == "s" and dr == 1: return True
    if viento == "a" and dc == -1: return True
    if viento == "d" and dc == 1: return True
    return False

# DIBUJO DEL BOSQUE + VIENTO

def dibujar_bosque(paso):
    colores = []
    for nodo in G.nodes:
        if estados[nodo] == VERDE:
            colores.append("green")
        elif estados[nodo] == FUEGO:
            colores.append("red")
        elif estados[nodo] == QUEMADO:
            colores.append("black")
        else:
            colores.append("lightgray")

    pos = {n: (n[1], n[0]) for n in G.nodes}

    plt.figure(figsize=(5, 5))
    nx.draw(G, pos, node_color=colores, node_size=400)
    plt.gca().invert_yaxis()
    plt.title(f"Paso {paso}")

    # Flecha del viento
    x, y = -0.5, -0.5
    dx, dy = 0, 0

    if viento == "w":
        dx, dy = 0, -0.5
    elif viento == "s":
        dx, dy = 0, 0.5
    elif viento == "a":
        dx, dy = -0.5, 0
    elif viento == "d":
        dx, dy = 0.5, 0

    if viento != "n":
        plt.arrow(x, y, dx, dy, color="blue", width=0.05)
        plt.text(x, y - 0.3, "Viento", color="blue")

    plt.show()

# SIMULACIÓN

paso = 0
while FUEGO in estados.values():
    dibujar_bosque(paso)
    input("Pulsa ENTER para avanzar...")
    paso += 1

    nuevos_estados = estados.copy()
    for nodo in G.nodes:
        if estados[nodo] == FUEGO:
            nuevos_estados[nodo] = QUEMADO
            for vecino in G.neighbors(nodo):
                if estados[vecino] == VERDE:
                    prob = prob_base
                    if direccion_viento(nodo, vecino):
                        prob += 0.3
                    if random.random() < prob:
                        nuevos_estados[vecino] = FUEGO

    estados = nuevos_estados

dibujar_bosque(paso)
print("Incendio terminado")

# ESTADÍSTICAS FINALES

total = tamaño * tamaño
verdes = sum(1 for e in estados.values() if e == VERDE)
quemados = sum(1 for e in estados.values() if e == QUEMADO)
cortafuegos = sum(1 for e in estados.values() if e == CORTAFUEGO)

print("\n ESTADÍSTICAS FINALES")
print("Árboles totales:", total)
print("Árboles verdes:", verdes)
print("Árboles quemados:", quemados)
print("Cortafuegos:", cortafuegos)
print(f"Porcentaje quemado: {(quemados/total)*100:.2f}%")
