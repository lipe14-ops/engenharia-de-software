from src.util import valid_schema
import os

class AnimalService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, model):
        self.model.add(model)

    def is_valid(self, file):
        return valid_schema(os.getenv('MODEL_ANIMAL_SCHEMA_PATH', '/config/echema/animal.xsd'), file)