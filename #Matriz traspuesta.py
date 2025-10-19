#Matriz traspuesta
#Consideraciones: La matriz debe de ser cuadrada.
from tkinter import Tk, Button, Label, Entry, Text, Toplevel as tp
from random import randint

class matriztranspuesta_ejercicioencasa(Tk):
    def __init__(self):
        super().__init__()

        self.title("Matriz traspuesta"); self.config(bg="skyblue") 

        #matriz 1
        Label(self, text="Ingrese el número de columnas").pack()
        self.c1=Entry(self); self.c1.pack()
        Label(self, text="Ingrese el número de filas").pack()
        self.r1=Entry(self); self.r1.pack()
        Button(self, text="Crear", command=self.crearmatriz).pack()

        #bloques de texto para ver la matriz completa
        self.mtxt1=Text(self, width=25, height=15); self.mtxt1.pack()
        self.matriz=[]
    

        Button(self, text="Trasponer", command=self.invocar).pack()

    def crearmatriz(self):
        rowy=int(self.r1.get())
        colx=int(self.c1.get())
        self.matriz=[None]*rowy
        for i in range(rowy):
            self.matriz[i]=[0]*colx
        #print (self.matriz)

        #recorrido de matriz
        for y in range (rowy):
            for x in range (colx):
                self.matriz[y][x]=randint(1, 9)
        s=""
        for y in range(rowy):
            for x in range(colx):
                #print(s, n)
                s += "|" +"%2d" % self.matriz[y][x]
            s += "\n"

        self.mtxt1.insert(1.0, s)



    def trasponer(self, rowy, colx):

        v=tp(self)
        v.geometry("250x250"); v.config(bg="skyblue")
        texto=Text(v, width=35, height=15);texto.pack()

        cxt=0
        ryt=0
        matriz=[]

        for y in range (rowy): # asignamos a las dimensiones de la matriz traspuesta las de la matriz, pero al revés
            cxt+=1
        for x in range(colx):
            ryt+=1
        #creamos la matriz trans
        matriz=[0]*ryt
        for i in range (ryt):
            matriz[i]=[0]*cxt

        for y in range(rowy):
            for x in range (colx):
                matriz[x][y]=self.matriz[y][x]

        s=""
        for y in range(ryt):
            for x in range(cxt):
                #print(s, n)
                s += "|" +"%2d" % matriz[y][x]
            s += "\n"

        texto.insert(1.0, s)

    def invocar(self):
        r=int(self.r1.get())
        c=int(self.c1.get())
        self.trasponer(r, c)

matriztranspuesta_ejercicioencasa().mainloop()