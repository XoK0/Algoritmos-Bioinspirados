"""ACO: problema del viajante con las ocho ciudades del repositorio de referencia."""
from math import dist
from random import Random

CIUDADES = {'A': (0,0), 'B': (2,6), 'C': (5,3), 'D': (7,8),
            'E': (9,1), 'F': (12,5), 'G': (4,10), 'H': (11,11)}


def optimizar(ciudades=CIUDADES, hormigas=20, iteraciones=100, alfa=1,
              beta=3, evaporacion=.5, q=100, semilla=42):
    rng = Random(semilla)
    nodos = list(ciudades)
    aristas = {frozenset((a,b)): dist(ciudades[a], ciudades[b])
               for i,a in enumerate(nodos) for b in nodos[i+1:]}
    if len(nodos) < 2 or min(aristas.values()) <= 0:
        raise ValueError('Se necesitan ciudades distintas.')
    tau = dict.fromkeys(aristas, 1.0)
    mejor_ruta, mejor_costo = None, float('inf')
    historial = []
    for _ in range(iteraciones):
        deposito = dict.fromkeys(aristas, 0.0)
        for _ in range(hormigas):
            camino = [rng.choice(nodos)]
            disponibles = [n for n in nodos if n != camino[0]]
            while disponibles:
                conexiones = [frozenset((camino[-1], n)) for n in disponibles]
                pesos = [tau[e]**alfa / aristas[e]**beta for e in conexiones]
                elegido = rng.choices(disponibles, weights=pesos)[0]
                camino.append(elegido)
                disponibles.remove(elegido)
            camino.append(camino[0])
            enlaces = [frozenset((a,b)) for a,b in zip(camino, camino[1:])]
            costo = sum(aristas[e] for e in enlaces)
            if costo < mejor_costo:
                mejor_ruta, mejor_costo = camino[:], costo
            for e in enlaces:
                deposito[e] += q / costo
        # Evaporación y depósito simultáneos sobre aristas no dirigidas.
        tau = {e: max(1e-12, (1-evaporacion)*tau[e]+deposito[e]) for e in tau}
        historial.append(mejor_costo)
    return mejor_ruta, mejor_costo, historial


if __name__ == '__main__':
    ruta, costo, historial = optimizar()
    print('COLONIA DE HORMIGAS - TSP')
    for i in range(9, len(historial), 10):
        print(f'Iteración {i+1:3}: {historial[i]:.4f}')
    print('Mejor ruta:', ' -> '.join(ruta))
    print(f'Distancia total: {costo:.6f}')
