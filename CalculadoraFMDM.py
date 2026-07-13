#FLOR DE MARIA DE LEON MONTES
#5TO COMPU A
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("FLOR:D")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

class Calculadora():
    def __init__(self, num1,num2):
        self._num1 = num1
        self._num2 = num2

    def suma(self):
        resultado = self._num1 + self._num2
        print(f"➕El resultado de la suma: {self._num1} +{self._num2}= {resultado}")

    def resta(self):
        resultado = self._num1 - self._num2
        print(f"➖El resultado de la resta es: {self._num1}-{self._num2}={resultado}")

    def division(self):
        resultado = self._num1 // self._num2
        print(f"➗El resultado de la division es: {self._num1} // {self._num2}={resultado}")

    def multiplicacion(self):
        resultado=self ._num1 * self ._num2
        print(f"✖️El resultado de la multiplicacion es: {self._num1}* {self._num2}= {resultado}")

operacion = Calculadora(19,5)
operacion.suma()

operacion=Calculadora(19,5)
operacion.resta()

operacion = Calculadora(19,5)
operacion.division()

operacion = Calculadora(8,4)
operacion.multiplicacion()