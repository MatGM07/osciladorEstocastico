import numpy as np
import matplotlib.pyplot as plt
import simpy as sp

def ResolverEcuacion(paso,a,b,c,d,condInicial, puntos, conjuntoPuntos):
    numero_aleatorio = np.random.normal(loc=0, scale=1)
    Xt = condInicial + (a*condInicial+b)*paso + (c*condInicial+d)*np.sqrt(paso)*numero_aleatorio
    if (puntos == 0):
        return
    conjuntoPuntos.append(Xt)
    return ResolverEcuacion(paso,a,b,c,d,Xt, puntos-1, conjuntoPuntos)


def Media(t,a,b,condInicial):
    resultado = ((b/a*(np.exp(a*t)-1))+condInicial*np.exp(a*t))
    return resultado


print("Introduzca los valores de la ecuacion:")
entrada = input("\t Valor a: ")
a = float(entrada)
entrada = input("\t Valor b: ")
b = float(entrada)
entrada = input("\t Valor c: ")
c = float(entrada)
entrada = input("\t Valor d: ")
d = float(entrada)

entrada = input("\nIntroduzca el intervalo de tiempo de la ecuacion: ")
tiempo = float(entrada)

entrada = input("\nIntroduzca el numero de trayectorias diferentes: ")
numTrayectorias = int(entrada)

entrada = input("\nIntroduzca el paso: ")
paso = float(entrada)

entrada = input("\nIntroduzca la condicion inicial: ")
condInicial = float(entrada)

puntos = tiempo/paso
conjuntoTrayectorias =[]



for i in range(numTrayectorias):
    conjuntoPuntos = []
    ResolverEcuacion(paso, a, b, c, d, condInicial,  puntos, conjuntoPuntos)
    print(conjuntoPuntos)
    conjuntoTrayectorias.append(conjuntoPuntos)

mediaPuntos =[]
i = 0
while (i<puntos):
    mediaPuntos.append(Media(i*paso, a, b, condInicial))
    i=i+1
tiempoGrafica = np.arange(len(conjuntoTrayectorias[0]))

for trayectoria in conjuntoTrayectorias:
    plt.plot(tiempoGrafica, trayectoria, linestyle='-', color='b', label='Solución de la EDO')

t = np.linspace(0, tiempo, 400)
y = ((b / a) * (np.exp(a * t) - 1)) + condInicial * np.exp(a * t)
plt.plot(tiempoGrafica, mediaPuntos, color='red', label='y(t)')

    # Añadir títulos y etiquetas
plt.title('Solución de la Ecuación Diferencial DiscretizadaJIDEJWIFDJ')
plt.xlabel('Tiempo')
plt.ylabel('Valor')
puntoAlto=0
for trayectoria in conjuntoTrayectorias:
    if  (puntoAlto < trayectoria[9]):
        puntoAlto = trayectoria[9]
plt.ylim(0, mediaPuntos[int(puntos-1)])

    # Mostrar la cuadrícula
plt.grid(True)

    # Mostrar el gráfico
plt.show()


