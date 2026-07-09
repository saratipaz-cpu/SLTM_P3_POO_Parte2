# SLTM
# POO en Python
# Ejercicios finales: Clases y métodos
# Se crea la clase Calculadora
class Calculadora():
    # Se inicializan las variables
    def __init__(self, num1,num2):
        # Se le asigna el valor de num1 al parametro num1
        self.num1= num1
        # Se le asigna el valor de num2 al parametro num2
        self.num2 = num2
    # Se crea el metodo Suma
    def suma(self):
        # Se operan los valores
        resultado =self.num1 + self.num2
        # Se imprime el resultado
        print(f"El resultado de la operacion de: {self.num1} + {self.num2} = {resultado} ")
    # Se crea el metodo Resta
    def resta(self):
        # Se operan los valores
        resultado =self.num1 - self.num2
        # Se imprime el resultado
        print(f"El resultado de la operacion de: {self.num1} - {self.num2} = {resultado} ")

    # Se crea el metodo Division
    def division(self):
        # Se operan los valores
        resultado =self.num1 // self.num2
        # Se imprime el resultado
        print(f"El resultado de la operacion de: {self.num1} // {self.num2} = {resultado} ")

    # Se crea el metodo Multiplicacion
    def multiplicacion(self):
        # Se operan los valores
        resultado =self.num1 * self.num2
        # Se imprime el resultado
        print(f"El resultado de la operacion de: {self.num1} * {self.num2} = {resultado} ")
# Se crea el objeto operacion
operacion=Calculadora(25,5)
# Realiza el metodo sumar
operacion.suma()
# Se crea el objeto operacion
operacion=Calculadora(25,5)
# Realiza el metodo restar
operacion.resta()
# Se crea el objeto operacion
operacion=Calculadora(25,3)
# Realiza el metodo division
operacion.division()
# Se crea el objeto operacion
operacion=Calculadora(8,4)
# Realiza el metodo sumar
operacion.multiplicacion()