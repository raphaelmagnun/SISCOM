class Produto:
    def __init__(self, nome, preco, estoque, categoria, fornecedor):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.categoria = categoria
        self.fornecedor = fornecedor

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, valor):
        valor_float = float(valor)
        if valor_float < 0:
            raise ValueError("O preço não pode ser negativo.")
        self._preco = valor_float

    @property
    def estoque(self):
        return self._estoque

    @estoque.setter
    def estoque(self, valor):
        valor_int = int(valor)
        if valor_int < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self._estoque = valor_int

    def apresentar(self):
        return (
            f"Produto: {self.nome}\n"
            f"Preço: R$ {self.preco:.2f}\n"
            f"Estoque: {self.estoque}\n"
            f"Categoria: {self.categoria.nome}\n"
            f"Fornecedor: {self.fornecedor.nome}\n"
        )

    def calcular_valor_estoque(self):
        return self.estoque * self.preco

    def adicionar_estoque(self, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        self.estoque = self.estoque + int(quantidade)
        return f"Adicionado {int(quantidade)} de '{self.nome}'. Estoque atual: {self.estoque}"

    def remover_estoque(self, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        qtd_int = int(quantidade)
        if self.estoque < qtd_int:
            raise ValueError(f"Estoque insuficiente para '{self.nome}'. Atual: {self.estoque}")
        self.estoque = self.estoque - qtd_int
        return f"Removido {qtd_int} de '{self.nome}'. Estoque atual: {self.estoque}"

    def esta_com_estoque_baixo(self, limite=5):
        return self.estoque <= limite