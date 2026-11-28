"""AG binario: evolución de movimientos para resolver un laberinto.
Referencia conceptual: AlgoritmoGeneticoBinario del repositorio compartido.
Implementación didáctica independiente; interfaz de consola.
"""
from collections import deque
from random import Random

MAPA = (
    '###########',
    '#S..#.....#',
    '#.#.#.###.#',
    '#.#...#...#',
    '#.###.#.#.#',
    '#.....#.#G#',
    '###########',
)
# Dos bits por movimiento: 00 arriba, 01 derecha, 10 abajo, 11 izquierda.
MOV = ((-1, 0), (0, 1), (1, 0), (0, -1))


def localizar(mapa, marca):
    return next((r, c) for r, fila in enumerate(mapa)
                for c, celda in enumerate(fila) if celda == marca)


def avanzar(mapa, p, direccion):
    dr, dc = MOV[direccion]
    r, c = p[0] + dr, p[1] + dc
    if 0 <= r < len(mapa) and 0 <= c < len(mapa[0]) and mapa[r][c] != '#':
        return r, c
    return p


def distancias_a_meta(mapa, meta):
    # BFS únicamente proporciona la aptitud y una cota de comparación.
    dist = {meta: 0}
    cola = deque([meta])
    while cola:
        p = cola.popleft()
        for d in range(4):
            q = avanzar(mapa, p, d)
            if q not in dist:
                dist[q] = dist[p] + 1
                cola.append(q)
    return dist


def resolver(mapa=MAPA, poblacion=180, generaciones=500, pasos=80, semilla=42):
    rng = Random(semilla)
    inicio, meta = localizar(mapa, 'S'), localizar(mapa, 'G')
    dist = distancias_a_meta(mapa, meta)
    if inicio not in dist:
        raise ValueError('El laberinto no tiene solución.')

    def evaluar(bits):
        pos = inicio
        ruta = [pos]
        mejor = (dist[pos], 0, 0)
        choques = 0
        for k in range(pasos):
            sig = avanzar(mapa, pos, 2 * bits[2*k] + bits[2*k+1])
            choques += sig == pos
            pos = sig
            ruta.append(pos)
            candidato = (dist.get(pos, float('inf')), k + 1, choques)
            mejor = min(mejor, candidato)
            if pos == meta:
                break
        return mejor, ruta[:mejor[1]+1]

    def aleatorio():
        return tuple(rng.randrange(2) for _ in range(2 * pasos))

    grupo = [aleatorio() for _ in range(poblacion)]
    historial = []
    for g in range(generaciones + 1):
        ranking = sorted((evaluar(bits)[0], bits) for bits in grupo)
        aptitud, mejor = ranking[0]
        historial.append(aptitud[0])
        if aptitud[:2] == (0, dist[inicio]) or g == generaciones:
            break
        # Elitismo, torneo, cruce entre instrucciones y mutación bit a bit.
        siguiente = [bits for _, bits in ranking[:max(1, poblacion//20)]]
        while len(siguiente) < poblacion:
            a = min(rng.sample(ranking, 4))[1]
            b = min(rng.sample(ranking, 4))[1]
            if rng.random() < .85:
                corte = 2 * rng.randrange(1, pasos)
                hijo = list(a[:corte] + b[corte:])
            else:
                hijo = list(a)
            # A veces se conserva el prefijo más prometedor y se explora el resto.
            if rng.random() < .25:
                # Eliminar ciclos y choques de una ruta ya descubierta.
                camino = []
                for celda in evaluar(a)[1]:
                    if celda in camino:
                        camino = camino[:camino.index(celda)+1]
                    else:
                        camino.append(celda)
                hijo = []
                for u, v in zip(camino, camino[1:]):
                    d = MOV.index((v[0]-u[0], v[1]-u[1]))
                    hijo.extend((d//2, d%2))
                hijo.extend(rng.randrange(2) for _ in range(2*pasos-len(hijo)))
            for i in range(len(hijo)):
                if rng.random() < .015:
                    hijo[i] ^= 1
            siguiente.append(tuple(hijo))
        grupo = siguiente
    calidad, ruta = evaluar(mejor)
    return calidad, ruta, mejor, historial, dist[inicio]


if __name__ == '__main__':
    calidad, ruta, bits, historial, minimo = resolver()
    dibujo = [list(fila) for fila in MAPA]
    for r, c in ruta:
        if dibujo[r][c] == '.':
            dibujo[r][c] = '*'
    print('ALGORITMO GENÉTICO BINARIO - LABERINTO')
    print('\n'.join(''.join(fila) for fila in dibujo))
    print('Generaciones:', len(historial)-1)
    print('Salida alcanzada:', calidad[0] == 0)
    print('Pasos:', calidad[1], '| Choques:', calidad[2], '| Mínimo teórico:', minimo)
    print('Óptimo comprobado:', calidad[:2] == (0, minimo))
    print('Cromosoma utilizado:', ''.join(map(str, bits[:2*calidad[1]])))
