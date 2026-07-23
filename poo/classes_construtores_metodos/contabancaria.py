class ContaBancaria:

    def __init__(self, titular, saldo, ativo = False):
        self._titular = titular
        self._saldo = saldo
        self._ativo = ativo

    @property
    def titular (self):
        return self._titular
    
    @property
    def saldo (self):
        return self._saldo
    
    @property
    def ativo (self):
        return self._ativo
    
    
    def __str__(self):
        return f'Titular: {self.titular} | Saldo: {self.saldo}'
    
    def ativar_conta(self):
        self._ativo = not self._ativo

conta1 = ContaBancaria('Lola', 10000)
conta2 = ContaBancaria('Nando', 10000)
conta3 = ContaBancaria('Maria', 9000)

print(conta1)
conta2.ativar_conta()
print(conta2.ativo)
    