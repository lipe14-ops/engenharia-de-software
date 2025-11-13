class ViaDeAcessoService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, via_de_acesso):
        self.model.add(via_de_acesso)

