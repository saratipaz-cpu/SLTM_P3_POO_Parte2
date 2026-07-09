# SLTM
# POO en Python
# Ejercicios finales: Clases y métodos

# Se crea la clase Fabrica como clase padre
class Fabrica():
    # Se inicializan las variables
    def __init__(self, llantas, color, precio):
        # Se toma el valor de la variable y se ingresa en el parametro
        self.llantas = llantas
        # Se toma el valor de la variable y se ingresa en el parametro
        self.color = color
        # Se toma el valor de la variable y se ingresa en el parametro
        self.precio = precio

# Se crea la clase Moto que es clase hija de Fabrica
class Moto(Fabrica):
    
    #Se crea el metodo para indicar elementos
    def cantidad(self):
        # Se imprime el resultado
        print("La cantidad de llantas: {}nEl color es: {}nEl precio es: {}".format(self.llantas,self.color, self.precio))

# Se crea la clase Carro que es clase hija de Fabrica
class Carro(Fabrica):
    
    #Se crea el metodo para indicar elementos
    def cantidad(self):
        # Se imprime el resultado
        print("La cantidad de llantas: {}nEl color es: {}nEl precio es: {}".format(self.llantas,self.color, self.precio))

    
print("OBJETO=moto")

# Se crea el objeto de la clase Moto
moto=Moto(2,"Gris","Q250.00")
# Se llama la clase donde muestra resultados
moto.cantidad()

print("OBJETO=carro")

# Se crea el objeto de la clase Carro
moto=Moto(2,"Gris","Q200.00")
#Se llama la clase donde muestra resultados
moto.cantidad()