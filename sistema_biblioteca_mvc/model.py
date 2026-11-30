class ItensBiblioteca:
    def __init__(self, titulo, codigo, diaAtraso):
        self.titulo = titulo
        self.codigo = codigo
        self.diaAtraso = diaAtraso

    def MostrarMulta(self):
        return

class Livro(ItensBiblioteca):
    def __init__(self, titulo, codigo, diaAtraso, autor):
        super().__init__(titulo, codigo, diaAtraso)
        self.autor = autor

    def MostrarMulta(self):
        return self.diaAtraso * 2

class DVD(ItensBiblioteca):
    def __init__(self, titulo, codigo, diaAtraso, minutos):
        super().__init__(titulo, codigo, diaAtraso)
        self.minutos = minutos

    def MostrarMulta(self):
        return self.diaAtraso * 5