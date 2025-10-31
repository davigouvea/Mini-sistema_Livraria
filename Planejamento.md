Planejamento do Projeto: Sistema de Livraria

Aluno: Davi Gouvea Santos 
Disciplina: Topicos Especiais em Software
Projeto: Mini-sistema de Gerenciamento de Livraria em Python.

1. Etapas do Desenvolvimento
O projeto foi dividido nas seguintes etapas macro:

Análise (Concluída):

Interpretação dos requisitos da atividade.

Definição das funcionalidades: Cadastro, Listagem e Venda.

Definição das regras de negócio: Validação de estoque, lógica de desconto (acima de R$ 100), validação de tipos (isinstance) e atualização de estoque (-=).

Planejamento (Concluído):

Definição da estrutura de dados: Foi escolhida uma Classe Livro para encapsular os dados (título, autor, preço, estoque) e facilitar a validação de tipos no construtor.

Definição da arquitetura: Um script principal (livraria.py) com um menu em loop (while True) e funções dedicadas para cada operação (cadastrar_livro, listar_livros, realizar_venda).



//Codificação (Concluída):

Implementação da classe Livro com o método __init__ (contendo as validações isinstance) e __str__ (para formatação da listagem).

Desenvolvimento da função main() para controlar o fluxo do menu.

Implementação das funções de cadastro (com try-except para inputs) e listagem (com enumerate).

Implementação da função de venda (com lógica de desconto, validação de estoque e atualização -=).

Adição de comentários explicativos no código.


//Testes (Concluído):

Testes de cadastro (dados válidos e inválidos).

Teste de listagem (vazia e com livros).

Teste de venda (com e sem desconto).

Teste de validação de estoque (tentativa de compra maior que o disponível).


//Entrega (Concluída):

Criação do repositório no GitHub.

Upload do código-fonte (livraria.py).

Criação deste documento de planejamento (PLANEJAMENTO.md).

Criação do README.md com instruções de uso e exemplos.