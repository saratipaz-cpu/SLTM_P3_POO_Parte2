# SLTM
# POO en Python
# Ejercicios finales: Clases y métodos

# Se crea una clase llamada Persona (Clase Padre)
class Persona():
    # Se inicializan las variables
    def __init__(self, nombre,apellido):
        # Se toma el valor de nombre y se guarda en el parametro
        self.nombre=nombre
        # Se toma el valor de apellido y se guarda en el parametro
        self.apellido=apellido

    # Se unifican las variables 
    def nombre_completo(self):
        print(self.nombre + " " + self.apellido)

# Se crea la clase Estudiante, que sera clase hija de Persona
class Estudiante(Persona):
    #Inicializan las variables
    def __init__(self, nombre, apellido, carrera):
        # Se toman los atributos de la clase padre
        super().__init__(nombre, apellido)
        # Se toma el valor de carrrera y se guarda en el parametro 
        self.carrera = carrera
        
    # Metodo donde se muestra la carrera del Estudiante
    def mostrat_carrera(self):
        print(self.carrera)