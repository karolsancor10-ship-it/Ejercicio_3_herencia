
class Vehiculo(object): 
    def __init__(self,matricula,modelo,potenciaCV): 
        self.matricula = matricula 
        self.modelo = modelo 
        self.potenciaCV = potenciaCV 
        
    def __str__(self): 
        return self.matricula +" "+ self.modelo +" "+ str(self.potenciaCV) 
                                                    # str a potenciaCV porque de valor de letras lo combertimos a valor númerico
    
    def encender(self): 
        print("encendiendo vehículo...") 
        
    def acelerar(self): 
        print("Acelerando vehículo...") 
        
    def frenar(self): 
        print("Frenando vehículo...")
        
    