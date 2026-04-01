# models.py
# Este arquivo define as classes que representam os dados do sistema de gestão de biblioteca.

class Itembiblioteca:
    def __init__(self, titulo, ano):
        self.titulo = titulo
        self.ano = ano
        self._disponivel = True

    def exibir_detalhes(self):
        status = "Disponível" if self._disponivel else "Emprestado"
        print (f"[{status}] {self.titulo} ({self.ano})")


# Livro e Revista herdam de Itembiblioteca, ou seja, são tipos de itens que a biblioteca pode ter.
class Livro(Itembiblioteca):
    def __init__(self, titulo, ano , autor):
        super().__init__(titulo, ano)
        self.autor = autor

    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f"Autor: {self.autor}")

class Revista(Itembiblioteca):
    def __init__(self, titulo, ano , edicao):
        super().__init__(titulo, ano)
        self.edicao = edicao

    def exibir_detalhes(self):
        super().exibir_detalhes()
        print(f"Edição: {self.edicao}")