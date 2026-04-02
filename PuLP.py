import numpy as np
from scipy.optimize import linprog

def solve_problems():
    # Problema 1: Confeitaria
    c1 = [-20, -15]
    A1 = [[2, 1], [3, 3], [1, 2]]
    b1 = [20, 36, 16]
    res1 = linprog(c1, A_ub=A1, b_ub=b1, bounds=(0, None))

    # Problema 2: Marcenaria
    c2 = [-50, -30]
    A2 = [[5, 2], [4, 2], [1, 1]]
    b2 = [100, 60, 25]
    res2 = linprog(c2, A_ub=A2, b_ub=b2, bounds=(0, None))

    # Problema 3: Brinquedos
    c3 = [-12, -10]
    A3 = [[3, 2], [2, 1], [1, 1]]
    b3 = [60, 40, 30]
    res3 = linprog(c3, A_ub=A3, b_ub=b3, bounds=(0, None))

    # Problema 4: Bicicletas
    c4 = [-80, -60]
    A4 = [[2, 1], [3, 3], [1, 1]]
    b4 = [20, 45, 12]
    res4 = linprog(c4, A_ub=A4, b_ub=b4, bounds=(0, None))

    # Problema 5: Sucos
    c5 = [-8, -6]
    A5 = [[10, 2], [5, 10], [1, 1]]
    b5 = [100, 120, 20]
    res5 = linprog(c5, A_ub=A5, b_ub=b5, bounds=(0, None))

    # Problema 6: Tintas
    c6 = [-10, -8]
    A6 = [[6, 4], [1, 2], [-1, 1], [0, 1], [1, 1]]
    b6 = [24, 6, 1, 2, 5]
    res6 = linprog(c6, A_ub=A6, b_ub=b6, bounds=(0, None))

    # Problema 7: Uniformes
    c7 = [-40, -30]
    A7 = [[3, 2], [2, 3], [-1, 0], [1, 1], [0, 1]]
    b7 = [30, 24, -2, 10, 6]
    res7 = linprog(c7, A_ub=A7, b_ub=b7, bounds=(0, None))

    # Problema 8: Eletrônicos
    c8 = [-100, -120]
    A8 = [[4, 2], [1, 2], [-2, 1], [1, 0], [-1, -1]]
    b8 = [40, 16, 0, 8, -5]
    res8 = linprog(c8, A_ub=A8, b_ub=b8, bounds=(0, None))

    # Problema 9: Móveis Modulados
    c9 = [-150, -100, -80]
    A9 = [[10, 5, 4], [6, 3, 2], [-1, 0, 0], [0, -1, 0], [0, 0, -1], [1, 0, 0], [0, 1, 1]]
    b9 = [200, 120, -5, -5, -5, 15, 30]
    res9 = linprog(c9, A_ub=A9, b_ub=b9, bounds=(0, None))

    # Problema 10: Dieta de Gado
    c10 = [2, 5, 12]
    A10 = [[-5, -20, -10], [-30, -10, -5], [1, 1, 1], [-0.1, -0.1, 0.9], [-1, 2, 0]]
    b10 = [-400, -600, 100, 0, 0]
    res10 = linprog(c10, A_ub=A10, b_ub=b10, bounds=(0, None))

    return [res1, res2, res3, res4, res5, res6, res7, res8, res9, res10]