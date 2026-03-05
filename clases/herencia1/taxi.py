from clases.herencia1.vehiculo import Vehiculo

class Taxi(Vehiculo): 

    def __init__(self, matricula, modelo, potenciaCV,numero_licencia): 
        super().__init__(matricula, modelo, potenciaCV) 
        self.numero_licencia = numero_licencia
        
    def __str__(self): 
        return super().__str__() + " " + str(self.numero_licencia) 
    
    def subir_pasajeros(self): 
        print('Subiendo pasajeros...') 
    
    def cobrar_cuota(self): 
        print('Cobrando cuota...')