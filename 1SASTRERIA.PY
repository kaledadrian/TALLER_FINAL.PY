from abc import ABC, abstractmethod

class Prenda(ABC):
    def __init__(self, tipo, tela):
        self.tipo = tipo
        self.tela = tela

    @abstractmethod
    def confeccionar(self):
        pass

    @abstractmethod
    def __str__(self):
        pass