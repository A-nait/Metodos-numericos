
import numpy as np
import matplotlib.pyplot as plt
import math

print("Método de Newton-Raphson")
print("Función: f(x) = x + ln(x)\n")


try:
    x0 = float(input("Ingrese el valor inicial x0 (debe ser > 0): "))
    
    if x0 <= 0:
        raise ValueError("El valor inicial debe ser mayor que 0.")

    iteraciones = int(input("Ingrese el número de iteraciones (mínimo 5): "))
    
    if iteraciones < 5:
        print("Se realizarán mínimo 5 iteraciones.")
        iteraciones = 5

except ValueError as e:
    print("Error:", e)
    exit()

def f(x):
    """Función f(x) = x + ln(x)"""
    return x + math.log(x)

def df(x):
    """Derivada f'(x) = 1 + 1/x"""
    return 1 + 1/x


print("\nTabla de Iteraciones")
print("Iter |      x_n      |     f(x_n)     |    f'(x_n)    |     ")
print("---------------------------------------------------------------")

xn = x0

for i in range(1, iteraciones + 1):

    try:
        fx = f(xn)
        dfx = df(xn)

        if dfx == 0:
            raise ZeroDivisionError("La derivada es cero. No se puede continuar.")

        xn1 = xn - fx / dfx

        error = abs(xn1 - xn)

        print(f"{i:^4} | {xn:^14.8f} | {fx:^14.8f} | {dfx:^14.8f} |")

        if xn1 <= 0:
            raise ValueError("El método generó un valor no válido (x <= 0).")

        xn = xn1

    except (ZeroDivisionError, ValueError) as e:
        print("Error durante el cálculo:", e)
        exit()

print("\nAproximación final de la raíz:", xn)

x_vals = np.linspace(0.1, 3, 400)
y_vals = [f(x) for x in x_vals]

plt.figure()
plt.plot(x_vals, y_vals, label="f(x) = x + ln(x)")
plt.axhline(0)
plt.axvline(xn, linestyle='--', label="Raíz aproximada")
plt.scatter(xn, f(xn))

plt.title("Método de Newton-Raphson")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid()

plt.show()