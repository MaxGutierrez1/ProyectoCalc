from tkinter import *
from tkinter import ttk
from ttkthemes import ThemedTk
from IntegracionBack import Integrate

class App:
    def __init__(self,root):
        root.geometry('750x600')
        #Back import
        self.back = Integrate
        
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
        
        #Button calcular
        def clicked():
            selection = self.method.get()
            if(selection=='Simpson 1/3'):
                print(2)
        self.btn=Button(root, text="Calcular",command=clicked)
        self.btn.grid(column=2,row=1)



if __name__ == "__main__":
    root=ThemedTk(theme="arc")
    root.title("Calculadora de integración numérica")
    app = App(root)
    root.mainloop()