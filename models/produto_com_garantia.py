from models.produto import Produto


class ProdutoComGarantia(Produto):
    def __init__(self, nome, preco, estoque, categoria, fornecedor, meses_garantia):
        super().__init__(nome, preco, estoque, categoria, fornecedor)
        self.meses_garantia = meses_garantia

    @property
    def meses_garantia(self):
        return self._meses_garantia

    @meses_garantia.setter
    def meses_garantia(self, valor):
        meses_int = int(valor)
        if meses_int < 0:
            raise ValueError("Os meses de garantia não podem ser negativos.")
        self._meses_garantia = meses_int

    def descricao_garantia(self):
        if self.meses_garantia == 0:
            return "Sem garantia estendida/contratual."
        unidade = "mês" if self.meses_garantia == 1 else "meses"
        return f"Garantia de {self.meses_garantia} {unidade}."

    def apresentar(self):
        base = super().apresentar().rstrip("\n")
        return f"{base}\nGarantia: {self.descricao_garantia()}\n"