**Sistema de Gerenciamento de Livraria**

Projeto acadêmico desenvolvido em Python para a disciplina de Topicos Especiais de Software. O sistema simula o gerenciamento básico de uma livraria, permitindo cadastrar livros, listar o estoque e processar vendas.

**Funcionalidades**

O sistema opera via console e oferece as seguintes opções:

Cadastrar Livros: Adiciona novos livros ao sistema (Título, Autor, Preço e Estoque).

Listar Livros: Exibe todos os livros cadastrados, seus preços formatados (R$ XX.XX) e o estoque atual.

Realizar Vendas: Processa a venda de um livro (selecionado por índice), com as seguintes regras de negócio:

Validação de Estoque: Impede a venda se a quantidade desejada for maior que o estoque.

Política de Desconto: Aplica um desconto de 10% apenas se o valor bruto da compra ultrapassar R$ 100,00.

Atualização de Estoque: O estoque é debitado automaticamente (-=) após cada venda.



**Como Rodar o Projeto**

Certifique-se de ter o Python 3.x instalado.

Clone este repositório:

Bash

git clone https://github.com/davigouvea/Mini-sistema_Livraria.git
Navegue até a pasta do projeto:

Bash

cd Mini-Sistema_Livraria
Execute o script principal:

Bash

python livraria.py
