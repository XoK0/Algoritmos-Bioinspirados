"""PSO: minimización de la función esfera con memoria personal y global."""
from random import Random


def esfera(x):
    return sum(v*v for v in x)


def optimizar(funcion=esfera, limites=((-10,10),(-10,10)),
              particulas=30, iteraciones=50, w=.5, c1=1.5, c2=1.5, semilla=42):
    rng = Random(semilla)
    pos = [[rng.uniform(a,b) for a,b in limites] for _ in range(particulas)]
    vel = [[rng.uniform(-1,1) for _ in limites] for _ in pos]
    memoria = [p[:] for p in pos]
    valores = [funcion(p) for p in memoria]
    lider = memoria[min(range(particulas), key=valores.__getitem__)][:]
    historial = [funcion(lider)]
    for _ in range(iteraciones):
        for i,p in enumerate(pos):
            for d,(a,b) in enumerate(limites):
                v = (w*vel[i][d] + c1*rng.random()*(memoria[i][d]-p[d])
                     + c2*rng.random()*(lider[d]-p[d]))
                # Limitar velocidad y mantener posición en el dominio.
                tope = .2*(b-a)
                vel[i][d] = max(-tope,min(tope,v))
                p[d] = max(a,min(b,p[d]+vel[i][d]))
            valor = funcion(p)
            if valor < valores[i]:
                memoria[i], valores[i] = p[:], valor
        lider = memoria[min(range(particulas), key=valores.__getitem__)][:]
        historial.append(funcion(lider))
    return lider, historial[-1], historial


if __name__ == '__main__':
    x, valor, historial = optimizar()
    print('ENJAMBRE DE PARTÍCULAS - f(x,y)=x²+y²')
    for i in range(10, len(historial), 10):
        print(f'Iteración {i:3}: {historial[i]:.8g}')
    print('Mejor posición:', x)
    print(f'Valor mínimo encontrado: {valor:.10g}')
