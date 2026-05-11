import tkinter as tk
from tkinter import messagebox
import datetime

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

class ArbolBinario:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)
        if valor < nodo.valor:
            nodo.izq = self._insertar(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self._insertar(nodo.der, valor)
        return nodo

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None:
            return False
        if nodo.valor == valor:
            return True
        elif valor < nodo.valor:
            return self._buscar(nodo.izq, valor)
        else:
            return self._buscar(nodo.der, valor)

    def preorden(self, nodo, recorrido=[]):
        if nodo:
            recorrido.append(nodo.valor)
            self.preorden(nodo.izq, recorrido)
            self.preorden(nodo.der, recorrido)
        return recorrido

    def inorden(self, nodo, recorrido=[]):
        if nodo:
            self.inorden(nodo.izq, recorrido)
            recorrido.append(nodo.valor)
            self.inorden(nodo.der, recorrido)
        return recorrido

    def posorden(self, nodo, recorrido=[]):
        if nodo:
            self.posorden(nodo.izq, recorrido)
            self.posorden(nodo.der, recorrido)
            recorrido.append(nodo.valor)
        return recorrido

    def limpiar(self):
        self.raiz = None


def ventana2():
    arbol = ArbolBinario()

    def agregar():
        try:
            valor = int(txb.get())
            arbol.insertar(valor)
            dibujar()
            actualizar_recorridos()
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero")

    def buscar():
        try:
            valor = int(txb.get())
            if arbol.buscar(valor):
                messagebox.showinfo("Resultado", f"Valor {valor} encontrado")
            else:
                messagebox.showwarning("Resultado", f"Valor {valor} no existe en el árbol")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero")

    def limpiar():
        arbol.limpiar()
        canvas.delete("all")
        actualizar_recorridos()

    def actualizar_recorridos():
        txt_pre.delete("1.0", tk.END)
        txt_in.delete("1.0", tk.END)
        txt_pos.delete("1.0", tk.END)
        if arbol.raiz:
            txt_pre.insert(tk.END, str(arbol.preorden(arbol.raiz, [])))
            txt_in.insert(tk.END, str(arbol.inorden(arbol.raiz, [])))
            txt_pos.insert(tk.END, str(arbol.posorden(arbol.raiz, [])))

    def dibujar():
        canvas.delete("all")
        if arbol.raiz:
            _dibujar_nodo(arbol.raiz, 600, 50, 250)

    def _dibujar_nodo(nodo, x, y, dx):
        r = 20
        canvas.create_oval(x-r, y-r, x+r, y+r, fill="lightblue")
        canvas.create_text(x, y, text=str(nodo.valor))
        if nodo.izq:
            canvas.create_line(x, y+r, x-dx, y+80-r)
            _dibujar_nodo(nodo.izq, x-dx, y+80, dx//2)
        if nodo.der:
            canvas.create_line(x, y+r, x+dx, y+80-r)
            _dibujar_nodo(nodo.der, x+dx, y+80, dx//2)


    ventana2 = tk.Tk()
    ventana2.title("Árbol Binario de Búsqueda")
    ventana2.geometry("1200x800")
    ventana2.resizable(False, False)


    top_frame = tk.Frame(ventana2)
    top_frame.pack(pady=10)

    txb = tk.Entry(top_frame, width=10)
    txb.grid(row=0, column=0, padx=5)

    btnAgregar = tk.Button(top_frame, text="Agregar Nodo", command=agregar)
    btnAgregar.grid(row=0, column=1, padx=5)

    btnBuscar = tk.Button(top_frame, text="Buscar Nodo", command=buscar)
    btnBuscar.grid(row=0, column=2, padx=5)

    btnClean = tk.Button(top_frame, text="Limpiar", command=limpiar)
    btnClean.grid(row=0, column=3, padx=5)

    btnExit = tk.Button(top_frame, text="Salir", command=ventana2.destroy)
    btnExit.grid(row=0, column=4, padx=5)

    canvas_frame = tk.Frame(ventana2)
    canvas_frame.pack()
    canvas = tk.Canvas(canvas_frame, width=1200, height=500, bg="white")
    canvas.pack()

    bottom_frame = tk.Frame(ventana2)
    bottom_frame.pack(pady=10)

    tk.Label(bottom_frame, text="Preorden").pack()
    txt_pre = tk.Text(bottom_frame, height=2, width=80)
    txt_pre.pack()

    tk.Label(bottom_frame, text="Inorden").pack()
    txt_in = tk.Text(bottom_frame, height=2, width=80)
    txt_in.pack()

    tk.Label(bottom_frame, text="Posorden").pack()
    txt_pos = tk.Text(bottom_frame, height=2, width=80)
    txt_pos.pack()
            
def ventanaInicio():
    def validar():
        if TexBoxC.get()=="ARBOL":
            ventana1.destroy()
            ventana2()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    ventana1=tk.Tk()
    ventana1.title("Estructuras Binarias")
    ventana1.geometry("300x200")
    ventana1.resizable(False,False)
    texto1=tk.Label(text="App:Estructuras Binarias").pack()
    texto2=tk.Label(text="Creador:Carlos Andres Garcia Otalora").pack(pady=10)
    text3=tk.Label(text="Fecha:12/05/2026").pack()
    textoC=tk.Label(text="Password").pack(pady=10)
    TexBoxC=tk.Entry(ventana1,show="-")
    TexBoxC.pack()


    #validacion por el boton
    botonI=tk.Button(ventana1,text="Enter",command=validar)
    botonI.pack(pady=10)
    ventana1.bind('<Return>', lambda e: validar())
    ventana1.mainloop()

ventanaInicio()