from src.util import valid_schema
import os
import xml.etree.ElementTree as ET

class AnimalService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, model):
        self.model.add(model)

    def is_valid(self, file):
        return valid_schema(os.getenv('MODEL_ANIMAL_SCHEMA_PATH', '/config/echema/animal.xsd'), file)
    
    def read_all(self, filtro):
        return ET.tostring(self.model.read_all(filtro).getroot(), encoding='utf-8', method='xml').decode('utf-8')