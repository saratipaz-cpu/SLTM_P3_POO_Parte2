# SLTM
# POO en Python
# Ejercicios finales: Clases y métodos



# Se crea la clase Estudiante
class Estudiante():
    # Se inicializan las variables
    def __init__(self, nombre, nota):
        # Se utiliza el parametro nombre en la variable nombre
        self.nombre = nombre
        # Se utiliza el parametro nota en la variable nota
        self.nota = nota

    # Se crea el metodo imprimir donde indicara los valores agregados
    def imprimir(self):
        print(f"Nombre: {self.nombre} Nota: {self.nota}")

    # Se crea el metodo para poder verificar el ha ganado o no 
    def resultados(self):
        # Si la nota es mayor o igual a 
        if self.nota >= 60:
            # Si cumple con lo requerido
            print("Has APROBADO!")
        else: 
            # Si no llego a la nota
            print("Has REPROBADO!")

# Se crea el obtejo estudiante1 y se agregan valores
estudiante1= Estudiante("Sara" , 55)
#Manda a imprimir los datos
estudiante1.imprimir()
#Se notifican los resultados
estudiante1.resultados()

# Se crea otro objeto llamado estudiante2
estudiante2 = Estudiante("Tipaz", 78)
# Manda a imprimir los resultados
estudiante2.imprimir()
#Se notifican los resultados
estudiante2.resultados()