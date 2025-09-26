import numpy as np
import matplotlib.pyplot as plt

# Parámetros
a = 1
B_1 = 2
c = 3
B_2 = 4
X_0 = 1
Delta_t = 0.01
T = 1
N = int(T / Delta_t)

# Inicialización
X = np.zeros(N+1)
X[0] = X_0
time = np.linspace(0, T, N+1)

# Iteración de Euler-Maruyama
for n in range(N):
    Delta_W = np.sqrt(Delta_t) * np.random.normal()
    X[n+1] = X[n] + (a*X[n] + B_1) * Delta_t + (c*X[n] + B_2) * Delta_W

# Graficar la trayectoria
plt.figure(figsize=(10, 6))
plt.plot(time, X, label='Trayectoria de $X_t$')
plt.xlabel('Tiempo $t$')
plt.ylabel('$X_t$')
plt.title('Simulación de una EDE usando el método de Euler-Maruyama')
plt.legend()
plt.grid(True)
plt.show()