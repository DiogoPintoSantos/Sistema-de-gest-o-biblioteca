#main.py
# Este arquivo é o ponto de entrada do sistema de gestão de biblioteca. Ele interage com o usuário e utiliza as classes definidas em models.py e controller.py para realizar as operações.

from models import Livro, Revista
from controller import GestorBiblioteca


def iniciar_sistema():
    gestor = GestorBiblioteca()

    while True:
        print("\n=== Menu da Biblioteca ===")
        print("1. Adicionar livro")
        print("2. Adicionar revista")
        print("3. Listar Acervo")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titulo = input("Título do livro: ")
            ano = input("Ano de publicação: ")
            autor = input("Autor do livro: ")
            novo_livro = Livro(titulo, ano, autor)
            gestor.adicionar_item(novo_livro)
        elif opcao == "2":
            titulo = input("Título da revista: ")
            ano = input("Ano de publicação: ")
            edicao = input("Número da edição: ")
            nova_revista = Revista(titulo, ano, edicao)
            gestor.adicionar_item(nova_revista)
        elif opcao == "3":
            gestor.listar_acervo()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    iniciar_sistema()