class RegistroService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, model):
        self.model.add(model)
