# HackerRank - Cycle Detection
# https://www.hackerrank.com/challenges/detect-whether-a-linked-list-contains-a-cycle/problem
#
# Algoritmo de Floyd ("liebre y tortuga"):
#   - slow avanza 1 nodo por paso, fast avanza 2.
#   - Si hay ciclo, fast termina alcanzando a slow dentro del ciclo.
#   - Si no hay ciclo, fast llega a None (fin de la lista).
# Tiempo O(n), memoria O(1).


def has_cycle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next          # 1 paso
        fast = fast.next.next     # 2 pasos
        if slow is fast:          # se encontraron -> hay ciclo
            return 1
    return 0                      # fast llego al final -> no hay ciclo

