import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import datetime
from tkcalendar import DateEntry

#Ventana de login

ventana1=tk.Tk()
ventana1.title("Login-Compensándote")
ventana1.geometry("300x250")
ventana1.resizable(False,False)

#Boton de acerca de 
def AcercaDe():
    
    messagebox.showinfo("Información","Caja Compensándote\n"
    "Desarrollo de Aplicación-Python Tkinter\n"
    "Autor:Carlos Andres Garcia Otalora"
    "\nGrupo:218")

btnAD=tk.Button(ventana1,text="Acerca De",command=AcercaDe)
btnAD.place(x=1,y=0)

#central informacion
centro = tk.Frame(ventana1)
centro.pack(pady=20)

#Texto y Ingreso de Contraseña
lbl1=tk.Label(centro,text="FORMULARIO DE INICIO DE SESIÓN").pack(pady=20)
lbl2=tk.Label(centro,text="Clave").pack()
txb1=tk.Entry(centro,show="*")
txb1.pack()


#Validacion de Contraseña
def Validar():

    if txb1.get()=="Caja":
        ventana1.destroy()

        #Creacion venana de ejecucion
        ventana2=tk.Tk()
        ventana2.title("Caja Compensandote-Control de Afiliados")
        ventana2.geometry("915x560")
        ventana2.resizable(False,False)

        #Validacion de Numeros
        def Numeros(Numero):
           if Numero==""or Numero.isdigit():
              return True
           else:
              messagebox.showwarning("Entrada Invalida","Solo Ingresa Caracteres Numericos")
           
        ValidacionN=(ventana2.register(Numeros),"%P")

        #Validacion de letras
        def Letras(texto):
           if texto == "" or all(c.isalpha() or c.isspace() for c in texto):
             return True
           else:
            messagebox.showwarning("Entrada inválida", "Solo se permiten letras en este campo.")
            return False

        ValidacionL=(ventana2.register(Letras),"%P")

        #Creacion ventana 2
        lblT=tk.Label(ventana2,text="__________Registro de Afiliados__________").grid(row=0, column=0,padx=5,pady=5)

        #Casillas de Tipo de Estructura
        lblTE=tk.Label(ventana2,text="*Tipo de estructura").grid(row=1,column=0,sticky="w",padx=5,pady=5)
        estuctura_var=tk.StringVar()
        lista_estuc=ttk.Combobox(ventana2, textvar=estuctura_var, values=["Pila","Cola","Lista"])
        lista_estuc.grid(row=1,column=1,padx=5,pady=5)

        #Casillas de Tipo de Identificacion
        lblTI=tk.Label(ventana2,text="*Tipo de Identificacion").grid(row=2,column=0,sticky="w",padx=5,pady=5)
        tipoIden_var=tk.StringVar()
        lista_Iden=ttk.Combobox(ventana2,textvariable=tipoIden_var,values=["CC","CE","NUIP","PAS"])
        lista_Iden.grid(row=2,column=1,padx=5,pady=5)

        #Casilla de Numero de Identificacion
        lblNI=tk.Label(ventana2,text="*Nro. de Identificacion").grid(row=3,column=0,sticky="w",padx=5,pady=5)
        txbNI=tk.Entry(ventana2,validate="key",validatecommand=ValidacionN)
        txbNI.grid(row=3,column=1,padx=5,pady=5)

        #Casillas de Nombre completo
        lblNom=tk.Label(ventana2,text="*Nombre Completo").grid(row=4,column=0,sticky="w",padx=5,pady=5)
        txbNom=tk.Entry(ventana2,validate="key",validatecommand=ValidacionL)
        txbNom.grid(row=4,column=1,padx=5,pady=5)

        #Casillas de Ingresos Actuales
        ingresos_var=tk.StringVar()
        lblIngr=tk.Label(ventana2,text="*Ingresos Actuales").grid(row=5,column=0,sticky="w",padx=5,pady=5)
        txbIngr=tk.Entry(ventana2,textvariable=ingresos_var,validate="key",validatecommand=ValidacionN)
        txbIngr.grid(row=5,column=1,padx=5,pady=5)
        

        #Casillas de Servicio Deseado
        lblTS=tk.Label(ventana2,text="*Servico Deseado").grid(row=6,column=0,sticky="w",padx=5,pady=5)
        tipoTS_var=tk.StringVar()
        lista_TSer=ttk.Combobox(ventana2,validate="key",validatecommand=ValidacionL,textvariable=tipoTS_var,values=["Subsidio de desempleo","Ingreso a parque","Curso de formación","Paquete de viaje","Medicina preventiva"])
        lista_TSer.grid(row=6,column=1,padx=5,pady=5)

        #Casillas de Modalidad de Empleo
        lblME=tk.Label(ventana2, text="*Modalida de Empleo").grid(row=7, column=0, sticky="w", pady=5, padx=5)
        ModalidadE_var=tk.StringVar(value="Empleado")
        BtnME=tk.Radiobutton(ventana2,text="Empleado", variable=ModalidadE_var, value="Empleado").grid(row=7, column=1, sticky="w")
        BtnME=tk.Radiobutton(ventana2,text="Independiente", variable=ModalidadE_var, value="Independiente").grid(row=7, column=2, sticky="w")
        
        #hacer elcambio en los calculos dependiendo de lo ingresado
        tarifa_var=tk.StringVar()
        def calcular_tarifa(*args):
         try:
          ingresos = float(ingresos_var.get())
         except ValueError:
          tarifa_var.set("") 
          return
         
          valor = 0
         if ModalidadE_var.get() == "Empleado":
             if 1000000 <= ingresos <= 2000000:
              valor = 45000
             elif ingresos <= 3000000:
              valor = 60000
             elif ingresos <= 4000000:
              valor = 75000
             elif ingresos <= 5000000:
               valor = 90000
             else:
              valor = 150000
         elif ModalidadE_var.get() == "Independiente":
             if 1000000 <= ingresos <= 2000000:
              valor = 10000
             elif ingresos <= 3000000:
              valor = 20000
             elif ingresos <= 4000000:
              valor = 30000
             elif ingresos <= 5000000:
              valor = 40000
             else:
              valor = 80000


         valor2=0
         if tipoTS_var.get()=="Subsidio de desempleo":
             valor2=valor
         elif tipoTS_var.get()=="Ingreso a parque":
             valor2=valor+2500
         elif tipoTS_var.get()=="Curso de formación":
             valor2=valor+7500
         elif tipoTS_var.get()=="Paquete de viaje":
              valor2=valor+10000
         elif tipoTS_var.get()=="Medicina preventiva":
              descuento=ingresos*0.10
              valor2=valor+descuento

         tarifa_var.set(str(valor2))
           

        #hacer cambios en tiempo real en las casilla selecionada
        ingresos_var.trace_add("write", calcular_tarifa)
        ModalidadE_var.trace_add("write", calcular_tarifa)
        tipoTS_var.trace_add("write",calcular_tarifa)

        #Casilla de Tarifa de Afiliacion
        lblTA=tk.Label(ventana2,text="*Tarifa de Afiliacion ($)").grid(row=8,column=0,sticky="w",padx=5,pady=5)
        txbTA=tk.Entry(ventana2,textvariable=tarifa_var,state="readonly")
        txbTA.grid(row=8,column=1,padx=5,pady=5)

        #Casillas de Fecha de Afiliacion
        lblFecha=tk.Label(ventana2,text="*Fecha de Afiliacion").grid(row=9,column=0,sticky="w",padx=5,pady=5)
        txbFecha=DateEntry(ventana2,fecha="dd/mm/yyyy")
        txbFecha.grid(row=9,column=1,padx=5,pady=5)

        centarBR=tk.Frame(ventana2)
        centarBR.grid(row=10,column=0,padx=5,pady=5)
        
        #Metodo de limpiesa de las casillas
        Entradas = [lista_estuc,lista_Iden,txbNI,txbNom,txbIngr,lista_TSer,txbTA,txbFecha]

        def Limpiar():
            for campo in Entradas:
                campo.delete(0,tk.END)

        #Boton de Limpiar
        BTNliM=tk.Button(centarBR,text="Limpiar",command=Limpiar)
        BTNliM.grid(row=10,column=1,pady=1,padx=1)

        #Onteer los datos para ingresarlos al treeview
        def registrar():
           Id=tipoIden_var.get()
           NumeroID=txbNI.get()
           Nombre=txbNom.get()
           Ingresos=ingresos_var.get()
           Servicio=tipoTS_var.get()
           Modalidad=ModalidadE_var.get()
           Tarifa=tarifa_var.get()
           Fecha=txbFecha.get()

           Treeview.insert("", "end",values=(Id,NumeroID,Nombre,Ingresos,Servicio,Modalidad,Tarifa,Fecha))
           
        #Boton de Registrar
        BTNRegis=tk.Button(centarBR,text="Registrar",command=registrar)
        BTNRegis.grid(row=10,column=0,padx=5)


        lblT2=tk.Label(ventana2,text="__________Datos de Afiliados__________").grid(row=11, column=0,padx=5,pady=5)

        #Casilla de Ver Estructura 
        lblSE=tk.Label(ventana2,text="*Ver Estructura").grid(row=12,column=0,sticky="w",padx=1,pady=1)
        tipoSE_var=tk.StringVar()
        listaSE=ttk.Combobox(ventana2,textvariable=tipoSE_var,values=["Pila","Cola","Lista"])
        listaSE.grid(row=12,column=1,padx=5,pady=5,sticky="w")
        
        
        alinear=tk.Frame(ventana2)
        alinear.grid(row=12, column=3, columnspan=5, pady=10,sticky="se")

        #metodos para ver los resultados de ver estuctura
        def Reporte():
           
           if tipoSE_var.get()=="Pila":
             sumar=0
             for Datos in Treeview.get_children():
                  Valor=Treeview.item(Datos,"values")[6]
                  try:
                     sumar+=float(Valor)
                  except ValueError:
                     pass
             messagebox.showinfo("Reporte",f"La suma de las tarifas de Afiliacon es de: {sumar}")
              
           elif tipoSE_var.get()=="Lista":
              sumar=0
              contador=0
              for Datos in Treeview.get_children():
                 Valor=Treeview.item(Datos,"values")[3]
                 try:
                    sumar+=float(Valor)
                    contador+=1
                 except ValueError:
                    pass
                 
              if contador >0:
                 Promedio=sumar/contador
                 messagebox.showinfo("Reporte",f"El promedio de los Ingresos es de: {Promedio}")

           elif tipoSE_var.get()=="Cola":
              Cantidad=len(Treeview.get_children())
              messagebox.showinfo("Reporte",f"La cantidad de registros actualmente en el treeview es de: {Cantidad}")
                

        btnRe=tk.Button(alinear,text="Reporte",command=Reporte)
        btnRe.grid(row=12,column=2,pady=5,padx=5,sticky="w")

        #metodo para eliminear la primerra fila del treeview
        def Eliminar():
           datos=Treeview.get_children()
           if datos:
              Primera_Fila=datos[0]
              Treeview.delete(Primera_Fila)
           

        btnEli=tk.Button(alinear,text="Eliminar",command=Eliminar)
        btnEli.grid(row=12,column=3,pady=5,padx=5,sticky="w")

        #Boton de salir
        def SalirV2():
            ventana2.destroy()
        
        btnExit=tk.Button(alinear,text="Salir",command=SalirV2)
        btnExit.grid(row=12,column=4,pady=5,padx=5,sticky="w")


        #Creacion del treeview con su ajuste de tamaño en la ventana
        Treeview=ttk.Treeview(ventana2,columns=("Tipo de ID","Numero de ID","Nombre","Ingresos","Servicio","Modalidad","Tarifa Afiliacion","Fecha de Afiliacion"),show="headings")
        Treeview.heading("Tipo de ID",text="Tipo de ID")
        Treeview.column("Tipo de ID",width=100)

        Treeview.heading("Numero de ID",text="Numero de ID")
        Treeview.column("Numero de ID",width=100)

        Treeview.heading("Nombre",text="Nombre")
        Treeview.column("Nombre",width=100)

        Treeview.heading("Ingresos",text="Ingresos")
        Treeview.column("Ingresos",width=100)

        Treeview.heading("Servicio",text="Servicio")
        Treeview.column("Servicio",width=100)

        Treeview.heading("Modalidad",text="Modalidad")
        Treeview.column("Modalidad",width=100)

        Treeview.heading("Tarifa Afiliacion",text="Tarifa Afiliacion")
        Treeview.column("Tarifa Afiliacion",width=150)

        Treeview.heading("Fecha de Afiliacion",text="Fecha de Afiliacion")
        Treeview.column("Fecha de Afiliacion",width=150)

        Treeview.grid(row=13,column=0,)
        Treeview.place(x=10, y=430, width=890, height=120)

    #Mensaje de error de contraseña  
    else:
     messagebox.showerror("Error","Contraseña Incorrecta")

#Centar voton de inicio    
botones = tk.Frame(ventana1)
botones.pack(pady=10)

#BOton de Ingresar
btnI=tk.Button(botones,text="Ingresar",command=Validar)
btnI.grid(row=0,column=0,padx=5)

#Boton de Salir
def Salir():
    ventana1.destroy()
    
btnS=tk.Button(botones,text="Salir",command=Salir)
btnS.grid(row=0,column=1,padx=5)


ventana1.mainloop()
