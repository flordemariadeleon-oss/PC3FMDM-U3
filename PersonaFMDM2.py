#FMDM
#5TO COMPU A
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR:D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

class Persona():
    def __init__(self,nom,ape):
        self.nombre=nom
        self.apellido=ape

    def nombre_completo(self):
        print(self.nombre +" "+self.apellido)

class Estudiante(Persona):
    def __init__(self,nom,ape,carr):
        super().__init__(nom,ape)
        self.carreras=carr

    def mostrar_carrera(self):
        print(self.carrera)

