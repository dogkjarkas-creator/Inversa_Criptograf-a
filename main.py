from ast import Lambda
from tkinter import Button
# from procedure import Deteminante_Gauss
import tkinter as tk
from tkinter import messagebox
import procedure as PM 

root = tk.Tk()
root.title("Adjunta de Matriz")
root.geometry("1000x300")

tk.Label(root, text="Ingrese el tamaño de la matriz").grid(row=0, column=0)
entrada_fila = tk.Entry(root, width=10)
entrada_fila.grid(row=0, column=1)


matrices = {} 


def Create_Matriz(PosX, PosY, key = "MOriginal"): 
    Fila = int(entrada_fila.get())
    # columna = fila

    if key in matrices : 
        old_frame, _ = matrices[key] 
        old_frame.destroy() 

    Frame_Matriz = tk.Frame(root) 
    Frame_Matriz.grid(row=PosX, column=PosY, sticky="nw")

    entrada = [] 
    
    for i in range(Fila): 
        fila = []

        for j in range(Fila): 
            e = tk.Entry(Frame_Matriz, width=5, justify="center", relief="solid", bd=1)
            e.grid(row=i, column=j, padx=0, pady=0)
            fila.append(e)
        entrada.append(fila)
    
    matrices[key] = (Frame_Matriz, entrada) 

def Get_Matriz(key = "MOriginal"): 
    if key not in matrices: 
        messagebox.showerror("Error", "No se ha creado la matriz")
        return None 
    
    _, entrada = matrices[key] 

    n = len(entrada)

    matriz_dato = [] 

    for i in range(n): 
        fila_dato= [] 
        for j in range(n): 
            if entrada[i][j].get() == "": 
                valor = 0 
                fila_dato.append(valor) 
            else: 
                valor = float(entrada[i][j].get()) 
                fila_dato.append(valor) 
        matriz_dato.append(fila_dato) 
    
    
    return matriz_dato


def Show_Adjunta(PosX, PosY, key = "Adjunta"): 

    matriz  = Get_Matriz("MOriginal")
    n = len(matriz) 
    adjunta = PM.Matriz_Adjunta(matriz) 


    if key in matrices: 
        old_frame,_ = matrices[key]
        old_frame.destroy() 
    
    Frame_Adjunta = tk.Frame(root)
    Frame_Adjunta.grid(row = PosX, column = PosY, sticky = "nw") 

    entrada = [] 
    for i in range(n): 
        fila = [] 
        for j in range(n): 
            Lb = tk.Label(Frame_Adjunta, text=str(adjunta[i][j]), width=10, relief="solid", bd=1, justify="center")
            Lb.grid(row = i, column = j, padx=0, pady=0)
            fila.append(Lb) 
        entrada.append(fila)

    matrices[key] = (Frame_Adjunta, entrada)

        


# Botón para crear la matriz original
tk.Button(root, text="Crear Matriz",
          command=lambda: Create_Matriz(2,0, key="MOriginal")).grid(row=1, column=0)

# Botón para mostrar la adjunta
tk.Button(root, text="Mostrar Adjunta",
          command=lambda: Show_Adjunta(2,5, key="Adjunta")).grid(row=1, column=1)






root.mainloop()