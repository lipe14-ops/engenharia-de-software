from src.util import valid_schema

class RegistroService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, model):
        self.model.add(model)

    def is_valid(self, file):
        return valid_schema('./config/schema/registro.xsd', file)