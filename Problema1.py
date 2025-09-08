# Importamos la librería sympy para trabajar con expresiones simbólicas
import sympy as sp  

# Importamos las variables simbólicas x e y directamente desde sympy.abc
from sympy.abc import x, y  

# Definimos los dominios de prueba (valores discretos para simular el caso real).
# En este ejemplo, x e y toman valores desde -5 hasta 5 en pasos de 0.5.
domain_x = [i*0.5 for i in range(-10, 11)]
domain_y = [i*0.5 for i in range(-10, 11)]

# Función que implementa el cuantificador universal (∀x).
# Retorna True si el predicado es verdadero para TODOS los elementos del dominio.
def universal_quantifier(predicate, domain):
    return all(predicate(i) for i in domain)

# Función que implementa el cuantificador existencial (∃x).
# Retorna True si el predicado es verdadero para AL MENOS un elemento del dominio.
def existential_quantifier(predicate, domain):
    return any(predicate(i) for i in domain)

# Definimos el predicado P(x, y): cos(x+y) < 1/2
# Usamos sympy para expresar cos(x+y) simbólicamente y luego sustituimos valores concretos.
def P(x_val, y_val):
    expr = sp.cos(x + y)  # expresión simbólica cos(x+y)
    return expr.subs({x: x_val, y: y_val}) < 0.5  # sustituimos x e y por valores numéricos

# Definimos la proposición completa: ∀x ∃y P(x, y)
# Es decir: para cada x del dominio, debe existir al menos un y en el dominio tal que P(x,y) sea verdadero.
def statement(domain_x, domain_y):
    return universal_quantifier(
        lambda x_val: existential_quantifier(lambda y_val: P(x_val, y_val), domain_y),
        domain_x
    )

# Imprimimos el resultado final
print("¿Se cumple ∀x ∃y (cos(x+y) < 1/2)?", statement(domain_x, domain_y))