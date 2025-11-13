class RegistroModel:
    def __init__(self) -> None:
        self.database = []

    def add(self, registro):
        self.database.append(registro)
