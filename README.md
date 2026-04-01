# Sistema de Gestão de Biblioteca

Projeto em Python orientado a objetos para simular a gestão básica de uma biblioteca em linha de comando.

O sistema permite cadastrar itens no acervo e visualizar os dados cadastrados, separando a lógica em classes de modelo, controle e execução principal.

## Funcionalidades

- Adicionar livros ao acervo.
- Adicionar revistas ao acervo.
- Listar todos os itens cadastrados.
- Exibir informações específicas de cada tipo de item.

## Estrutura do Projeto

- `main.py`: ponto de entrada da aplicação e menu interativo.
- `controller.py`: classe responsável por gerenciar o acervo.
- `models.py`: classes que representam os itens da biblioteca.
- `database.py`: arquivo reservado para futura persistência de dados.
- `view.py`: arquivo reservado para futuras interfaces de apresentação.

## Modelagem

O projeto segue uma abordagem orientada a objetos com herança:

- `Itembiblioteca`: classe base com atributos comuns, como título, ano e estado de disponibilidade.
- `Livro`: herda de `Itembiblioteca` e adiciona o autor.
- `Revista`: herda de `Itembiblioteca` e adiciona a edição.
- `GestorBiblioteca`: controla a lista de itens do acervo e a exibição dos dados.

## Requisitos

- Python 3 instalado.

## Como Executar

1. Abra o terminal na pasta do projeto.
2. Execute o arquivo principal:

```bash
python main.py
```

Se no seu ambiente o comando estiver configurado dessa forma, você também pode usar:

```bash
python3 main.py
```

## Como Usar

Ao iniciar o programa, você verá um menu com as opções:

- `1` para adicionar um livro.
- `2` para adicionar uma revista.
- `3` para listar o acervo.
- `0` para sair.

Exemplo de fluxo:

1. Escolha a opção de cadastro.
2. Informe os dados solicitados.
3. Use a opção de listagem para conferir os itens adicionados.

## Observações

- O sistema atual funciona apenas em memória, sem banco de dados ou arquivos de persistência.
- Não há, por enquanto, funcionalidades de empréstimo, devolução, remoção ou busca.
- Os arquivos `view.py` e `database.py` ainda estão como base para evolução futura.

## Melhorias Futuras

- Implementar persistência de dados.
- Adicionar empréstimo e devolução de itens.
- Criar busca por título, autor ou ano.
- Organizar uma interface mais separada entre visualização e regras de negócio.

## Licença

Projeto acadêmico ou de estudo. Caso queira, você pode adaptar esta seção com a licença desejada.
