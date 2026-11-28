# Algoritmos Bioinspirados

Colección de cinco implementaciones educativas en Python para la materia de Algoritmos Bioinspirados.

## Contenido

| Archivo | Algoritmo | Problema |
|---|---|---|
| `01_genetico_binario.py` | Algoritmo genético binario | Resolución de un laberinto |
| `02_colonia_hormigas.py` | Colonia de hormigas (ACO) | Problema del viajante con ocho ciudades |
| `03_clonalg.py` | Selección clonal (CLONALG) | Minimización de la función esfera |
| `04_pso.py` | Enjambre de partículas (PSO) | Minimización de la función esfera |
| `algoritmo_murcielago.py` | Bat Algorithm (BA) | Minimización de esfera o Rastrigin |

## Requisitos

Python 3.10 o superior. No se requieren paquetes externos.

## Ejecución

Desde una terminal en la carpeta del repositorio:

```powershell
python 01_genetico_binario.py
python 02_colonia_hormigas.py
python 03_clonalg.py
python 04_pso.py
python algoritmo_murcielago.py
```

Para probar Rastrigin con el algoritmo del murciélago:

```powershell
python algoritmo_murcielago.py --funcion rastrigin
```

Los ejemplos utilizan semillas reproducibles. Los resultados de las metaheurísticas no constituyen una garantía de alcanzar el óptimo global.

## Referencias y procedencia

Los primeros cuatro programas son implementaciones didácticas elaboradas con asistencia de ChatGPT a partir de los problemas y algoritmos de los materiales compartidos por compañeros, incluido el repositorio Algoritmos-Biosinspirados de AlejandroRodriguez21. El código del murciélago corresponde a la implementación educativa preparada para la exposición del equipo, basada en Xin-She Yang (2010), *A New Metaheuristic Bat-Inspired Algorithm*.
