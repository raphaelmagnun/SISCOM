class MovimentoEstoque:
    TIPOS_VALIDOS = ("entrada", "saida")

    def __init__(self, tipo, quantidade, data, produto):
        self.tipo = tipo
        if int(quantidade) <= 0:
            raise ValueError("A quantidade do movimento deve ser maior que zero.")
        self.quantidade = int(quantidade)
        self.data = data
        self.produto = produto

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, valor):
        if not isinstance(valor, str):
            raise ValueError("Tipo inválido. Use 'entrada' ou 'saida'.")
        tipo_normalizado = valor.strip().lower()
        if tipo_normalizado not in self.TIPOS_VALIDOS:
            raise ValueError("Tipo inválido. Use 'entrada' ou 'saida'.")
        self._tipo = tipo_normalizado

    def executar(self):
        if self.quantidade <= 0:
            raise ValueError("A quantidade do movimento deve ser maior que zero.")
        if self.tipo == "entrada":
            return self.produto.adicionar_estoque(self.quantidade)
        return self.produto.remover_estoque(self.quantidade)

    def resumo_linha(self):
        return (
            f"[{self.data}] {self.tipo.upper()} - "
            f"{self.produto.nome} ({self.quantidade} un.)"
        )

    def apresentar(self):
        return (
            f"Data: {self.data}\n"
            f"Tipo: {self.tipo}\n"
            f"Produto: {self.produto.nome}\n"
            f"Quantidade: {self.quantidade}\n"
        )