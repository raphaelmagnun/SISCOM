from models.categoria import Categoria
from models.fornecedor import Fornecedor
from models.produto import Produto
from models.produto_com_garantia import ProdutoComGarantia
from models.movimento_estoque import MovimentoEstoque


def main():
    cat_perifericos = Categoria("Periféricos", "Teclados, mouses e acessórios")
    forn_tech = Fornecedor("Tech Distribuidora", "(27) 99999-0000", "contato@techdist.com")

    mouse = Produto("Mouse Óptico", 75.0, 4, cat_perifericos, forn_tech)
    notebook = ProdutoComGarantia("Notebook 15\"", 3200.0, 8, cat_perifericos, forn_tech, 12)

    print("=== POLIMORFISMO COM apresentar() ===")
    catalogo = [mouse, notebook]
    for item in catalogo:
        print(item.apresentar())
        print(f"Estoque baixo? {'Sim' if item.esta_com_estoque_baixo() else 'Não'}\n")

    print("=== MOVIMENTAÇÕES DE ESTOQUE ===")
    mov1 = MovimentoEstoque("entrada", 6, "2026-12-03", mouse)
    print(mov1.executar())
    print("Resumo:", mov1.resumo_linha())

    mov2 = MovimentoEstoque("SAIDA", 3, "2026-12-03", notebook)
    print(mov2.executar())
    print("Resumo:", mov2.resumo_linha())

    print("\n=== TESTES DE INTEGRIDADE (TRY / EXCEPT) ===")
    casos_invalidos = [
        ("Preço negativo", lambda: setattr(mouse, "preco", -10.0)),
        ("Estoque negativo", lambda: setattr(mouse, "estoque", -1)),
        ("Garantia negativa", lambda: setattr(notebook, "meses_garantia", -6)),
        ("Tipo de movimento inválido", lambda: MovimentoEstoque("devolucao", 1, "2026-12-03", mouse)),
        ("Saída maior que o estoque", lambda: MovimentoEstoque("saida", 999, "2026-12-03", mouse).executar()),
    ]

    for descricao, acao in casos_invalidos:
        try:
            acao()
        except ValueError as erro:
            print(f"[{descricao}] Bloqueado corretamente -> {erro}")


if __name__ == "__main__":
    main()