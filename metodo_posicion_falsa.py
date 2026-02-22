
import numpy as np
import matplotlib.pyplot as plt

print("Método de la Falsa Posición")
print("Polinomio: ax^3 + bx^2 + cx + d\n")

a = float(input("Ingrese el coeficiente a: "))
b = float(input("Ingrese el coeficiente b: "))
c = float(input("Ingrese el coeficiente c: "))
d = float(input("Ingrese el coeficiente d: "))

xl = float(input("\nIngrese el valor inferior del intervalo (xl): "))
xu = float(input("Ingrese el valor superior del intervalo (xu): "))

# Si el usuario los ingresa al revés, se corrige automáticamente

if xl > xu:
    xl, xu = xu, xl
    print("\n Se intercambiaron los valores para que xl < xu")

iteraciones = int(input("\nIngrese el número de iteraciones (mínimo 5): "))

if iteraciones < 5:
    print("Se realizarán 5 iteraciones como mínimo.")
    iteraciones = 5

def f(x):
    return a*x**3 + b*x**2 + c*x + d


xr_anterior = None

print("\nTabla de Iteraciones")
print("Iter |     xl     |     xu     |     xr     |    f(xr)    |")
print("-----------------------------------------------------------")

for i in range(1, iteraciones + 1):

    xr = xu - (f(xu) * (xl - xu)) / (f(xl) - f(xu))

    if xr_anterior is None:
        error = 0
    

    print(f"{i:^4} | {xl:^10.6f} | {xu:^10.6f} | {xr:^10.6f} | {f(xr):^11.6f} ")

    if f(xl) * f(xr) < 0:
        xu = xr
    else:
        xl = xr

    xr_anterior = xr

print("\nAproximación final de la raíz:", xr)

x_vals = np.linspace(xl - 3, xu + 3, 400)
y_vals = f(x_vals)

plt.figure()
plt.plot(x_vals, y_vals, label="f(x)")
plt.axhline(0)
plt.axvline(xr, linestyle='--', label="Raíz aproximada")
plt.scatter(xr, f(xr))

plt.title("Método de la Falsa Posición")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid()

plt.show()