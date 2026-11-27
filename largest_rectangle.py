# HackerRank - Largest Rectangle
# https://www.hackerrank.com/challenges/largest-rectangle/problem
#
# Pila monótona creciente de índices:
#   - Recorremos los edificios de izquierda a derecha
#   - Mientras el edificio actual sea más bajo que el del tope de la pila,
#     sacamos ese tope: su rectángulo máximo ya no puede extenderse más a la
#     derecha. Su ancho va desde el elemento que quedó debajo en la pila + 1
#     hasta i - 1
#   - Al final agregamos una altura 0 "centinela" para vaciar la pila
# Tiempo O(n), memoria O(n).


def largestRectangle(h):
    stack = []          # índices con alturas en orden creciente
    best = 0
    heights = h + [0]   # centinela
    for i, height in enumerate(heights):
        while stack and heights[stack[-1]] >= height:
            top = stack.pop()
            left = stack[-1] + 1 if stack else 0
            width = i - left
            best = max(best, heights[top] * width)
        stack.append(i)
    return best
