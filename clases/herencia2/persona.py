class Persona(object): #object indica que voy a involucrar la herencia
    
    def __init__(self, clave, nombre, edad): 
        self.clave = clave 
        self.nombre = nombre 
        self.edad = edad 
        
    def __str__(self): #las propieddes se encadenan debido a la estructura que usamos 
        return self.clave + " " + self.nombre + " " + str(self.edad) #str = convertir a cadena de texto y poder imprimir
    