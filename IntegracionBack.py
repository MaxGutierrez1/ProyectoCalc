import math
class Integrate:
    def __init__(self,answer):
        self.answer=answer
    def trapecio(self,function,a,b):
        self.answer = (b-a)*(function(a)+function(b))*1/2
if __name__ == "__main__":
    o=Integrate(1,3)
    o.imprimir(0)
    
