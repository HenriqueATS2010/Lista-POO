class Viagem:

    def __init__(self):
        self.__distancia = 0.0
        self.__tempo = 0.0
        
    def set_distancia(self, d: float):
        self.__distancia = d

    def set_tempo(self, t: float):
        self.__tempo = t

    def get_distancia(self) -> float:
        return self.__distancia

    def get_tempo(self) -> float:
        return self.__tempo

    def velocidade_media(self) -> float:
        if self.__tempo == 0:
            return 0 
        return self.__distancia / self.__tempo
v = Viagem()

v.set_distancia(150)  
v.set_tempo(2)         

print("Distância:", v.get_distancia())
print("Tempo:", v.get_tempo())
print("Velocidade média:", v.velocidade_media(), "km/h")