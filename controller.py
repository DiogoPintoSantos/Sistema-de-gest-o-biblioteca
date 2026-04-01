# controller.py
# Este arquivo define a classe que gerencia as operações da biblioteca, como adicionar itens e listar o acervo.

class GestorBiblioteca:
    def __init__(self):
        self.acervo = [] # Lista para armazenar os itens da biblioteca

    def adicionar_item(self, item):
        self.acervo.append(item)
        print(f"\nSucesso '{item.titulo}' foia adicionado à biblioteca.")

    def listar_acervo(self):
        print("\n--- Acervo da Biblioteca ---")
        if not self.acervo:
            print("O acervo está vazio.")
        else:
            for item in self.acervo:
                item.exibir_detalhes()
                print("-" * 20)