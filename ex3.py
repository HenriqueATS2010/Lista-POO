class ContaBancaria:

    def __init__(self, titular: str, numero: int):
        self.__titular = titular
        self.__numero = numero
        self.__saldo = 0.0

    def get_titular(self) -> str:
        return self.__titular

    def get_numero(self) -> int:
        return self.__numero

    def get_saldo(self) -> float:
        return self.__saldo

    def set_titular(self, titular: str):
        self.__titular = titular

    def set_numero(self, numero: int):
        self.__numero = numero

    def depositar(self, valor: float):
        if valor > 0:
            self.__saldo += valor
        else:
            print("Valor inválido para depósito.")

    def sacar(self, valor: float):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor
        else:
            print("Saldo insuficiente ou valor inválido.")

conta = ContaBancaria("João", 12345)

conta.depositar(500)
conta.sacar(200)

print("Titular:", conta.get_titular())
print("Número:", conta.get_numero())
print("Saldo:", conta.get_saldo())