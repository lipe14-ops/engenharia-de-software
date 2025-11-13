from src.util import valid_schema

class ViaDeAcessoService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, via_de_acesso):
        self.model.add(via_de_acesso)

    def is_valid(self, file):
        return valid_schema('./config/schema/viadeacesso.xsd', file)

