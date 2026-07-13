#FMDM
#5TO COMPU A
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR:D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def imprimir(self):
        print(f"👦Nombre:{self.nombre} nNota: {self.nota} ")

    def resultados(self):
        if self.nota >=7:
            print("👍Has APROBADO!")
        else:
            print("❌Has REPROBADO!")

estudiante1 = Estudiante("Flor", 5)
estudiante1.imprimir()
estudiante1.resultados()

estudiante2=Estudiante("De Leon", 60)
estudiante2.imprimir()
estudiante2.resultados()
