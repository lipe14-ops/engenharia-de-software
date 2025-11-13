class AnimalService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, animal):
        self.model.add(animal)
