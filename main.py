from clases.herencia1.taxi import Taxi 
from clases.herencia1.auto_particular import AutoParticular
def main():  #   matricula, modelo,CV, No.licencia
    coche = Taxi("123-GTO","Versa",1000,"123-a")
        
    print("*******************")
    print(coche) 
    coche.encender() 
    coche.subir_pasajeros() 
    coche.acelerar() 
    coche.frenar() 
    coche.cobrar_cuota() 

    #Crear el objeto de la clase
    ap = AutoParticular("456","Karol","18","Jeep","azul marino","abc") #Pasra los valores por parámetro
    ap.subir_auto()
    ap.arrancar_auto()
    ap.llegar_destino()
    ap.bajar_auto()
    print("Datos del usuario: ")
    print(ap)

if __name__ == '__main__': 
    main()