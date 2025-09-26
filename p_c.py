import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import tkinter as tk
from matplotlib.animation import FFMpegWriter
import matplotlib.patches as patches


def iniciar_simulacion():
    m = float(entry_masa.get())
    sigma = float(entry_magnitud_ruido.get())
    k = float(entry_constante_resorte.get())
    c = float(entry_coef_amortiguamiento.get())
    x0 = float(entry_posicion_inicial.get())
    trayectorias = int(entry_numero_trayectorias.get())
    v0 = float(entry_velocidad_inicial.get())
    t0 = 0
    tf = float(entry_tiempo_final.get())
    dt = float(entry_paso.get())
    n = int(tf / dt)


    ventana.destroy()
    def f(x,v):
        return -k*x/m - c*v/m

    #Definicion del metodo de Euler
    def metodo_euler(x0,v0,f,dt,tf):
        xTiempo = np.arange(t0, tf+dt, dt)
        xValue = np.zeros(len(xTiempo))
        vValue = np.zeros(len(xTiempo))
        xValue[0] = x0
        vValue[0] = v0
        

        for i in range(1, len(xTiempo)):
            xValue[i] = xValue[i-1] + vValue[i-1]*dt
            vValue[i] = vValue[i-1] + f(xValue[i-1],vValue[i-1])*dt+(sigma/m)*np.sqrt(dt)*np.random.normal(0,1)
        return xTiempo, xValue, vValue



    negativoPos = 0
    if (((1 / (4 * (m ** 2))) * (c ** 2) - (k / m)) < 0):
        negativoPos = 1

    def valor_esperado_posicion(t, x0, v0, m, k, c):
        if (x0 ==0):
            return np.zeros(n+1)
        else:
            if (((1/(4*(m**2))) * (c**2) - (k/m))<0):
                return np.zeros(n+1)
            else:
                omega = np.sqrt((1/(4*(m**2))) * (c**2) - (k/m))
                exp_factor = np.exp( (-c * t)/(2 * m) )
                cosh_term = np.cosh(omega * t)
                sinh_term = np.sinh(omega * t)
                return x0 * exp_factor * (cosh_term + (( (1/(m*x0)) * (m*v0+c*x0) - (1/(2*m)) * c ) / (np.sqrt( (1/(4*(m**2))) * (c**2) - (k/m))))  * sinh_term)


    def valor_esperado_velocidad(t, x0, v0, m, k, c):
        if (v0 ==0):
            return np.zeros(n+1)
        else:
            if (((1 / (4 * (m**2))) * (c**2) - (k / m)) < 0):
                return np.zeros(n + 1)
            else:
                omega = np.sqrt((1/(4*(m**2))) * c**2 - (k/m))
                exp_factor = np.exp( (-c * t)/(2 * m) )
                cosh_term = np.cosh(omega * t)
                sinh_term = np.sinh(omega * t)
                return v0 * exp_factor * (cosh_term - ( ((1/(2*m)) * c + (k/(m*v0)) * x0)  /(np.sqrt( (1/(4*(m**2))) * (c**2) - (k/m) )) ) * sinh_term)

    xTiempo = np.arange(t0, tf+dt, dt)
    E_xt = valor_esperado_posicion(xTiempo, x0, v0, m, k, c)
    E_vt = valor_esperado_velocidad(xTiempo, x0, v0, m, k, c)


    fig, ax = plt.subplots(figsize=(10,6))
    plt.gca().set_yticklabels([])
    plt.gca().set_xticklabels([])
    for i in range(trayectorias-1):
        xTiempo, xValue, vValue = metodo_euler(x0,v0,f,dt,tf)
        plt.subplot(2,1,1)
        plt.plot(xTiempo, xValue,'r-')
        plt.xlabel("Tiempo (s)")
        plt.ylabel("Posicion (m)")
        plt.subplot(2,1,2)
        plt.plot(xTiempo, vValue,'y-')
        plt.ylabel("Velocidad (m/s)")
        plt.xlabel("Tiempo (s)")

    xTiempo, xValue, vValue = metodo_euler(x0, v0, f, dt, tf)
    plt.subplot(2, 1, 1)
    plt.plot(xTiempo, xValue, 'b-')
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Posicion (m)")
    plt.subplot(2, 1, 2)
    plt.plot(xTiempo, vValue, 'orange', linestyle='-')
    plt.ylabel("Velocidad (m/s)")
    plt.xlabel("Tiempo (s)")

    if(negativoPos == 0):
        plt.subplot(2, 1, 1)
        plt.plot(xTiempo, E_xt, 'g-')
        plt.subplot(2, 1, 2)
        plt.plot(xTiempo, E_vt, 'b-')
    plt.savefig('grafico.png')

    grafica = tk.Tk()
    grafica.title("Exito")
    mensaje = tk.Label(grafica, text="Se ha graficado velocidad y posición y se ha guardado como imagen!")
    mensaje.pack(pady=10)
    if (negativoPos == 1):
        mensaje = tk.Label(grafica, text="Sistema subamortiguado: No fue posible graficar valores esperados!")
        mensaje.pack(pady=20)

    def finalizacion1():
        grafica.destroy()

    mensaje = tk.Label(grafica, text="La animación aun está cargando...")
    mensaje.pack(pady=30)
    boton_ok = tk.Button(grafica, text="Ok", command=finalizacion1)
    boton_ok.pack(pady=40)
    grafica.mainloop()


    fig, ax = plt.subplots()
    ax.set_xlim(-2+min(xValue), max(xValue)+2)
    ax.set_ylim(-1, 1)
    ax.yaxis.set_visible(False)


    square_size_x = 0.2 * (ax.get_xlim()[1] - ax.get_xlim()[0])
    square_size_y = 0.2 * (ax.get_ylim()[1] - ax.get_ylim()[0])
    square = plt.Rectangle((0, 0), square_size_x, square_size_y, fc='r')


    line= plt.Rectangle((-2+min(xValue),-(ax.get_ylim()[1] - ax.get_ylim()[0])),1, 2* (ax.get_ylim()[1] - ax.get_ylim()[0]),fc='g')



    position_label1 = ax.text(0.5, 0.9, '', transform=ax.transAxes, ha='center')
    position_label2 = ax.text(0.5, 0.8, '', transform=ax.transAxes, ha='center')
    position_label3 = ax.text(0.5, 0.7, '', transform=ax.transAxes, ha='center')


    spring_line, = ax.plot([], [], 'b-', lw=1)  # Línea del resorte


    def init():
        ax.add_patch(square)
        ax.add_line(spring_line)
        ax.add_patch(line)
        return square, position_label1, position_label2,position_label3, spring_line, line

    def update(frame):
        x = xValue[frame]
        y = 0
        xdata = np.linspace(-1+min(xValue), x, 200)

        if (x==0):
            ydata = 0.1*np.sin((xdata+1-min(xValue))*10*np.pi)
        else:
            ydata = 0.1*np.sin((xdata+1-min(xValue))*10*np.pi/x)

        aux=np.random.normal(0,1)
        square.set_xy((x, y-0.2))
        line.set_xy((-2+min(xValue)+(aux/100),-(ax.get_ylim()[1] - ax.get_ylim()[0])))
        position_label1.set_text('Tiempo (s): {:.2f}'.format(frame / (30)))
        position_label2.set_text('Posición (m): {:.2f}'.format(x))
        position_label3.set_text('Velocidad (m/s): {:.2f}'.format(vValue[frame]))
        spring_line.set_data(xdata, ydata)
        return square, position_label1, position_label2,spring_line,line,position_label3

    interval = dt
    # Crear la animación
    ani = animation.FuncAnimation(fig, update, frames=len(xValue), init_func=init, blit=True, interval=interval)

    writer = FFMpegWriter(fps=(1/dt), metadata=dict(artist='Me'), bitrate=1800)
    ani.save("simulacion.mp4", writer=writer)
    print("Animación guardada como simulacion.mp4")



    confirmacion = tk.Tk()
    confirmacion.title("Exito")
    mensaje = tk.Label(confirmacion, text="Se ha generado la animación en mp4!")
    mensaje.pack(pady=10)
    def finalizacion():
        confirmacion.destroy()
    boton_ok = tk.Button(confirmacion, text="Ok", command=finalizacion)
    boton_ok.pack(pady=20)
    confirmacion.mainloop()


# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Ingreso de datos")

# Crear etiquetas y campos de entrada para los parámetros
etiqueta_masa = tk.Label(ventana, text="Masa:")
etiqueta_masa.grid(row=0, column=0)
entry_masa = tk.Entry(ventana)
entry_masa.grid(row=0, column=1)

etiqueta_magnitud_ruido = tk.Label(ventana, text="Magnitud del ruido:")
etiqueta_magnitud_ruido.grid(row=1, column=0)
entry_magnitud_ruido = tk.Entry(ventana)
entry_magnitud_ruido.grid(row=1, column=1)

etiqueta_constante_resorte = tk.Label(ventana, text="Constante del resorte:")
etiqueta_constante_resorte.grid(row=2, column=0)
entry_constante_resorte = tk.Entry(ventana)
entry_constante_resorte.grid(row=2, column=1)

etiqueta_coef_amortiguamiento = tk.Label(ventana, text="Coeficiente de amortiguamiento:")
etiqueta_coef_amortiguamiento.grid(row=3, column=0)
entry_coef_amortiguamiento = tk.Entry(ventana)
entry_coef_amortiguamiento.grid(row=3, column=1)

etiqueta_tiempo_final = tk.Label(ventana, text="Tiempo final (segundos):")
etiqueta_tiempo_final.grid(row=4, column=0)
entry_tiempo_final = tk.Entry(ventana)
entry_tiempo_final.grid(row=4, column=1)

etiqueta_posicion_inicial = tk.Label(ventana, text="Posición inicial:")
etiqueta_posicion_inicial.grid(row=5, column=0)
entry_posicion_inicial = tk.Entry(ventana)
entry_posicion_inicial.grid(row=5, column=1)

etiqueta_numero_trayectorias = tk.Label(ventana, text="Número de trayectorias:")
etiqueta_numero_trayectorias.grid(row=6, column=0)
entry_numero_trayectorias = tk.Entry(ventana)
entry_numero_trayectorias.grid(row=6, column=1)

etiqueta_velocidad_inicial = tk.Label(ventana, text="Velocidad inicial:")
etiqueta_velocidad_inicial.grid(row=7, column=0)
entry_velocidad_inicial = tk.Entry(ventana)
entry_velocidad_inicial.grid(row=7, column=1)

etiqueta_paso = tk.Label(ventana, text="Paso:")
etiqueta_paso.grid(row=8, column=0)
entry_paso = tk.Entry(ventana)
entry_paso.grid(row=8, column=1)

# Botón para iniciar la simulación
boton_iniciar = tk.Button(ventana, text="Inicio", command=iniciar_simulacion)
boton_iniciar.grid(row=9, column=0, columnspan=2)

# Ejecutar el bucle de eventos de la ventana
ventana.mainloop()