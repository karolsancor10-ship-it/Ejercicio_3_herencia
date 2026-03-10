#Referencia de la clase:
from clases.herencia2.persona import Persona

class AutoParticular(Persona):
    def __init__(self, clave, nombre, edad, marca, color, placa):
        super().__init__(clave, nombre, edad)
        self.marca = marca
        self.color = color
        self.placa = placa
        
    def __str__(self):
        return super().__str__() +" "+ self.marca +" "+ self.color +" "+ self.placa#Agregamos solo los nuevos (marca, coor,placa)
        
    def subir_auto(self):
        print("Subiendo al auto...")
        
    def arrancar_auto(self):
        print("Encender la radio...")
        print("Arrancando auto...")
        
    def llegar_destino(self):
        print("Llegando al destino...")
        
    def bajar_auto(self):
        print("Bajando del auto...")