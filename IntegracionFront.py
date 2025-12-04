from tkinter import *
from tkinter import ttk
from ttkthemes import ThemedTk
from IntegracionBack import Integral
import re
import matplotlib.pyplot as pyplot
import numpy as np  
class App:
    def __init__(self, root):
        self.root = root
        root.geometry('600x650')
        root.resizable(False, False)
        
        #Estilos 
        style = ttk.Style()
        style.configure("Title.TLabel", font=("Helvetica", 18, "bold"), foreground="#333")
        style.configure("Result.TLabel", font=("Helvetica", 14, "bold"), foreground="#005fb8")
        style.configure("Error.TLabel", font=("Helvetica", 11), foreground="red")
        
        #Frame Principal 
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill='both', expand=True)

        self.title = ttk.Label(main_frame, text="Calculadora de Integración Numérica", style="Title.TLabel")
        self.title.pack(pady=(0, 20))
        
        func_frame = ttk.LabelFrame(main_frame, text="1. Función y Método", padding="15")
        func_frame.pack(fill='x', pady=5)
        func_frame.columnconfigure(1, weight=1)

        #Función
        ttk.Label(func_frame, text="Función f(x):").grid(column=0, row=0, sticky='w', padx=5, pady=5)
        self.func = ttk.Entry(func_frame, font=("Consolas", 11))
        self.func.grid(column=1, row=0, sticky='ew', padx=5, pady=5)
        
        #Método
        ttk.Label(func_frame, text="Método:").grid(column=0, row=1, sticky='w', padx=5, pady=5)
        self.n = StringVar()
        self.method = ttk.Combobox(func_frame, textvariable=self.n, state="readonly")
        self.method['values'] = ('Simpson 1/3', 'Simpson 3/8', 'Trapecio')
        self.method.grid(column=1, row=1, sticky='ew', padx=5, pady=5)
        self.method.current(0)

        #Parámetros de Integración
        parametros = ttk.LabelFrame(main_frame, text="2. Parámetros", padding="15")
        parametros.pack(fill='x', pady=10)        
        parametros.columnconfigure(1, weight=1)
        parametros.columnconfigure(3, weight=1)

        #Intervalos (a y b)
        ttk.Label(parametros, text="Límite Inferior (a):").grid(column=0, row=0, sticky='e', padx=5, pady=5)
        self.intera = ttk.Entry(parametros, width=10, justify='center')
        self.intera.grid(column=1, row=0, sticky='w', padx=5, pady=5)

        ttk.Label(parametros, text="Límite Superior (b):").grid(column=2, row=0, sticky='e', padx=5, pady=5)
        self.interb = ttk.Entry(parametros, width=10, justify='center')
        self.interb.grid(column=3, row=0, sticky='w', padx=5, pady=5)

        #Subintervalos(n)
        ttk.Label(parametros, text="Subintervalos (n):").grid(column=0, row=1, sticky='e', padx=5, pady=5)
        self.subinte = ttk.Entry(parametros, width=10, justify='center')
        self.subinte.grid(column=1, row=1, sticky='w', padx=5, pady=5)
        
        #Botón Calcular 
        self.btn = ttk.Button(main_frame, text="CALCULAR INTEGRAL", command=self.clicked)
        self.btn.pack(pady=15, ipadx=10, ipady=5)
        
        #Resultado 
        frameRes = ttk.LabelFrame(main_frame, text="Resultado", padding="20")
        frameRes.pack(fill='both', expand=True, pady=5)
        
        self.result = StringVar()
        self.result.set("Esperando datos...")
        
        # Label para mostrar el resultado o errores
        self.result_display = ttk.Label(frameRes, textvariable=self.result, style="Result.TLabel", anchor="center", wraplength=500)
        self.result_display.pack(expand=True)

    #Validaciones 
    def validateSub(self):
        n = self.subinte.get()
        if n.isdigit():
            if int(n) > 0:
                return int(n) 
        return False

    def validateInterval(self):
        restric = r"[^0-9pie\.\-\/\s]" 
        a = self.intera.get()
        b = self.interb.get()
        
        if re.search(restric, a) or re.search(restric, b):
            return False
        else:   
            return [a, b]
            
    def validateFunction(self):
        restric = r"[^0-9a-z\.\+\-\*/\(\)\^ \s]"
        function = self.func.get()
        
        if re.search(restric, function):
            return False
        else: 
            return function
        
    def graphics(self, function_string, a, b):
        #Convertimos los límites a float
        start = float(a)
        end = float(b)
        
        #Generamos 100 puntos entre a y b para que la curva se vea suave
        x = np.linspace(start, end, 100)
        

        functFixed = function_string.replace('^', '**')
        y = [eval(functFixed, {"x": i, "sin": np.sin, "cos": np.cos, "exp": np.exp, "e":np.e,"pi":np.pi}) for i in x]

        pyplot.plot(x, y)
        pyplot.axhline(0, color="black")
        pyplot.title(f"Gráfica de f(x) = {function_string}")
        pyplot.grid(True)
        pyplot.show()
    
    def clicked(self):
        self.result_display.configure(style="Result.TLabel")
        
        selection = self.method.get()
        valFunc = self.validateFunction()
        valInt = self.validateInterval()
        valSub = self.subinte.get() 

        if valFunc and valInt and valSub.isdigit() and int(valSub) > 0:
            
            answer = "Error"
            a, b = valInt
            n = int(valSub)
            
            try:
                limit_a = (float(a))
                limit_b = (float(b))

                if selection == 'Simpson 1/3':
                    answer = Integral.simpson13(valFunc, limit_a, limit_b, n)
                elif selection == 'Simpson 3/8':
                    answer = Integral.simpson38(valFunc, limit_a, limit_b, n) 
                elif selection == 'Trapecio':
                    answer = Integral.trapecio(valFunc, limit_a, limit_b, n)
                
                self.result.set(f"I ≈ {answer}")
                self.graphics(valFunc,a,b)

            except Exception as e:
                self.result_display.configure(style="Error.TLabel")
                self.result.set(f"Error de cálculo:\n{e}")
        
        else:
            self.result_display.configure(style="Error.TLabel")
            if not valFunc:
                self.result.set("Error: Función inválida.\nRevisa caracteres no permitidos.")
            elif not valInt:
                self.result.set("Error: Límites inválidos.\nSolo números, pi, e.")
            else:
                self.result.set("Error: Subintervalos.\nDebe ser un entero positivo.")

if __name__ == "__main__":
    root = ThemedTk(theme="arc")
    root.title("Calculadora de Integración")
    app = App(root)
    root.mainloop()