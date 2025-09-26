import numpy as np
import matplotlib.pyplot as plt

print("Introduzca los valores de la ecuacion:")
entrada = input("\t Valor a: ")
a = float(entrada)
entrada = input("\t Valor b: ")
B_1 = float(entrada)
entrada = input("\t Valor c: ")
c = float(entrada)
entrada = input("\t Valor d: ")
B_2 = float(entrada)

entrada = input("\nIntroduzca el intervalo de tiempo de la ecuacion: ")
T = float(entrada)

entrada = input("\nIntroduzca el numero de trayectorias diferentes: ")
num_trajectories = int(entrada)

entrada = input("\nIntroduzca el paso: ")
Delta_t = float(entrada)

entrada = input("\nIntroduzca la condicion inicial: ")
X_0 = float(entrada)

N = int(T / Delta_t)

time = np.linspace(0, T, N+1)
trajectories = np.zeros((num_trajectories, N+1))

mediaNueva=(B_1/a)*(np.exp(a*time)-1)+X_0*np.exp(a*time)

for i in range(num_trajectories):
    X = np.zeros(N+1)
    X[0] = X_0
    for n in range(N):
        Delta_W = np.sqrt(Delta_t) * np.random.normal(loc=0, scale=1)
        X[n+1] = X[n] + (a*X[n] + B_1) * Delta_t + (c*X[n] + B_2) * Delta_W
    trajectories[i] = X

expected_value = np.mean(trajectories, axis=0)
variance = np.var(trajectories, axis=0)

constante= (np.log(a*((B_1/a)+X_0)))/a
mediaLog= ((np.exp(time*a+constante*a))/a)-(B_1/a)

valorCuadrado = X_0**2 * np.exp(2 * a * time) + (B_1 / a) ** 2 * (np.exp(2 * a * time) - 1) + \
               2 * X_0 * (B_1 / a) * (np.exp(2 * a * time) - np.exp(a * time))

varianza = valorCuadrado - pow(mediaNueva,2)

plt.figure(figsize=(12, 8))
for i in range(num_trajectories):
    plt.plot(time, trajectories[i], lw=0.5, alpha=0.6)


plt.plot(time, mediaLog, color='red', lw=2, label='Valor Esperado')

plt.plot(time, mediaNueva - varianza, color='green', lw=2, linestyle='--', label='Valor Esperado - Varianza')
plt.plot(time, mediaNueva + varianza, color='green', lw=2, linestyle='--', label='Valor Esperado + Varianza')

plt.xlabel('Tiempo $t$')
plt.ylabel('$X_t$')
plt.title('Simulación de Múltiples Trayectorias de una EDE\nMétodo de Euler')
plt.legend()
plt.grid(True)
plt.show()