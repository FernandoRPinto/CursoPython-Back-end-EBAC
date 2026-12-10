class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def emitir_som(self):
        print("O animal emitiu um som genérico.")

class Cachorro(Animal):
    def emitir_som(self):
        print("O cachorro latiu!")

class Gato(Animal):
    def emitir_som(self):
        print("O gato miou!")

meu_cachorro = Cachorro("Rex", 3)
meu_gato = Gato("Mia", 2)

meu_cachorro.emitir_som()
meu_gato.emitir_som()