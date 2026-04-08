import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import datetime

#Creacion ventana de Login
ventana1 = tk.Tk()
ventana1.title("Login")
ventana1.geometry("250x200")
ventana1.resizable(False,False)
texto1=tk.Label(text="Apliaccion:Gestion de empleados").pack()
texto2=tk.Label(text="Autor:Carlos Andres Garcia Otalora").pack(pady=10)
textoC=tk.Label(text="Contraseña").pack(pady=10)
TexBoxC=tk.Entry(ventana1,show="*")
TexBoxC.pack()

#Validar Contraseña

def validar():

    
    if TexBoxC.get()=="4682":
        ventana1.destroy()

        ventana2 = tk.Tk() 
        ventana2.title("Registro de Empleados")
        ventana2.geometry("350x250")
        ventana2.resizable(False,False)

        #Casillas de Identifacacion
        lblR=tk.Label(ventana2, text="Identificación:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        txbI=tk.Entry(ventana2,show="")
        txbI.grid(row=0, column=1, sticky="w", padx=5, pady=5)
       

        #Casillas de Nombre
        lblNom=tk.Label(ventana2, text="Nombre Completo").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        txbNom=tk.Entry(ventana2,show="")
        txbNom.grid(row=1, column=1, sticky="w", padx=5, pady=5)

        #Casillas de Genero
        lblG=tk.Label(ventana2, text="Genero").grid(row=2, column=0, sticky="w", pady=5, padx=5)
        genero_var=tk.StringVar(value="Masculino")
        BtnM=tk.Radiobutton(ventana2,text="Masculino", variable=genero_var, value="Masculino").grid(row=2, column=1, sticky="w")
        BtnF=tk.Radiobutton(ventana2,text="Femenino", variable=genero_var, value="Femenino").grid(row=2, column=2, sticky="w")

        #Lista de Cargo Laboral
        lblC=tk.Label(ventana2, text="Cargo Laboral").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        cargo_var=tk.StringVar()
        lista_Cargo=ttk.Combobox(ventana2, textvariable=cargo_var, values=["Servicios Generales","Administrativo", "Electricista", "Mecánico", "Soldador"])
        lista_Cargo.grid(row=3, column=1, padx=5, pady=5)

        #Salario del dia
        lblS=tk.Label(ventana2,text="Salario Dia").grid(row=4, column=0, sticky="w", padx=5, pady=5)
        salario_var=tk.StringVar()
        txbS=ttk.Combobox(ventana2, textvariable=salario_var, values=["40000","50000","60000","80000","90000"])
        txbS.grid(row=4, column=1, padx=5, pady=5)

        #Dias laborados
        lblD=tk.Label(ventana2,text="Dias Laborados").grid(row=5, column=0, sticky="w", padx=5, pady=5)
        txbD=tk.Entry(ventana2, show="")
        txbD.grid(row=5, column=1, padx=5, pady=5)
        
        
        #Boton para gurdar registro
        def guaradar_registro():
         print("Registro Guardado")

        btnG=tk.Button(ventana2, text="Guardar Registro", command=guaradar_registro).grid(row=6, column=0, padx=5, pady=5)

        #Boton para calcular nomina
        def calcular_nomina():
           salario=int(salario_var.get())
           dias=int(txbD.get())
           total=salario*dias

           ventana2.withdraw()
           ventana3=tk.Tk()
           ventana3.title("Reporte")
           ventana3.geometry("250x290")
           ventana3.resizable(False,False)
           

           #Mostrar fecha
           fecha=datetime.datetime.now().strftime("%d/%m/%Y")

           #mostrar datos
           lblNombre=tk.Label(ventana3,text=f"Nombre:{txbNom.get()}")
           lblNombre.pack(pady=5)
           lblIdentificacion=tk.Label(ventana3, text=f"ID:{txbI.get()}")
           lblIdentificacion.pack(pady=5)
           lblGenero=tk.Label(ventana3, text=f"Genero:{genero_var.get()}")
           lblGenero.pack(pady=5)
           lblCargo=tk.Label(ventana3,text=f"Cargo:{cargo_var.get()}")
           lblCargo.pack(pady=5)
           lblDias=tk.Label(ventana3, text=f"Dias laborados:{txbD.get()}")
           lblDias.pack(pady=5)
           lblFecha=tk.Label(ventana3, text=f"Fecha de Registro:{fecha}")
           lblFecha.pack(pady=5)
           lblValor=tk.Label(ventana3, text=f"Valor dia trabajo:{salario_var.get()}")
           lblValor.pack(pady=5)
           lblTotal=tk.Label(ventana3,text=f"Total a pagar:{total}")
           lblTotal.pack(pady=5)

           #Boton de regresar
           def Regersar():
              ventana3. destroy()
              ventana2.deiconify()

           btn3=tk.Button(ventana3, text="Regresar", command=Regersar)
           btn3.pack(pady=10)
              
        btnCN=tk.Button(ventana2, text="Calcular Nomina", command=calcular_nomina).grid(row=6, column=1, padx=5, pady=5)

        #Boton para salir
        def salir():
           ventana2.destroy()

        btnS=tk.Button(ventana2, text="Salir", command=salir).grid(row=6, column=2, padx=5, pady=5)

        
    else:
      messagebox.showerror("contraseña incorrecta")
      

#validacion por el boton
botonI=tk.Button(ventana1,text="Ingresar",command=validar)
botonI.pack(pady=10)
ventana1.bind('<Return>', lambda e: validar())


ventana1.mainloop()