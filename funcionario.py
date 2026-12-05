class Conta:
    def __init__ (self, titular):
        self.titular = titular
        self.poupanca = 0

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError ("Digite um valor maior que zero")
        self.poupanca += valor

    @property
    def poupanca(self):
        return self._poupanca

    @poupanca.setter
    def poupanca(self, valor):
        if valor < 0:
            raise ValueError("O preço deve ser maior que zero.")
        self._poupanca = float(valor)


    def sacar(self, valor):
        self.poupanca -= valor


conta1 = Conta('Raphael')

conta1.poupanca = 100
conta1.depositar(100)
print(conta1.poupanca)
