#FMDM
#Ejercicio 3
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR:D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

# Ejercicio Clase Universidad
class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre

# Clase Carrera (especialidad)
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad

# Clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):
    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        # Imprimir los datos completos del estudiante
        print(f"👦El nombre del estudiante es {self.nombre}, tiene 🧮{self.edad} años, "
              f"su especialidad es 🚘{self.especialidad}. Estudia en la Universidad 👨‍🎓{self.Nombre}.")

# Crear objeto Estudiante
persona = Estudiante("Harvard")
# Asignar la especialidad
persona.carrera("Ingeniería Mecatrónica")
# Asignar nombre y edad, e imprimir
persona.datos(nombre="Flor", edad=17)