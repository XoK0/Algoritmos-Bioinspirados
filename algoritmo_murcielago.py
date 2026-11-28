"""Algoritmo del Murciélago (Bat Algorithm) — ejemplo educativo ejecutable.

Basado en: Xin-She Yang (2010), A New Metaheuristic Bat-Inspired Algorithm.
Ejecutar: python algoritmo_murcielago.py
No requiere bibliotecas externas.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


@dataclass
class Murcielago:
    posicion: list[float]
    velocidad: list[float]
    sonoridad: float          # A_i: probabilidad de aceptar una mejora
    pulso_inicial: float      # r_i(0): valor de referencia
    tasa_pulso: float         # r_i(t): probabilidad ligada a búsqueda local
    calidad: float            # F(posicion): menor es mejor


def esfera(x: list[float]) -> float:
    """F(x) = suma(x_j^2); mínimo global 0 en (0, ..., 0)."""
    return sum(valor ** 2 for valor in x)


def rastrigin(x: list[float]) -> float:
    """Función multimodal; mínimo global 0 en (0, ..., 0)."""
    return 10 * len(x) + sum(v ** 2 - 10 * math.cos(2 * math.pi * v) for v in x)


def limitar(x: float, inferior: float, superior: float) -> float:
    return max(inferior, min(superior, x))


def algoritmo_murcielago(
    funcion: Callable[[list[float]], float] = esfera,
    cantidad: int = 30,
    iteraciones: int = 120,
    dimensiones: int = 2,
    inferior: float = -5.12,
    superior: float = 5.12,
    frecuencia_min: float = 0.0,
    frecuencia_max: float = 2.0,
    alfa: float = 0.92,
    gamma: float = 0.08,
    semilla: int = 42,
) -> tuple[list[float], float, list[tuple[int, float]]]:
    """Minimiza una función real mediante una versión básica de Bat Algorithm.

    Retorna (mejor_posicion, mejor_valor, historial_por_iteracion).
    Las probabilidades y frecuencias son parámetros COMPUTACIONALES;
    no son mediciones físicas de ultrasonido.
    """
    if cantidad < 2 or iteraciones < 1 or dimensiones < 1:
        raise ValueError("Se requieren >=2 murciélagos, >=1 iteración y >=1 dimensión.")
    if inferior >= superior or frecuencia_min >= frecuencia_max:
        raise ValueError("Los límites superiores deben exceder a los inferiores.")
    if not 0 < alfa < 1 or gamma <= 0:
        raise ValueError("Se requiere 0 < alfa < 1 y gamma > 0.")

    azar = random.Random(semilla)  # Reproducibilidad
    poblacion: list[Murcielago] = []

    # 1) Inicializar soluciones candidatas y parámetros de cada murciélago.
    for _ in range(cantidad):
        x = [azar.uniform(inferior, superior) for _ in range(dimensiones)]
        poblacion.append(Murcielago(
            posicion=x,
            velocidad=[0.0] * dimensiones,
            sonoridad=azar.uniform(0.80, 0.99),
            pulso_inicial=azar.uniform(0.15, 0.50),
            tasa_pulso=0.0,
            calidad=funcion(x),
        ))

    mejor = min(poblacion, key=lambda m: m.calidad)
    mejor_posicion = mejor.posicion.copy()
    mejor_valor = mejor.calidad
    historial = [(0, mejor_valor)]

    # 2) Recorrer las iteraciones: explorar, refinar y aceptar mejoras.
    for t in range(1, iteraciones + 1):
        sonoridad_promedio = sum(m.sonoridad for m in poblacion) / cantidad
        for m in poblacion:
            # Frecuencia variable y movimiento global (formulación de Yang).
            frecuencia = frecuencia_min + (frecuencia_max - frecuencia_min) * azar.random()
            velocidad_nueva = [
                m.velocidad[j] + (m.posicion[j] - mejor_posicion[j]) * frecuencia
                for j in range(dimensiones)
            ]
            candidata = [
                limitar(m.posicion[j] + velocidad_nueva[j], inferior, superior)
                for j in range(dimensiones)
            ]

            # Búsqueda local alrededor de la mejor solución conocida.
            if azar.random() > m.tasa_pulso:
                candidata = [
                    limitar(mejor_posicion[j] + azar.uniform(-1, 1) * sonoridad_promedio,
                            inferior, superior)
                    for j in range(dimensiones)
                ]

            calidad_nueva = funcion(candidata)
            # Una propuesta se acepta si mejora AL murciélago y supera su filtro A_i.
            if calidad_nueva < m.calidad and azar.random() < m.sonoridad:
                m.posicion = candidata
                m.velocidad = velocidad_nueva
                m.calidad = calidad_nueva
                m.sonoridad *= alfa  # Al acercarse a una buena solución, A disminuye.
                m.tasa_pulso = m.pulso_inicial * (1 - math.exp(-gamma * t))

                if m.calidad < mejor_valor:
                    mejor_valor = m.calidad
                    mejor_posicion = m.posicion.copy()

        historial.append((t, mejor_valor))

    return mejor_posicion, mejor_valor, historial


def main() -> None:
    parser = argparse.ArgumentParser(description="Demostración del algoritmo del murciélago.")
    parser.add_argument("--funcion", choices=["esfera", "rastrigin"], default="esfera")
    parser.add_argument("--murcielagos", type=int, default=30)
    parser.add_argument("--iteraciones", type=int, default=120)
    parser.add_argument("--semilla", type=int, default=42)
    parser.add_argument("--csv", type=Path, default=None,
                        help="Ruta para guardar el historial en formato CSV (opcional)")
    args = parser.parse_args()

    objetivo = esfera if args.funcion == "esfera" else rastrigin
    mejor_x, mejor_f, historial = algoritmo_murcielago(
        funcion=objetivo, cantidad=args.murcielagos,
        iteraciones=args.iteraciones, semilla=args.semilla,
    )

    print("\nALGORITMO DEL MURCIÉLAGO — OPTIMIZACIÓN 2D")
    print(f"Función: {args.funcion} | Murciélagos: {args.murcielagos} | "
          f"Iteraciones: {args.iteraciones} | Semilla: {args.semilla}")
    print("-" * 58)
    paso = max(1, args.iteraciones // 10)
    for t, valor in historial:
        if t == 0 or t == args.iteraciones or t % paso == 0:
            print(f"Iteración {t:>3}: mejor F(x, y) = {valor:.10f}")
    print("-" * 58)
    print("Mejor posición encontrada: (" + ", ".join(f"{v:.8f}" for v in mejor_x) + ")")
    print(f"Mejor valor obtenido:     {mejor_f:.12f}")
    print("Óptimo teórico:           F(0, 0) = 0")
    print("Nota: método estocástico; el óptimo no está garantizado.")

    if args.csv is not None:
        with args.csv.open("w", newline="", encoding="utf-8-sig") as salida:
            escritor = csv.writer(salida)
            escritor.writerow(["iteracion", "mejor_valor"])
            escritor.writerows(historial)
        print(f"Historial guardado en:    {args.csv}")


if __name__ == "__main__":
    main()
