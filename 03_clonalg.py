"""CLONALG: selección clonal para minimizar la función esfera."""
from math import exp
from random import Random


def esfera(x):
    return sum(v*v for v in x)


def optimizar(funcion=esfera, limites=((-10,10),(-10,10)),
              poblacion=40, iteraciones=50, semilla=42):
    rng = Random(semilla)
    def nuevo():
        return tuple(rng.uniform(a,b) for a,b in limites)
    def puntuar(x):
        return funcion(x), x
    grupo = sorted(puntuar(nuevo()) for _ in range(poblacion))
    mejor = grupo[0]
    historial = [mejor[0]]
    for t in range(iteraciones):
        clones = []
        for rango, (error, padre) in enumerate(grupo[:poblacion//2], 1):
            # Afinidad normalizada por rango: mayor afinidad, menor hipermutación.
            afinidad = 1 - (rango-1)/max(1, poblacion//2-1)
            cantidad = max(1, round(poblacion*.5/rango))
            escala = .1*exp(-3*afinidad)*(1-.95*t/max(1, iteraciones-1))
            for _ in range(cantidad):
                hijo = tuple(max(a,min(b,v+rng.gauss(0, escala*(b-a))))
                             for v,(a,b) in zip(padre, limites))
                clones.append(puntuar(hijo))
        # Seleccionar supervivientes y reintroducir diversidad aleatoria.
        reemplazos = max(1, poblacion//7)
        grupo = sorted(grupo+clones)[:poblacion-reemplazos]
        grupo = sorted(grupo+[puntuar(nuevo()) for _ in range(reemplazos)])
        mejor = min(mejor, grupo[0])
        historial.append(mejor[0])
    return mejor[1], mejor[0], historial


if __name__ == '__main__':
    x, valor, historial = optimizar()
    print('SELECCIÓN CLONAL - f(x,y)=x²+y²')
    for i in range(10, len(historial), 10):
        print(f'Iteración {i:3}: {historial[i]:.8g}')
    print('Mejor anticuerpo:', x)
    print(f'Valor mínimo encontrado: {valor:.10g}')
