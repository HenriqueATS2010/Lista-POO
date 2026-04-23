class EntradaCinema:

    def __init__(self, dia: str, horario: int, meia: bool):
        self.__dia = dia.lower()
        self.__horario = horario
        self.__meia = meia

    def get_dia(self):
        return self.__dia

    def get_horario(self):
        return self.__horario

    def get_meia(self):
        return self.__meia

    def set_dia(self, dia):
        self.__dia = dia.lower()

    def set_horario(self, horario):
        self.__horario = horario

    def set_meia(self, meia):
        self.__meia = meia

    def calcular_valor(self):
        if self.__dia in ["segunda", "terca", "quinta"]:
            preco = 16
        elif self.__dia in ["sexta", "sabado", "domingo"]:
            preco = 20
        elif self.__dia == "quarta":
            return 8  

        if self.__horario >= 17:
            preco *= 0.5

        if self.__meia:
            preco *= 0.5

        return preco
    
e = EntradaCinema("sexta", 18, True)

print("Dia:", e.get_dia())
print("Horário:", e.get_horario())
print("Meia:", e.get_meia())
print("Valor da entrada: R$", e.calcular_valor())