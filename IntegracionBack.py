import math

class Integral:
    def __init__(self, answer=0):
        self.answer = answer

    def trapecio(function, a, b, n):
        evaluations = []
        deltax = (b - a) / n
        
        for i in range(n + 1):
            x = a + (i * deltax)
            allowedNames = {"x": x, "math": math, "sin": math.sin, "cos": math.cos, "exp": math.exp, "tan": math.tan, "pi": math.pi, "e":math.e}
            try:
                val = eval(function, allowedNames)
                evaluations.append(val)
            except ZeroDivisionError:
                print(f"Error: División por cero en x={x}")
                return None

        #Fórmula Trapecio: (h/2) * [y0 + 2*sum(medios) + yn]
        suma = sum(evaluations[1:-1])
        resultado = (deltax / 2) * (evaluations[0] + (2 * suma) + evaluations[-1])
        return resultado

    def simpson13(function, a, b, n):
        #Simpson 1/3 requiere que n sea par
        if n % 2 != 0:
            print("Error: Para Simpson 1/3, 'n' debe ser un número par.")
            return None

        evaluations = []
        deltax = (b - a) / n 

        for i in range(n + 1):
            x = a + (i * deltax)
            allowedNames = {"x": x, "math": math, "sin": math.sin, "cos": math.cos, "exp": math.exp, "tan": math.tan, "pi": math.pi, "e":math.e}
            try:
                val = eval(function, allowedNames)
                evaluations.append(val)
            except ZeroDivisionError:
                print(f"Error: División por cero en x={x}")
                return None

        #Fórmula Simpson 1/3 (h/3) * [y0 + 4*(impares) + 2*(pares) + yn]
        #Elementos impares se multiplican por 4
        suma_impares = sum(evaluations[1:-1:2])
        #Elementos pares se multiplican por 2
        suma_pares = sum(evaluations[2:-1:2])

        resultado = (deltax / 3) * (evaluations[0] + (4 * suma_impares) + (2 * suma_pares) + evaluations[-1])
        return resultado

    def simpson38(function, a, b, n):
        #Simpson 3/8 requiere que n sea MÚLTIPLO DE 3
        if n % 3 != 0:
            print("Error: Para Simpson 3/8, 'n' debe ser un múltiplo de 3.")
            return None
            
        evaluations = []
        deltax = (b - a) / n

        #Ciclo de evaluación (Idéntico a Trapecio)
        for i in range(n + 1):
            x = a + (i * deltax)
            allowedNames = {"x": x, "math": math, "sin": math.sin, "cos": math.cos, "exp": math.exp, "tan": math.tan, "pi": math.pi, "e":math.e}
            try:
                val = eval(function, allowedNames)
                evaluations.append(val)
            except ZeroDivisionError:
                print(f"Error: División por cero en x={x}")
                return None

        #Fórmula Simpson 3/8: (3h/8) * [y0 + 3*y1 + 3*y2 + 2*y3 + ... + yn]
        suma = 0
        #Recorremos los elementos intermedios 
        for i in range(1, n):
            #Si el índice es múltiplo de 3, multiplicamos por 2
            if i % 3 == 0:
                suma += 2 * evaluations[i]
            #Si no, multiplicamos por 3
            else:
                suma += 3 * evaluations[i]

        resultado = (3 * deltax / 8) * (evaluations[0] + suma + evaluations[-1])
        return resultado

if __name__ == "__main__":
    o = Integral()
    
