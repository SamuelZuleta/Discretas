import sympy as sp
from sympy.abc import x, y

# Definimos el dominio de enteros (puedes ampliarlo si quieres)
domain = range(-20, 21)  # enteros de -20 a 20

def universal_quantifier(predicate, domain):
    return all(predicate(i) for i in domain)

def existential_quantifier(predicate, domain):
    return any(predicate(i) for i in domain)

# Problema 1:
# Para todo número entero a, existe un número entero b tal que a + b es par.

# Definimos un predicado que, dado a, revisa si existe un b que cumpla que a+b sea par
def P1(a):
    return existential_quantifier(lambda b: (a + b) % 2 == 0, domain)

# Aplicamos el cuantificador universal: ∀a ∃b (a+b es par)
resultado = universal_quantifier(P1, domain)

print("∀a ∃b (a+b es par):", resultado)
