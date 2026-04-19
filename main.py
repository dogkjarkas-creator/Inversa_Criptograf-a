from procedure import Deteminante_Gauss
import tkinter as tk
from tkinter import messagebox
import procedure as PM 

root = tk.Tk()
root.title("Adjunta de Matriz")
root.geometry("400x300")

tk.Label(root, text="Ingrese el tamaño de la matriz").grid(row=0, column=0)
entrada_fila = tk.Entry(root, width=10)
entrada_fila.grid(row=0, column=1)

resultado_label = tk.Label(root, text = "")
resultado_label.grid(row=6, column=0)

# tk.Label(root, text="Ingrese el Número de Columna").grid(row=1, column=0)
# entrada_columna = tk.Entry(root, width=10)
# entrada_columna.grid(row=1, column=1)

entradas = []
frame_matriz = None

def Created_Matrix():
    global entradas, frame_matriz
    
    filas = int(entrada_fila.get())
    # columnas = int(entrada_columna.get())
    entradas = [] 

    if frame_matriz: 
        frame_matriz.destroy()
    
    # Frame contenedor para la matriz
    frame_matriz = tk.Frame(root)
    frame_matriz.grid(row=5, column=0, columnspan=2, sticky="nw")
    
    for i in range(filas):
        fila = []
        for j in range(filas):
            e = tk.Entry(frame_matriz, width=5, justify="center", relief="solid", bd=1)
            e.grid(row=i, column=j, padx=0, pady=0, ipadx=0, ipady=0)
            fila.append(e)
        entradas.append(fila)
    
    # Forzar que las columnas y filas no tengan espacio extra
    # for j in range(columnas):
    #     frame_matriz.grid_columnconfigure(j, pad=0, minsize=0)
    # for i in range(filas):
    #     frame_matriz.grid_rowconfigure(i, pad=0, minsize=0)


def Save_Value(): 
    if not entradas : 
        messagebox.showwarning("Error: Matriz no creada")
        return 
    
    filas = len(entradas)
    columnas = len(entradas[0])
    matriz_datos = [] 

    for i in range(filas): 
        fila_datos = [] 
        for j in range(columnas): 
            valor = entradas[i][j].get()
            if valor == "": 
                fila_datos.append(0) 
            else : 
                fila_datos.append(float(valor))
        matriz_datos.append(fila_datos)

    PM.guardar_matriz(matriz_datos)



def Det_Orig(): 
    Save_Value()
    det = PM.determinante()
    

    resultado_label.config(text= f"El det es: {det}")
    
 


 
tk.Button(root, text="Crear Matriz", command=Created_Matrix).grid(row=2, column=0)
# tk.Button(root, text="Determinante", command=Det_Orig).grid(row=3, column=0)

root.mainloop()