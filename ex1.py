import math

class Circulo:
    
    def __init__(self):
        self.__raio = 0.0

    def set_raio(self, v: float):
        self.__raio = v

    def get_raio(self) -> float:
        return self.__raio

    def calc_area(self) -> float:
        return math.pi * self.__raio ** 2

    def calc_circunferencia(self) -> float:
        return 2 * math.pi * self.__raio
x = Circulo()
x.set_raio(float(input('Insira o raio')))
a = x.calc_area()
c = x.calc_circunferencia()
print(f'Circunferencia:{c} Area:{a}')