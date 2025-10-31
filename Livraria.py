import time

class Livro:
    def __init__(self, titulo: str, autor: str, preco: float, estoque: int):
        
        # Validação Obrigatória
        if not isinstance(preco, float):
            raise TypeError(f"Erro de sistema: Preço deve ser 'float', mas foi recebido '{type(preco)}'.")
        if not isinstance(estoque, int):
            raise TypeError(f"Erro de sistema: Estoque deve ser 'int', mas foi recebido '{type(estoque)}'.")

        self.titulo = titulo
        self.autor = autor
        self.preco = preco
        self.estoque = estoque

    def __str__(self):
        """Representação em string do livro para listagem (com preço formatado)."""
        return f"{self.titulo} (Autor: {self.autor}) - R$ {self.preco:.2f} [Estoque: {self.estoque}]"

def cadastrar_livro(livraria: list):
    """
    Solicita os dados ao usuário e adiciona um novo livro (objeto)
    à lista da livraria, com validação de entrada.
    """
    print("\n--- Cadastro de Novo Livro ---")
    titulo = input("Digite o título: ")
    autor = input("Digite o autor: ")

    # Validação de Preço
    while True:
        try:
            preco_str = input("Digite o preço (ex: 29.99): ")
            preco_float = float(preco_str.replace(',', '.')) 
            if preco_float <= 0:
                print("Erro: O preço deve ser um valor positivo.")
                continue
            break
        except ValueError:
            print("Erro: Entrada inválida. Digite um número válido para o preço.")

    # Validação de Estoque
    while True:
        try:
            estoque_str = input("Digite a quantidade em estoque: ")
            estoque_int = int(estoque_str)
            if estoque_int < 0:
                print("Erro: O estoque não pode ser negativo.")
                continue
            break
        except ValueError:
            print("Erro: Entrada inválida. Digite um número inteiro.")

    try:
        novo_livro = Livro(titulo, autor, preco_float, estoque_int)
        livraria.append(novo_livro)
        print(f"Sucesso! Livro '{novo_livro.titulo}' cadastrado.")
    
    except TypeError as e:
        print(f"Erro interno ao criar livro: {e}")

def listar_livros(livraria: list):
    """Exibe todos os livros cadastrados com formatação."""
    print("\n--- Livros Cadastrados ---")
    if not livraria:
        print("Nenhum livro cadastrado no sistema.")
        return

    for i, livro in enumerate(livraria, start=1):
        print(f"Índice {i}: {livro}")

def realizar_venda(livraria: list):
    """Processa a venda de um livro, validando estoque e aplicando descontos."""
    print("\n--- Realizar Venda ---")
    
    if not livraria:
        print("Nenhum livro cadastrado para vender.")
        return

    # Listar livros para o usuário escolher
    listar_livros(livraria)
    
    # Escolher livro pelo índice
    try:
        idx_str = input("\nDigite o ÍNDICE do livro que deseja vender: ")
        idx_int = int(idx_str)

        if 0 < idx_int <= len(livraria):
            livro_escolhido = livraria[idx_int - 1]
        else:
            print("Erro: Índice inválido.")
            return
            
    except ValueError:
        print("Erro: Índice deve ser um número.")
        return

    # Informar quantidade
    try:
        qtd_str = input(f"Quantos exemplares de '{livro_escolhido.titulo}' deseja vender? ")
        qtd_int = int(qtd_str)
        if qtd_int <= 0:
            print("Erro: A quantidade deve ser positiva.")
            return
    except ValueError:
        print("Erro: Quantidade deve ser um número inteiro.")
        return

    # Validações Obrigatórias de Venda

    # Validar Estoque
    if qtd_int > livro_escolhido.estoque:
        print(f"Erro: Venda não realizada. Estoque insuficiente.")
        print(f"Desejado: {qtd_int} | Disponível: {livro_escolhido.estoque}")
        return

    # Calcular valores e desconto
    valor_bruto = livro_escolhido.preco * qtd_int
    desconto_aplicado = 0.0

    if valor_bruto > 100.00:
        desconto_aplicado = valor_bruto * 0.10
        print("Info: Desconto de 10% aplicado por compra acima de R$ 100,00.")
    
    valor_final = valor_bruto - desconto_aplicado

    # Atualização de Estoque
    # Operador de atribuição
    livro_escolhido.estoque -= qtd_int

    # Relatório de Venda e Estoque
    print("\n--- 🧾 Recibo da Venda ---")
    print(f"Livro:         {livro_escolhido.titulo}")
    print(f"Quantidade:    {qtd_int}")
    print(f"Valor Bruto:   R$ {valor_bruto:.2f}")
    print(f"Desconto:      R$ {desconto_aplicado:.2f}")
    print(f"Valor Final:   R$ {valor_final:.2f}")
    print("-------------------------------")
    print("Venda realizada com sucesso!")
    
    print("\n--- 📈 Estoque Atualizado ---")
    print(f"Novo estoque de '{livro_escolhido.titulo}': {livro_escolhido.estoque} unidades.")


def main():
    """Função principal que executa o menu do sistema."""

    livraria_db = []

    try:
        livraria_db.append(Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 59.90, 10))
        livraria_db.append(Livro("Duna", "Frank Herbert", 89.50, 5))
        livraria_db.append(Livro("Neuromancer", "William Gibson", 45.00, 8))
    except TypeError as e:
        print(f"Erro na carga inicial: {e}")


    print("Bem-vindo ao Sistema de Gerenciamento da Livraria!")

    while True:
        print("\n--- Menu Principal ---")
        print("1. Cadastrar Livro")
        print("2. Listar Livros")
        print("3. Realizar Venda")
        print("4. Sair")
        
        escolha = input("Escolha uma opção (1-4): ")

        if escolha == '1':
            cadastrar_livro(livraria_db)
        
        elif escolha == '2':
            listar_livros(livraria_db)
        
        elif escolha == '3':
            realizar_venda(livraria_db)
        
        elif escolha == '4':
            print("Saindo do sistema... Até logo!")
            time.sleep(1)
            break
        
        else:
            print("Opção inválida. Tente novamente.")
        
        input("\nPressione [Enter] para continuar...")


if __name__ == "__main__":
    main()