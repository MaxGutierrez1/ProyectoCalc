from tkinter import *
from tkinter import ttk
from ttkthemes import ThemedTk
from IntegracionBack import Integracion

class App:
    def __init__(self,root):
        root.geometry('750x600')
        self.back = Integracion
        self.title= Label(root,text="Calculadora de integración numérica",font=("",16))
        self.title.grid()
        
        #Method selection
        self.n = StringVar()
        self.method = ttk.Combobox(root, width = 27, textvariable = self.n)
        self.method['values'] = (' Simpson 1/3', 
                                ' Simpson 3/8',
                                ' Trapecio',)
        self.method.grid(column = 0, row = 1)
        self.method.current()
        #Entry function
        self.func=Entry(root,width=35)
        self.func.grid(column=1,row=1)
        
        #Button calcular logic
        def clicked():
            selection = self.method.get()
            carg=Label(root, text="Calculando...")
            carg.grid()
        btn=Button(root, text="Calcular",command=clicked)
        btn.grid(column=2,row=1)



if __name__ == "__main__":
    root=ThemedTk(theme="arc")
    root.title("Calculadora de integración numérica")
    app = App(root)
    root.mainloop()