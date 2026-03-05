from clases.herencia1.taxi import Taxi 

def main():  #   matricula, modelo,CV, No.licencia
    coche = Taxi("123-GTO","Versa","1000","123-a")
        
    print(coche) 
    coche.encender() 
    coche.subir_pasajeros() 
    coche.acelerar() 
    coche.frenar() 
    coche.cobrar_cuota() 
    
if __name__ == '__main__': 
    main()